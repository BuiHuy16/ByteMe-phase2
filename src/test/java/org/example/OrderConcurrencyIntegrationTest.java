package org.example;

import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.persistence.EntityManagerFactory;
import org.aopalliance.intercept.MethodInterceptor;
import org.example.dto.FoodRequest;
import org.example.entity.Food;
import org.example.repository.FoodRepository;
import org.example.repository.CartRepository;
import org.example.repository.OrderRepository;
import org.example.service.CartService;
import org.example.service.FoodService;
import org.example.service.TokenIssuer;
import org.example.shared.api.AuthenticatedUser;
import org.example.shared.api.Role;
import org.hibernate.Session;
import org.hibernate.resource.jdbc.spi.StatementInspector;
import org.junit.jupiter.api.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.aop.framework.Advised;
import org.springframework.aop.support.AopUtils;
import org.springframework.beans.factory.SmartInitializingSingleton;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.autoconfigure.web.servlet.MockMvcPrint;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Import;
import org.springframework.core.io.ClassPathResource;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.init.ResourceDatabasePopulator;
import org.springframework.orm.jpa.EntityManagerFactoryUtils;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionSynchronization;
import org.springframework.transaction.support.TransactionSynchronizationManager;
import org.springframework.transaction.support.TransactionTemplate;
import org.testcontainers.containers.MySQLContainer;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;

/**
 * G4-A-01: desired invariants, deliberately RED on the unprotected application.
 * No production hook, repository implementation, retry, or isolation change.
 * BASELINE_READ_SCHEDULE proves stale-read overlap; TARGET_LOCK_CONTENTION is
 * scaffolding for later approved tasks, not a claimed NOWAIT acceptance gate.
 */
@SpringBootTest
@ActiveProfiles("test")
@AutoConfigureMockMvc(print = MockMvcPrint.NONE)
@Import(OrderConcurrencyIntegrationTest.ObserverConfiguration.class)
@Testcontainers
@Timeout(30)
class OrderConcurrencyIntegrationTest {
    @Container
    static final MySQLContainer<?> MYSQL = new MySQLContainer<>("mysql:8.4")
            .withDatabaseName("a01_concurrency")
            .withInitScript("db/schema.sql");

    @DynamicPropertySource
    static void database(DynamicPropertyRegistry properties) {
        properties.add("spring.datasource.url", MYSQL::getJdbcUrl);
        properties.add("spring.datasource.username", MYSQL::getUsername);
        properties.add("spring.datasource.password", MYSQL::getPassword);
        properties.add("spring.jpa.properties.hibernate.session_factory.statement_inspector",
                () -> SqlTimeline.class.getName());
        TestAuthKeys.register(properties);
    }

    enum Profile { BASELINE_READ_SCHEDULE, TARGET_LOCK_CONTENTION }
    enum Kind { C1, C2, C4, ORDER, OBSERVE, ROLLBACK, CLEAR_FAILURE, CONTENTION }

    private static final ThreadLocal<Actor> ACTOR = new ThreadLocal<>();
    private static final Path RUN_OUTPUT = Path.of(System.getProperty("byteme.evidence.dir",
            "target/concurrency-evidence"), Instant.now().toString().replace(':', '-') + "-" + UUID.randomUUID());

    @Autowired MockMvc http;
    @Autowired ObjectMapper json;
    @Autowired JdbcTemplate db;
    @Autowired PlatformTransactionManager transactionManager;
    @Autowired TokenIssuer tokens;
    @Autowired Observer observer;
    @Autowired FoodRepository foodRepository;
    @Autowired CartService cartService;
    @Autowired FoodService foodService;

    private Scenario scenario;
    private Map<Long, String> customerTokens;
    private String adminToken;

    @BeforeEach
    void committedFixtures(TestInfo info) {
        assertFalse(TransactionSynchronizationManager.isActualTransactionActive(),
                "The test must not wrap fixture/workers in a shared transaction");
        new TransactionTemplate(transactionManager).executeWithoutResult(status -> {
            for (String table : List.of("order_items", "orders", "cart_items", "carts", "foods", "categories", "users"))
                db.update("DELETE FROM " + table);
            new ResourceDatabasePopulator(new ClassPathResource("db/seed.sql"))
                    .execute(Objects.requireNonNull(db.getDataSource()));
            for (String table : List.of("order_items", "orders", "cart_items", "carts"))
                db.update("DELETE FROM " + table);
            db.update("UPDATE foods SET stock_quantity = 10, status = 'ACTIVE' WHERE id IN (1,2)");
        });
        assertEquals("CUSTOMER", db.queryForObject("SELECT role FROM users WHERE id=4", String.class));
        assertEquals("CUSTOMER", db.queryForObject("SELECT role FROM users WHERE id=5", String.class));
        customerTokens = Map.of(4L, token(4, Role.CUSTOMER), 5L, token(5, Role.CUSTOMER));
        adminToken = token(1, Role.ADMIN);
        scenario = new Scenario(info.getDisplayName(), Profile.valueOf(System.getProperty(
                "byteme.concurrency.profile", Profile.TARGET_LOCK_CONTENTION.name())), observer);
        observer.current.set(scenario);
    }

    @AfterEach
    void retainEvidenceAndReleaseWorkers() throws Exception {
        if (scenario == null) return;
        scenario.close();
        observer.current.compareAndSet(scenario, null);
        Files.createDirectories(RUN_OUTPUT);
        Map<String, Object> evidence = new LinkedHashMap<>();
        evidence.put("task_id", "G4-A-01");
        evidence.put("source_sha", System.getProperty("byteme.source.sha", "UNRECORDED"));
        evidence.put("working_tree_patch_sha256", System.getProperty("byteme.patch.sha256", "UNRECORDED"));
        evidence.put("profile", scenario.profile.name());
        evidence.put("case", scenario.name);
        evidence.put("classification", scenario.classification);
        evidence.put("application_nowait_acceptance", false);
        evidence.put("elapsed_budget_approval", "PENDING_OD01");
        evidence.put("harness_failures", scenario.harnessFailures);
        evidence.put("events", scenario.events);
        evidence.put("observations", scenario.observations);
        String filename = scenario.name.replaceAll("[^a-zA-Z0-9_-]", "_") + "-" + UUID.randomUUID() + ".json";
        Files.writeString(RUN_OUTPUT.resolve(filename), json.writerWithDefaultPrettyPrinter().writeValueAsString(evidence),
                StandardOpenOption.CREATE_NEW);
        assertTrue(scenario.harnessFailures.isEmpty(), () -> "TEST_HARNESS_DEFECT: " + scenario.harnessFailures);
    }

    @Test
    void c1DistinctCartsCannotCommitMoreUnitsThanInitialStock() throws Exception {
        scenario.kind = Kind.C1;
        cart(4, 1, 7);
        cart(5, 1, 7);
        scenario.observations.put("before", freshState());
        List<Response> responses = runActors(() -> checkout(4), () -> checkout(5));
        State after = freshState();
        scenario.observations.put("after", after);
        assertSchedule(true);
        List<String> violations = new ArrayList<>();
        if (responses.stream().noneMatch(r -> r.status == 201)) violations.add("no checkout succeeded");
        if (after.orders.size() != responses.stream().filter(r -> r.status == 201).count()) violations.add("order count differs from successful responses");
        if (after.quantity(1) > 10) violations.add("oversell: committed quantity exceeds initial stock 10");
        if (after.stock(1) != 10 - after.quantity(1)) violations.add("lost update: stock != initial - committed quantity");
        if (after.stock(1) < 0) violations.add("negative stock");
        for (int i = 0; i < responses.size(); i++) {
            Response response = responses.get(i);
            long user = i == 0 ? 4 : 5;
            if (response.status == 201 && after.cartQuantity(user) != 0) violations.add("winner cart not cleared");
            if (response.status >= 400 && after.cartQuantity(user) != 7) violations.add("loser cart was mutated");
            if (response.status != 201 && !(response.status == 409
                    && Set.of("CONCURRENT_UPDATE", "INSUFFICIENT_STOCK").contains(response.code)
                    && response.cacheControl != null && response.cacheControl.contains("no-store")))
                violations.add("unexpected checkout HTTP conflict contract");
            if (response.status >= 500) violations.add("targeted server error");
        }
        desiredInvariant(violations);
    }

    @Test
    void c2SameCartCommitsAtMostOnceWithoutServerError() throws Exception {
        scenario.kind = Kind.C2;
        cart(4, 1, 2);
        scenario.observations.put("before", freshState());
        List<Response> responses = runActors(() -> checkout(4), () -> checkout(4));
        State after = freshState();
        scenario.observations.put("after", after);
        assertSchedule(true);
        List<String> violations = new ArrayList<>();
        if (responses.stream().filter(r -> r.status == 201).count() != 1) violations.add("expected one successful checkout");
        if (responses.stream().anyMatch(r -> r.status != 201 && !lockConflict(r))) violations.add("overlapping same-cart loser must be 409 CONCURRENT_UPDATE no-store");
        if (after.orders.size() != 1 || after.quantity(1) != 2) violations.add("winner order/consumption missing");
        if (after.orders.size() > 1 || after.quantity(1) > 2) violations.add("duplicate order/consumption");
        if (after.stock(1) != 10 - after.quantity(1)) violations.add("stock conservation failed");
        if (responses.stream().anyMatch(r -> r.status >= 500)) violations.add("expected same-cart contention became 5xx");
        if (after.cartQuantity(4) != 0) violations.add("winner cart not empty");
        Response sequential = checkout(4);
        scenario.observations.put("post_commit_request", sequential);
        if (sequential.status != 400 || !"EMPTY_CART".equals(sequential.code)) violations.add("post-commit EMPTY_CART semantics changed");
        desiredInvariant(violations);
    }

    @Test
    void c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome() throws Exception {
        scenario.kind = Kind.C4;
        cart(4, 1, 3);
        var food = foodService.getFoodById(1L);
        FoodRequest assignment = new FoodRequest(food.categoryId(), food.name(), food.description(), food.price(),
                food.imageUrl(), 20, "ACTIVE");
        scenario.observations.put("before", freshState());
        List<Response> responses = runActors(() -> update(assignment), () -> checkout(4));
        State after = freshState();
        scenario.observations.put("after", after);
        assertSchedule(true);
        Response admin = responses.get(0), checkout = responses.get(1);
        List<String> violations = new ArrayList<>();
        if (admin.status != 200 && !lockConflict(admin)) violations.add("unexpected admin HTTP conflict contract");
        if (checkout.status != 201 && !lockConflict(checkout)) violations.add("unexpected checkout HTTP conflict contract");
        if (admin.status != 200 && checkout.status != 201) violations.add("no mutation succeeded");
        if (after.orders.size() != (checkout.status == 201 ? 1 : 0)
                || after.quantity(1) != (checkout.status == 201 ? 3 : 0)
                || after.cartQuantity(4) != (checkout.status == 201 ? 0 : 3))
            violations.add("order/cart/stock-reservation atomicity failed");
        if (admin.status == 200 && checkout.status == 201 && !Set.of(17, 20).contains(after.stock(1)))
            violations.add("both actors succeeded but final stock is outside serial outcomes {17,20}");
        if (admin.status >= 500 || checkout.status >= 500) violations.add("targeted server error");
        if (admin.status == 200 && checkout.status >= 400 && (after.stock(1) != 20 || after.quantity(1) != 0))
            violations.add("failed checkout committed effects");
        if (admin.status >= 400 && checkout.status == 201 && after.stock(1) != 7)
            violations.add("failed admin overwrote checkout");
        desiredInvariant(violations);
    }

    @ParameterizedTest
    @ValueSource(strings = {"INACTIVE", "INSUFFICIENT"})
    void laterFoodRejectionRollsBackEarlierReservation(String failure) throws Exception {
        scenario.kind = Kind.ROLLBACK;
        cart(4, 1, 3);
        cart(4, 2, 2);
        if (failure.equals("INACTIVE")) db.update("UPDATE foods SET status='INACTIVE' WHERE id=2");
        else db.update("UPDATE foods SET stock_quantity=0 WHERE id=2");
        State before = freshState();
        Response response = singleActor(() -> checkout(4));
        State after = freshState();
        scenario.observations.putAll(Map.of("before", before, "after", after, "response", response));
        assertEquals(409, response.status);
        assertEquals(failure.equals("INACTIVE") ? "FOOD_UNAVAILABLE" : "INSUFFICIENT_STOCK", response.code);
        assertEquals(before, after, "rollback must restore header/items/stocks/cart");
        scenario.classification = "LOCAL_VERIFIED_ROLLBACK";
    }

    @Test
    void clearFailureAfterOrderSaveRollsBackAllDatabaseEffects() throws Exception {
        scenario.kind = Kind.CLEAR_FAILURE;
        cart(4, 1, 2);
        State before = freshState();
        Response response = singleActor(() -> checkout(4));
        State after = freshState();
        scenario.observations.putAll(Map.of("before", before, "after", after, "response", response,
                "synthetic_500_excluded_from_contention_denominator", true));
        assertEquals(500, response.status);
        assertEquals("INTERNAL_ERROR", response.code);
        assertEquals(before, after);
        assertEquals(1, scenario.clearInvocations.get(), "delegate clearCart exactly once, then inject fault");
        assertTrue(scenario.events.stream().anyMatch(e -> "ROLLBACK".equals(e.get("event"))));
        scenario.classification = "LOCAL_VERIFIED_FAULT_ROLLBACK";
    }

    @Test
    void holderContenderSkeletonUsesIndependentConnectionsAndBoundedRelease() throws Exception {
        scenario.kind = Kind.CONTENTION;
        cart(4, 1, 2);
        scenario.observations.put("before", freshState());
        Future<?> holder = scenario.pool.submit(() -> {
            new TransactionTemplate(transactionManager).executeWithoutResult(status -> {
                db.queryForObject("SELECT id FROM foods WHERE id=1 FOR UPDATE", Long.class);
                scenario.holderConnection = db.queryForObject("SELECT CONNECTION_ID()", Long.class);
                scenario.event("holder", "HOLDER_READY", scenario.holderConnection);
                scenario.holderReady.countDown();
                scenario.await(scenario.releaseHolder, "holder release");
                scenario.event("holder", "HOLDER_RELEASE", scenario.holderConnection);
            });
        });
        try {
            scenario.await(scenario.holderReady, "holder ready");
            Future<Response> contender = scenario.submit("contender", () -> checkout(4));
            scenario.await(scenario.contenderRead, "contender read");
            try {
                Response early = contender.get(250, TimeUnit.MILLISECONDS);
                scenario.observations.put("bounded_probe", early);
            } catch (TimeoutException expectedObservation) {
                scenario.observations.put("bounded_probe", "WAIT_OBSERVED_WHILE_HOLDER_HELD_LOCK");
            }
            scenario.observations.put("probe_window_ms_not_an_acceptance_budget", 250);
            scenario.releaseHolder.countDown();
            Response response = contender.get(12, TimeUnit.SECONDS);
            holder.get(12, TimeUnit.SECONDS);
            State after = freshState();
            scenario.observations.putAll(Map.of("response", response, "after", after));
            Actor actor = scenario.actors.get("contender");
            assertNotEquals(scenario.holderConnection, actor.connectionId);
            assertTrue(response.status == 201 || (response.status == 409 && response.code.equals("CONCURRENT_UPDATE")));
            assertEquals(10 - after.quantity(1), after.stock(1));
            assertEquals(response.status == 201 ? 1 : 0, after.orders.size());
            scenario.classification = "LOCAL_VERIFIED_CONTENTION_SCAFFOLD_NOT_NOWAIT_ACCEPTANCE";
        } finally {
            scenario.releaseHolder.countDown();
        }
    }

    @Test
    void observerKeepsOriginalProxiesAndDelegatesReadExactlyOnce() throws Exception {
        scenario.kind = Kind.OBSERVE;
        State before = freshState();
        assertSame(foodRepository, observer.foods);
        assertSame(cartService, observer.carts);
        assertTrue(AopUtils.isAopProxy(foodRepository));
        assertTrue(AopUtils.isAopProxy(cartService));
        singleActor(() -> {
            assertEquals(1L, foodService.getFoodById(1L).id());
            return new Response(200, "READ_ONLY", "", "");
        });
        assertEquals(1, scenario.foodReads.get());
        assertEquals(before, freshState());
        assertTrue(scenario.events.stream().anyMatch(e -> "COMMIT".equals(e.get("event"))));
        scenario.classification = "LOCAL_VERIFIED_OBSERVER";
    }

    @org.junit.jupiter.api.RepeatedTest(45)
    void preIntegrationC1CampaignHasEligibleTransactionOverlap() throws Exception {
        c1DistinctCartsCannotCommitMoreUnitsThanInitialStock();
    }

    @Test
    void reversedMultiFoodCartsHaveConsistentStockAndNoDeadlock() throws Exception {
        scenario.kind = Kind.C1;
        cart(4, 2, 3); cart(4, 1, 7);
        cart(5, 1, 7); cart(5, 2, 3);
        var responses = runActors(() -> checkout(4), () -> checkout(5));
        assertSchedule(true);
        State state = freshState();
        scenario.observations.putAll(Map.of("after", state, "responses", responses));
        assertEquals(1, responses.stream().filter(r -> r.status == 201).count());
        assertTrue(responses.stream().allMatch(r -> r.status == 201 || lockConflict(r)));
        assertEquals(1, state.orders.size()); assertEquals(3, state.stock(1)); assertEquals(7, state.stock(2));
        scenario.classification = "LOCAL_VERIFIED_REVERSED_FOOD_ORDER";
    }

    @org.junit.jupiter.params.ParameterizedTest
    @org.junit.jupiter.params.provider.ValueSource(strings={"CART", "FOOD", "FOOD_ADMIN_UPDATE", "FOOD_ADMIN_DELETE", "ORDER_CANCEL", "ORDER_CONFIRM"})
    void realMutationRoutesMapHeldLocksTo409AndRollback(String kind) throws Exception {
        scenario.kind = Kind.CONTENTION;
        cart(4, 1, 2);
        long orderId = kind.startsWith("ORDER") ? json.readTree(checkout(4).body).path("id").asLong() : 0;
        State before = freshState();
        Future<?> holder = scenario.pool.submit(() -> new TransactionTemplate(transactionManager).executeWithoutResult(status -> {
            if (kind.equals("CART")) db.queryForObject("SELECT id FROM carts WHERE user_id=4 FOR UPDATE", Long.class);
            else if (kind.startsWith("FOOD")) db.queryForObject("SELECT id FROM foods WHERE id=1 FOR UPDATE", Long.class);
            else db.queryForObject("SELECT id FROM orders WHERE id=? FOR UPDATE", Long.class, orderId);
            scenario.holderConnection = db.queryForObject("SELECT CONNECTION_ID()", Long.class);
            scenario.event("holder", "HOLDER_READY", scenario.holderConnection);
            scenario.holderReady.countDown(); scenario.await(scenario.releaseHolder, "production route holder release");
        }));
        try {
            scenario.await(scenario.holderReady, "production route holder ready");
            Response response = scenario.submit("contender", () -> {
                if (kind.equals("FOOD_ADMIN_UPDATE")) {
                    var food = foodService.getFoodById(1L);
                    return update(new FoodRequest(food.categoryId(), food.name(), food.description(), food.price(), food.imageUrl(),20,"ACTIVE"));
                }
                if (kind.equals("FOOD_ADMIN_DELETE")) {
                    var result=http.perform(org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete("/api/foods/1")
                            .header("Authorization","Bearer "+adminToken)).andReturn().getResponse();
                    return new Response(result.getStatus(),json.readTree(result.getContentAsString()).path("code").asText(),result.getHeader("Cache-Control"),result.getContentAsString());
                }
                if (!kind.startsWith("ORDER")) return checkout(4);
                var request = kind.equals("ORDER_CANCEL")
                        ? org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete("/api/orders/" + orderId)
                        : post("/api/orders/" + orderId + "/confirm");
                String bearer = kind.equals("ORDER_CANCEL") ? customerTokens.get(4L) : token(2, Role.EMPLOYEE);
                var result = http.perform(request.header("Authorization", "Bearer " + bearer)).andReturn().getResponse();
                return new Response(result.getStatus(), json.readTree(result.getContentAsString()).path("code").asText(), result.getHeader("Cache-Control"), result.getContentAsString());
            }).get(3, TimeUnit.SECONDS);
            assertFalse(holder.isDone()); assertTrue(lockConflict(response));
            assertNotEquals(scenario.holderConnection, scenario.actors.get("contender").connectionId);
            assertEquals(before, freshState());
            scenario.observations.putAll(Map.of("kind", kind, "before", before, "after", freshState(), "response", response));
            scenario.classification = "LOCAL_VERIFIED_PRODUCTION_ROUTE_CONFLICT";
        } finally {scenario.releaseHolder.countDown(); holder.get(5, TimeUnit.SECONDS);}
    }

    @Test
    void concurrentCancellationReleasesStockAtMostOnce() throws Exception {
        cart(4,1,2);long id=json.readTree(checkout(4).body).path("id").asLong();
        scenario.kind=Kind.ORDER;
        Callable<Response> cancel=()-> {
            var response=http.perform(org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete("/api/orders/"+id)
                    .header("Authorization","Bearer "+customerTokens.get(4L))).andReturn().getResponse();
            return new Response(response.getStatus(),json.readTree(response.getContentAsString()).path("code").asText(),response.getHeader("Cache-Control"),response.getContentAsString());
        };
        var responses=runActors(cancel,cancel);assertSchedule(true);
        State after=freshState();assertEquals(10,after.stock(1));assertEquals(1,after.orders.size());
        assertEquals("CANCELLED",after.orders.getFirst().get("status"));
        assertEquals(1,responses.stream().filter(r->r.status==200).count());
        assertTrue(responses.stream().allMatch(r->r.status==200||lockConflict(r)));
        scenario.observations.putAll(Map.of("after",after,"responses",responses));
        scenario.classification="LOCAL_VERIFIED_SINGLE_CANCELLATION_RELEASE";
    }

    private static boolean lockConflict(Response response) {
        return response.status == 409 && "CONCURRENT_UPDATE".equals(response.code)
                && response.cacheControl != null && response.cacheControl.contains("no-store");
    }

    private void desiredInvariant(List<String> violations) {
        scenario.observations.put("violations", violations);
        scenario.classification = violations.isEmpty() ? (scenario.profile == Profile.TARGET_LOCK_CONTENTION ? "LOCAL_VERIFIED_AFTER" : "UNEXPECTED_BASELINE_PASS_RETAINED")
                : "EXPECTED_BASELINE_RED";
        assertTrue(violations.isEmpty(), () -> "Approved invariant violated: " + violations);
    }

    private void assertSchedule(boolean twoActors) {
        assertTrue(scenario.harnessFailures.isEmpty(), () -> "TEST_HARNESS_DEFECT: " + scenario.harnessFailures);
        if (twoActors) {
            Actor first = scenario.actors.get("winner"), second = scenario.actors.get("stale");
            assertNotNull(first.connectionId, "winner must own an actual transaction connection");
            assertNotNull(second.connectionId, "contender must own an actual transaction connection");
            assertNotEquals(first.connectionId, second.connectionId);
            assertTrue(second.firstTransactionEvent < first.transactionCompleted,
                    "HTTP start overlap is insufficient: second DB transaction must be active before winner completion");
            if (scenario.profile == Profile.BASELINE_READ_SCHEDULE) {
                assertEquals(0, scenario.bothRead.getCount(), "both required read checkpoints must have executed");
                assertTrue(scenario.events.stream().anyMatch(e -> "COMMIT".equals(e.get("event"))
                        && "winner".equals(e.get("actor"))));
            }
        }
    }

    private List<Response> runActors(Callable<Response> winner, Callable<Response> stale) throws Exception {
        Future<Response> first = scenario.submit("winner", winner);
        Future<Response> second = scenario.submit("stale", stale);
        Response a = first.get(15, TimeUnit.SECONDS), c = second.get(15, TimeUnit.SECONDS);
        scenario.observations.put("responses", List.of(a, c));
        return List.of(a, c);
    }

    private Response singleActor(Callable<Response> action) throws Exception {
        return scenario.submit("single", action).get(15, TimeUnit.SECONDS);
    }

    private String token(long id, Role role) {
        return tokens.issue(new AuthenticatedUser(Long.toString(id), role)).value();
    }

    private Response checkout(long customer) throws Exception {
        var result = http.perform(post("/api/orders").header("Authorization", "Bearer " + customerTokens.get(customer))
                .contentType("application/json").content(json.writeValueAsBytes(OrderServiceTest.dineIn())))
                .andReturn().getResponse();
        return new Response(result.getStatus(), json.readTree(result.getContentAsString()).path("code").asText(),
                result.getHeader("Cache-Control"), result.getContentAsString());
    }

    private Response update(FoodRequest request) throws Exception {
        var result = http.perform(put("/api/foods/1").header("Authorization", "Bearer " + adminToken)
                .contentType("application/json").content(json.writeValueAsBytes(request))).andReturn().getResponse();
        return new Response(result.getStatus(), json.readTree(result.getContentAsString()).path("code").asText(),
                result.getHeader("Cache-Control"), result.getContentAsString());
    }

    private void cart(long userId, long foodId, int quantity) {
        new TransactionTemplate(transactionManager).executeWithoutResult(status -> {
            db.update("INSERT INTO carts(user_id) SELECT ? WHERE NOT EXISTS (SELECT 1 FROM carts WHERE user_id=?)", userId, userId);
            db.update("INSERT INTO cart_items(cart_id,food_id,quantity) SELECT id,?,? FROM carts WHERE user_id=?", foodId, quantity, userId);
        });
    }

    private State freshState() throws SQLException {
        try (Connection connection = DriverManager.getConnection(MYSQL.getJdbcUrl(), MYSQL.getUsername(), MYSQL.getPassword())) {
            connection.setAutoCommit(false);
            List<Map<String, Object>> foods = rows(connection, "SELECT id,stock_quantity,status,name,price FROM foods WHERE id IN(1,2) ORDER BY id");
            List<Map<String, Object>> carts = rows(connection, "SELECT c.user_id,ci.food_id,ci.quantity FROM carts c JOIN cart_items ci ON ci.cart_id=c.id ORDER BY c.user_id,ci.food_id");
            List<Map<String, Object>> orders = rows(connection, "SELECT id,user_id,status FROM orders ORDER BY id");
            List<Map<String, Object>> items = rows(connection, "SELECT order_id,food_id,food_name,unit_price,quantity FROM order_items ORDER BY id");
            connection.commit();
            return new State(foods, carts, orders, items);
        }
    }

    private static List<Map<String, Object>> rows(Connection connection, String sql) throws SQLException {
        try (var statement = connection.createStatement(); var rs = statement.executeQuery(sql)) {
            List<Map<String, Object>> rows = new ArrayList<>();
            while (rs.next()) {
                Map<String, Object> row = new LinkedHashMap<>();
                for (int column = 1; column <= rs.getMetaData().getColumnCount(); column++)
                    row.put(rs.getMetaData().getColumnLabel(column).toLowerCase(Locale.ROOT), rs.getObject(column));
                rows.add(row);
            }
            return rows;
        }
    }

    record Response(int status, String code, String cacheControl, String body) {}
    record State(List<Map<String, Object>> foods, List<Map<String, Object>> carts,
                 List<Map<String, Object>> orders, List<Map<String, Object>> items) {
        int stock(long food) {
            return foods.stream().filter(r -> ((Number) r.get("id")).longValue() == food)
                    .mapToInt(r -> ((Number) r.get("stock_quantity")).intValue()).findFirst().orElseThrow();
        }
        int quantity(long food) {
            return items.stream().filter(r -> ((Number) r.get("food_id")).longValue() == food)
                    .mapToInt(r -> ((Number) r.get("quantity")).intValue()).sum();
        }
        int cartQuantity(long user) {
            return carts.stream().filter(r -> ((Number) r.get("user_id")).longValue() == user)
                    .mapToInt(r -> ((Number) r.get("quantity")).intValue()).sum();
        }
    }

    @TestConfiguration(proxyBeanMethods = false)
    static class ObserverConfiguration {
        @Bean
        Observer scopedConcurrencyObserver(FoodRepository foods, CartRepository cartRows, OrderRepository orders, CartService carts, JdbcTemplate db,
                                           EntityManagerFactory entityManagerFactory) {
            return new Observer(foods, cartRows, orders, carts, db, entityManagerFactory);
        }
    }

    static final class Observer implements SmartInitializingSingleton {
        final FoodRepository foods;
        final CartRepository cartRows;
        final OrderRepository orders;
        final CartService carts;
        final JdbcTemplate db;
        final EntityManagerFactory emf;
        final AtomicReference<Scenario> current = new AtomicReference<>();

        Observer(FoodRepository foods, CartRepository cartRows, OrderRepository orders, CartService carts, JdbcTemplate db, EntityManagerFactory emf) {
            this.foods = foods; this.cartRows = cartRows; this.orders = orders; this.carts = carts; this.db = db; this.emf = emf;
        }

        @Override public void afterSingletonsInstantiated() {
            install(foods, "foodRepository");
            install(cartRows, "cartRepository");
            install(orders, "orderRepository");
            install(carts, "cartService");
        }

        private void install(Object originalProxy, String bean) {
            if (!(originalProxy instanceof Advised advised) || advised.isFrozen())
                throw new IllegalStateException("TEST_HARNESS_DEFECT: expected mutable Spring proxy for " + bean);
            advised.addAdvice(0, (MethodInterceptor) invocation -> {
                Actor actor = ACTOR.get();
                if (actor == null || current.get() != actor.scenario) return invocation.proceed();
                String method = invocation.getMethod().getName();
                actor.event("CALL " + bean + "." + method);
                if (actor.scenario.kind == Kind.CONTENTION && bean.equals("foodRepository")
                        && method.equals("findAllByIdForUpdate")) actor.scenario.contenderRead.countDown();
                Object result;
                try {
                    result = invocation.proceed(); // Delegate the original proxy chain exactly once.
                } catch (Throwable failure) {
                    actor.failure(failure);
                    throw failure;
                }
                Scenario s = actor.scenario;
                if (bean.equals("foodRepository") && method.equals("findById")) {
                    s.foodReads.incrementAndGet();
                    if (result instanceof Optional<?> value && value.orElse(null) instanceof Food food)
                        actor.event("READ_FOOD_" + food.getId() + "_STOCK_" + food.getStockQuantity());
                    if (s.kind == Kind.CONTENTION) s.contenderRead.countDown();
                    if (s.profile == Profile.BASELINE_READ_SCHEDULE && (s.kind == Kind.C1 || s.kind == Kind.C4))
                        s.afterBaselineRead(actor);
                }
                if (bean.equals("cartService") && Set.of("getItemsForCheckout", "getItemsForCheckoutLocked").contains(method)
                        && s.profile == Profile.BASELINE_READ_SCHEDULE && s.kind == Kind.C2)
                    s.afterBaselineRead(actor); // Map/items are already materialized here.
                if (bean.equals("cartService") && method.equals("clearCart")) {
                    s.clearInvocations.incrementAndGet();
                    if (s.kind == Kind.CLEAR_FAILURE) throw new IllegalStateException("A01 synthetic failure after clearCart");
                }
                if (s.profile == Profile.TARGET_LOCK_CONTENTION && bean.equals("foodRepository")
                        && Set.of("findAllByIdForUpdate", "findByIdForUpdate").contains(method) && s.kind != Kind.C2)
                    s.afterTargetLock(actor);
                if (s.profile == Profile.TARGET_LOCK_CONTENTION && bean.equals("cartRepository")
                        && method.equals("findByUserIdForUpdate") && s.kind == Kind.C2)
                    s.afterTargetLock(actor);
                if (s.profile == Profile.TARGET_LOCK_CONTENTION && bean.equals("orderRepository")
                        && method.equals("findByIdForUpdate") && s.kind == Kind.ORDER) s.afterTargetLock(actor);
                return result;
            });
        }
    }

    public static final class SqlTimeline implements StatementInspector {
        @Override public String inspect(String sql) {
            Actor actor = ACTOR.get();
            if (actor != null) actor.event("SQL " + sql.replaceAll("\\s+", " "));
            return sql;
        }
    }

    static final class Actor {
        final String name;
        final Scenario scenario;
        Long connectionId;
        long firstTransactionEvent;
        volatile long transactionCompleted;

        Actor(String name, Scenario scenario) { this.name = name; this.scenario = scenario; }

        void event(String text) {
            if (TransactionSynchronizationManager.isActualTransactionActive() && connectionId == null) {
                Long jdbc = scenario.observer.db.queryForObject("SELECT CONNECTION_ID()", Long.class);
                var em = EntityManagerFactoryUtils.getTransactionalEntityManager(scenario.observer.emf);
                if (em == null) throw scenario.problem("missing transaction-bound EntityManager");
                Long orm = em.unwrap(Session.class).doReturningWork(c -> {
                    try (var st = c.createStatement(); var rs = st.executeQuery("SELECT CONNECTION_ID()")) {
                        rs.next(); return rs.getLong(1);
                    }
                });
                if (!Objects.equals(jdbc, orm)) throw scenario.problem("JDBC and Hibernate are not using the same transaction connection");
                connectionId = jdbc;
                firstTransactionEvent = System.nanoTime();
                TransactionSynchronizationManager.registerSynchronization(new TransactionSynchronization() {
                    @Override public void afterCompletion(int status) {
                        transactionCompleted = System.nanoTime();
                        scenario.event(name, status == STATUS_COMMITTED ? "COMMIT" : "ROLLBACK", connectionId);
                        if (name.equals("winner")) scenario.winnerCompleted.countDown();
                        if (name.equals("stale")) scenario.contenderCompleted.countDown();
                    }
                });
            }
            scenario.event(name, text, connectionId);
        }

        void failure(Throwable error) {
            List<String> chain = new ArrayList<>();
            Set<Throwable> seen = Collections.newSetFromMap(new IdentityHashMap<>());
            for (Throwable cause = error; cause != null && seen.add(cause); cause = cause.getCause()) {
                chain.add(cause.getClass().getName() + (cause instanceof SQLException sql
                        ? " vendor=" + sql.getErrorCode() + " state=" + sql.getSQLState() : ""));
            }
            scenario.observations.put(name + "_exception_types", chain);
        }
    }

    static final class Scenario implements AutoCloseable {
        final String name;
        final Profile profile;
        final Observer observer;
        final long origin = System.nanoTime();
        final ExecutorService pool = Executors.newFixedThreadPool(2);
        final CountDownLatch bothRead = new CountDownLatch(2);
        final CountDownLatch winnerCompleted = new CountDownLatch(1);
        final CountDownLatch contenderCompleted = new CountDownLatch(1);
        final CountDownLatch holderReady = new CountDownLatch(1);
        final CountDownLatch releaseHolder = new CountDownLatch(1);
        final CountDownLatch contenderRead = new CountDownLatch(1);
        final CyclicBarrier start = new CyclicBarrier(2);
        final Map<String, Actor> actors = new ConcurrentHashMap<>();
        final List<Map<String, Object>> events = new CopyOnWriteArrayList<>();
        final Map<String, Object> observations = new ConcurrentHashMap<>();
        final List<String> harnessFailures = new CopyOnWriteArrayList<>();
        final AtomicInteger foodReads = new AtomicInteger();
        final AtomicInteger clearInvocations = new AtomicInteger();
        volatile String classification = "INCONCLUSIVE_NOT_CLASSIFIED";
        volatile Kind kind = Kind.OBSERVE;
        volatile Long holderConnection;

        Scenario(String name, Profile profile, Observer observer) {
            this.name = name; this.profile = profile; this.observer = observer;
        }

        Future<Response> submit(String actorName, Callable<Response> work) {
            Actor actor = new Actor(actorName, this);
            actors.put(actorName, actor);
            return pool.submit(() -> {
                ACTOR.set(actor);
                try {
                    if (actorName.equals("winner") || actorName.equals("stale")) {
                        try { start.await(5, TimeUnit.SECONDS); }
                        catch (Exception error) { throw problem("actor start barrier failed: " + error.getClass().getSimpleName()); }
                        if (profile == Profile.TARGET_LOCK_CONTENTION && actorName.equals("stale")) await(holderReady, "target holder lock");
                    }
                    return work.call();
                } finally { ACTOR.remove(); }
            });
        }

        void afterBaselineRead(Actor actor) {
            if (!Set.of("winner", "stale").contains(actor.name)) return;
            if (actor.connectionId == null) throw problem("read checkpoint outside a real transaction");
            event(actor.name, "BASELINE_READ_READY", actor.connectionId);
            bothRead.countDown();
            if (actor.name.equals("winner")) await(bothRead, "two committed-fixture read checkpoints");
            else await(winnerCompleted, "winner transaction completion before stale mutation");
        }

        void afterTargetLock(Actor actor) {
            if (actor.name.equals("winner")) {
                event(actor.name, "TARGET_LOCK_HELD", actor.connectionId);
                holderReady.countDown();
                await(contenderCompleted, "contender completion while target lock is held");
            }
        }

        void event(String actor, String event, Long connection) {
            Map<String, Object> row = new LinkedHashMap<>();
            row.put("actor", actor); row.put("event", event); row.put("elapsed_ns", System.nanoTime() - origin);
            row.put("connection_id", connection); row.put("transaction_active", TransactionSynchronizationManager.isActualTransactionActive());
            events.add(row);
        }

        IllegalStateException problem(String message) {
            harnessFailures.add(message);
            classification = "TEST_HARNESS_DEFECT";
            return new IllegalStateException("TEST_HARNESS_DEFECT: " + message);
        }

        void await(CountDownLatch latch, String description) {
            try {
                if (!latch.await(10, TimeUnit.SECONDS)) throw problem("timeout waiting for " + description);
            } catch (InterruptedException interrupted) {
                Thread.currentThread().interrupt(); throw problem("interrupted waiting for " + description);
            }
        }

        @Override public void close() throws InterruptedException {
            winnerCompleted.countDown(); contenderCompleted.countDown(); holderReady.countDown(); releaseHolder.countDown();
            pool.shutdownNow();
            if (!pool.awaitTermination(5, TimeUnit.SECONDS)) throw problem("workers not quiescent: quarantine test database");
        }
    }
}
