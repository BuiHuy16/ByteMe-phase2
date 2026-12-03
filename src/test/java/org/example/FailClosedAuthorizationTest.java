package org.example;

import com.fasterxml.jackson.databind.ObjectMapper;
import java.nio.file.*;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.stream.Stream;
import org.example.config.SecurityConfiguration;
import org.example.controller.*;
import org.example.dto.*;
import org.example.entity.*;
import org.example.platform.security.LoginRateLimiter;
import org.example.service.*;
import org.example.shared.api.Role;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.*;
import org.springframework.context.annotation.Import;
import org.springframework.security.oauth2.jwt.*;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.context.bean.override.mockito.*;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.request.MockHttpServletRequestBuilder;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.method.annotation.RequestMappingHandlerMapping;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;

/** D-01 test-first boundary: real production filter chains; mocked service/decoder boundary only. */
@WebMvcTest({AuthController.class, FoodController.class, CartController.class, OrderController.class})
@AutoConfigureMockMvc(print = MockMvcPrint.NONE)
@ActiveProfiles("test")
@Import({SecurityConfiguration.class, FailClosedAuthorizationTest.UnlistedProbe.class})
class FailClosedAuthorizationTest {
    @Autowired org.springframework.context.ApplicationContext context;
    @Autowired MockMvc http;
    @Autowired ObjectMapper json;
    @Autowired RequestMappingHandlerMapping mappings;
    @Autowired UnlistedProbe probe;
    @MockitoBean FoodService foods;
    @MockitoBean CartService carts;
    @MockitoBean OrderService orders;
    @MockitoBean RegisterService register;
    @MockitoBean LoginService login;
    @MockitoBean JwtDecoder decoder;
    @MockitoBean LoginRateLimiter limiter;
    @MockitoSpyBean AuthController authController;
    @MockitoSpyBean FoodController foodController;
    @MockitoSpyBean CartController cartController;
    @MockitoSpyBean OrderController orderController;
    static final Path OUTPUT = Path.of(System.getProperty("byteme.evidence.dir", "target/d01-evidence"),
            Instant.now().toString().replace(':', '-') + "-" + UUID.randomUUID());
    static final String FOOD = "{\"categoryId\":1,\"name\":\"Pho\",\"price\":50000,\"stockQuantity\":10}";
    static final String CHECKOUT = "{\"orderType\":\"DINE_IN\",\"tableNumber\":\"B05\",\"paymentMethod\":\"CASH\"}";
    static final String REGISTRATION = "{\"fullName\":\"Test User\",\"email\":\"test@example.com\",\"phone\":\"0900000001\",\"password\":\"FixtureOnly123!\",\"confirmPassword\":\"FixtureOnly123!\"}";
    record Operation(String id, String method, String path, String body, int success, Set<String> roles) {}
    static Set<String> roles(String... values) { return Set.of(values); }
    static List<Operation> operations() {
        var pub = roles("ANONYMOUS", "CUSTOMER", "EMPLOYEE", "ADMIN");
        var customer = roles("CUSTOMER"); var employee = roles("EMPLOYEE"); var admin = roles("ADMIN");
        return List.of(
            new Operation("UC01", "POST", "/api/auth/register", REGISTRATION, 201, pub),
            new Operation("UC02", "POST", "/api/auth/token", "{\"email\":\"test@example.com\",\"password\":\"FixtureOnly123!\"}", 200, pub),
            new Operation("UC03", "GET", "/api/foods", null, 200, pub),
            new Operation("UC04", "GET", "/api/foods/1", null, 200, pub),
            new Operation("UC05", "GET", "/api/foods/search?q=needle", null, 200, pub),
            new Operation("UC06", "POST", "/api/foods", FOOD, 201, admin),
            new Operation("UC07", "PUT", "/api/foods/1", FOOD, 200, admin),
            new Operation("UC08", "DELETE", "/api/foods/1", null, 204, admin),
            new Operation("UC09", "GET", "/api/cart", null, 200, customer),
            new Operation("UC10", "POST", "/api/cart/items", "{\"foodId\":1,\"quantity\":1}", 200, customer),
            new Operation("UC11", "PUT", "/api/cart/items/1", "{\"quantity\":1}", 200, customer),
            new Operation("UC12", "DELETE", "/api/cart/items/1", null, 200, customer),
            new Operation("UC13", "POST", "/api/orders", CHECKOUT, 201, customer),
            new Operation("UC14", "GET", "/api/orders/1001", null, 200, roles("CUSTOMER", "EMPLOYEE")),
            new Operation("UC15", "DELETE", "/api/orders/1001", null, 200, customer),
            new Operation("UC16", "POST", "/api/orders/1001/confirm", null, 200, employee),
            new Operation("UC17", "PUT", "/api/orders/1001/status", "{\"status\":\"CONFIRMED\"}", 200, employee),
            new Operation("UC18", "GET", "/api/orders", null, 200, roles("CUSTOMER", "EMPLOYEE")));
    }
    static Stream<Arguments> matrix() {
        return operations().stream().flatMap(op -> Stream.of("ANONYMOUS", "CUSTOMER", "EMPLOYEE", "ADMIN")
                .map(role -> Arguments.of(op, role)));
    }
    @BeforeEach void fixtures() {
        for (var role : Role.values()) {
            String subject = role == Role.CUSTOMER ? "4" : role == Role.EMPLOYEE ? "2" : "1";
            when(decoder.decode(role.name())).thenReturn(Jwt.withTokenValue(role.name()).header("alg", "RS256")
                    .subject(subject).claim("role", role.name()).issuedAt(Instant.now())
                    .expiresAt(Instant.now().plusSeconds(300)).build());
        }
        when(decoder.decode("invalid")).thenThrow(new BadJwtException("invalid fixture"));
        var account = new AccountRecord("4", "Test User", "test@example.com", "0900000001", Role.CUSTOMER, AccountStatus.ACTIVE);
        when(register.register(any())).thenReturn(account);
        when(login.login(any())).thenReturn(new LoginResult(new AccessToken("nonsecret-fixture", 300, Instant.now().plusSeconds(300)), account));
        var order = OrderDto.fromEntity(OrderServiceTest.order(OrderType.DINE_IN, OrderStatus.PENDING));
        when(orders.create(eq(4L), any())).thenReturn(order);
        when(orders.get(anyLong(), any(), eq(1001L))).thenReturn(order);
        when(orders.cancel(eq(4L), eq(1001L))).thenReturn(order);
        when(orders.confirm(eq(2L), eq(1001L))).thenReturn(order);
        when(orders.updateStatus(eq(2L), eq(1001L), eq(OrderStatus.CONFIRMED))).thenReturn(order);
        when(orders.list(anyLong(), any(), isNull(), isNull(), eq(0), eq(20))).thenReturn(new OrderPage(List.of(order), 0, 20, 1));
        clearInvocations(authController, foodController, cartController, orderController, foods, carts, orders, register, login);
        probe.calls.set(0);
        probe.infrastructureCalls.set(0);
    }
    @org.junit.jupiter.api.Test
    void boundaryContextUsesOnlyProductionSecurityChains() throws Exception {
        var chains = context.getBeansOfType(org.springframework.security.web.SecurityFilterChain.class);
        assertEquals(Set.of("publicAuth", "protectedApi"), chains.keySet());
        assertFalse(context.containsBean("scopeFixturePolicy"));
        Files.createDirectories(OUTPUT);
        json.writerWithDefaultPrettyPrinter().writeValue(OUTPUT.resolve("D-CONTEXT-ISOLATION.json").toFile(),
                Map.of("securityChainBeans", new TreeSet<>(chains.keySet()), "scopeFixturePolicyPresent", false,
                       "sourceSha", System.getProperty("byteme.source.sha", "UNRECORDED"),
                       "patchSha256", System.getProperty("byteme.patch.sha256", "UNRECORDED")));
    }
    @ParameterizedTest @ValueSource(strings = {"/actuator/health", "/swagger-ui/index.html"})
    void publicInfrastructureRemainsReachableThroughProductionChain(String path) throws Exception {
        var response = http.perform(request("GET", path, null, "ANONYMOUS")).andReturn().getResponse();
        assertEquals(200, response.getStatus());
        assertEquals("public-fixture", json.readTree(response.getContentAsString()).path("result").asText());
        verifyNoInteractions(foods, carts, orders, register, login);
        assertEquals(1, probe.infrastructureCalls.get());
        record("D-INFRA", "ANONYMOUS", "GET", path, 200, response.getStatus(), probe.infrastructureCalls.get(), response.getHeader("Cache-Control"));
    }
    @ParameterizedTest(name = "{0} caller={1}") @MethodSource("matrix")
    void approvedOperationsPreserveRolePolicy(Operation op, String role) throws Exception {
        int expected = op.roles.contains(role) ? op.success : role.equals("ANONYMOUS") ? 401 : 403;
        var response = http.perform(request(op.method, op.path, op.body, role)).andReturn().getResponse();
        int invocations = controllerCalls();
        record(op.id, role, op.method, op.path, expected, response.getStatus(), invocations, response.getHeader("Cache-Control"));
        assertEquals(expected, response.getStatus(), op.id + " " + role);
        assertEquals(expected < 400 ? 1 : 0, invocations, "actual production controller invocation count");
        if (expected >= 400) {
            denied(response, expected, op.path);
            verifyNoInteractions(foods, carts, orders, register, login);
        } else {
            assertEquals(1, mockingDetails(serviceFor(op.id)).getInvocations().size(), "delegate exactly once");
            if (op.id.equals("UC09")) verify(carts).getCart(4L);
            if (op.id.equals("UC13")) { verify(orders).create(eq(4L), any()); assertEquals("/api/orders/1001", response.getHeader("Location")); }
            if (op.id.equals("UC18")) verify(orders).list(role.equals("CUSTOMER") ? 4L : 2L, Role.valueOf(role), null, null, 0, 20);
        }
    }
    @ParameterizedTest @ValueSource(strings = {"ANONYMOUS", "CUSTOMER", "EMPLOYEE", "ADMIN"})
    void registeredUnlistedRouteMustNeverInvokeController(String role) throws Exception {
        assertTrue(mappings.getHandlerMethods().values().stream().anyMatch(h -> h.getBeanType() == UnlistedProbe.class), "route must be registered, not a 404");
        int expected = role.equals("ANONYMOUS") ? 401 : 403;
        var response = http.perform(request("GET", "/phase2-unlisted/probe", null, role)).andReturn().getResponse();
        record("D-UNLISTED", role, "GET", "/phase2-unlisted/probe", expected, response.getStatus(), probe.calls.get(), response.getHeader("Cache-Control"));
        assertAll(() -> assertEquals(expected, response.getStatus()), () -> assertEquals(0, probe.calls.get()),
                () -> denied(response, expected, "/phase2-unlisted/probe"));
        verifyNoInteractions(foods, carts, orders, register, login);
    }
    @ParameterizedTest @ValueSource(strings = {"/api/cart", "/phase2-unlisted/probe", "/api/foods"})
    void invalidBearerNeverReachesControllerInProtectedChain(String path) throws Exception {
        var response = http.perform(request("GET", path, null, "invalid")).andReturn().getResponse();
        record("D-INVALID", "INVALID", "GET", path, 401, response.getStatus(), controllerCalls() + probe.calls.get(), response.getHeader("Cache-Control"));
        denied(response, 401, path);
        assertEquals(0, controllerCalls() + probe.calls.get());
        verifyNoInteractions(foods, carts, orders, register, login);
    }
    private MockHttpServletRequestBuilder request(String method, String path, String body, String role) {
        var request = org.springframework.test.web.servlet.request.MockMvcRequestBuilders.request(org.springframework.http.HttpMethod.valueOf(method), path);
        if (!role.equals("ANONYMOUS")) request.header("Authorization", "Bearer " + role);
        if (body != null) request.contentType("application/json").content(body);
        return request;
    }
    private int controllerCalls() {
        return Stream.of(authController, foodController, cartController, orderController)
                .mapToInt(c -> (int) mockingDetails(c).getInvocations().stream()
                        .filter(i -> i.getMethod().getDeclaringClass() != Object.class).count()).sum();
    }
    private Object serviceFor(String id) {
        int uc = Integer.parseInt(id.substring(2));
        return uc == 1 ? register : uc == 2 ? login : uc <= 8 ? foods : uc <= 12 ? carts : orders;
    }
    private void denied(org.springframework.mock.web.MockHttpServletResponse response, int status, String path) throws Exception {
        assertEquals(status, response.getStatus());
        assertEquals("no-store", response.getHeader("Cache-Control"));
        if (status == 401) assertEquals("Bearer", response.getHeader("WWW-Authenticate"));
        var error = json.readTree(response.getContentAsString());
        assertEquals(status, error.path("status").asInt());
        assertEquals(status == 401 ? "UNAUTHENTICATED" : "FORBIDDEN", error.path("code").asText());
        assertEquals(path, error.path("path").asText());
        assertEquals(status == 401 ? "Cần token hợp lệ." : "Không có quyền truy cập.", error.path("message").asText());
        if (status == 403) assertNull(response.getHeader("WWW-Authenticate"));
    }
    private void record(String id, String role, String method, String path, int expected, int actual, int calls, String cache) throws Exception {
        Files.createDirectories(OUTPUT);
        Map<String, Object> record = new LinkedHashMap<>();
        record.put("task", "G4-D-01"); record.put("id", id); record.put("caller", role);
        record.put("method", method); record.put("path", path); record.put("expectedStatus", expected);
        record.put("actualStatus", actual); record.put("controllerInvocations", calls); record.put("cacheControl", cache);
        record.put("sourceSha", System.getProperty("byteme.source.sha", "UNRECORDED"));
        record.put("patchSha256", System.getProperty("byteme.patch.sha256", "UNRECORDED"));
        record.put("classification", actual == expected ? "OBSERVED_EXPECTATION_MATCH" : id.equals("D-UNLISTED") ? "EXPECTED_BASELINE_RED" : "UNEXPECTED_FAILURE");
        record.put("limitations", "Real production filter chains, mocked JWT decoding/services; not persistence/ownership/integrated acceptance; Huy review pending");
        json.writerWithDefaultPrettyPrinter().writeValue(OUTPUT.resolve(id + "-" + role + "-" + UUID.randomUUID() + ".json").toFile(), record);
    }
    @RestController
    static class UnlistedProbe {
        final AtomicInteger calls = new AtomicInteger();
        final AtomicInteger infrastructureCalls = new AtomicInteger();
        @GetMapping({"/actuator/health", "/swagger-ui/index.html"})
        Map<String, String> publicInfrastructure() { infrastructureCalls.incrementAndGet(); return Map.of("result", "public-fixture"); }
        @GetMapping("/phase2-unlisted/probe") Map<String, String> probe() {
            calls.incrementAndGet(); return Map.of("probe", "reached");
        }
    }
}
