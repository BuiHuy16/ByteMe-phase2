package org.example;

import com.fasterxml.jackson.databind.ObjectMapper;
import java.nio.file.*;
import java.sql.SQLException;
import java.time.Instant;
import java.util.*;
import java.util.concurrent.*;
import org.example.common.GlobalErrors;
import org.example.repository.*;
import org.hibernate.resource.jdbc.spi.StatementInspector;
import org.junit.jupiter.api.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.*;
import org.springframework.context.annotation.*;
import org.springframework.core.io.ClassPathResource;
import org.springframework.dao.PessimisticLockingFailureException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.init.ResourceDatabasePopulator;
import org.springframework.test.context.*;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.web.bind.annotation.*;
import org.testcontainers.containers.MySQLContainer;
import org.testcontainers.junit.jupiter.*;
import static org.junit.jupiter.api.Assertions.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;

@SpringBootTest @ActiveProfiles("test") @Testcontainers
@Import(RepositoryNowaitIntegrationTest.ProbeConfiguration.class)
@Timeout(30)
class RepositoryNowaitIntegrationTest {
    @Container static final MySQLContainer<?> MYSQL = new MySQLContainer<>("mysql:8.4")
            .withDatabaseName("repository_nowait").withInitScript("db/schema.sql");
    @DynamicPropertySource static void database(DynamicPropertyRegistry p) {
        p.add("spring.datasource.url", MYSQL::getJdbcUrl); p.add("spring.datasource.username", MYSQL::getUsername);
        p.add("spring.datasource.password", MYSQL::getPassword); TestAuthKeys.register(p);
        p.add("spring.jpa.properties.hibernate.session_factory.statement_inspector", () -> SqlCapture.class.getName());
    }
    public static class SqlCapture implements StatementInspector {
        static final Queue<String> SQL = new ConcurrentLinkedQueue<>();
        public String inspect(String sql) { SQL.add(sql); return sql; }
    }
    @Autowired JdbcTemplate db;
    @Autowired TransactionTemplate transactions;
    @Autowired CartRepository carts;
    @Autowired FoodRepository foods;
    @Autowired OrderRepository orders;
    @Autowired LockProbeGateway gateway;
    @Autowired ObjectMapper json;
    @BeforeEach void seed() {
        for (String table : List.of("order_items","orders","cart_items","carts","foods","categories","users")) db.update("DELETE FROM "+table);
        new ResourceDatabasePopulator(new ClassPathResource("db/seed.sql")).execute(Objects.requireNonNull(db.getDataSource()));
        SqlCapture.SQL.clear();
    }
    @Test void lockingQueriesReturnAscendingDistinctFoodsAndMissingOptionals() {
        transactions.executeWithoutResult(s -> {
            assertEquals(List.of(1L,2L,14L), foods.findAllByIdForUpdate(List.of(14L,2L,1L,2L)).stream().map(f -> f.getId()).toList());
            assertTrue(carts.findByUserIdForUpdate(4L).isPresent());
            assertTrue(orders.findByIdForUpdate(1001L).isPresent());
            assertTrue(carts.findByUserIdForUpdate(-1L).isEmpty());
            assertTrue(orders.findByIdForUpdate(-1L).isEmpty());
        });
        assertTrue(SqlCapture.SQL.stream().anyMatch(s -> s.toLowerCase().contains("order by") && s.toLowerCase().contains("for update nowait")));
        String batchSql = SqlCapture.SQL.stream().filter(sql -> sql.contains("from foods ") && sql.contains("order by")).findFirst().orElseThrow();
        var plan = db.queryForObject("EXPLAIN FORMAT=JSON " + batchSql, String.class, 14L,2L,1L,2L);
        assertTrue(plan.contains("\"key\": \"PRIMARY\""), "ordered locking read must use primary-key traversal");
        assertFalse(plan.contains("\"using_filesort\": true"), "ORDER BY must not sort after arbitrary row locking");
        Path output = Path.of(System.getProperty("byteme.evidence.dir", "target/nowait-evidence"));
        try { Files.createDirectories(output); Files.writeString(output.resolve("food-batch-explain-"+UUID.randomUUID()+".json"),plan); }
        catch (java.io.IOException failure) { throw new java.io.UncheckedIOException(failure); }

    }
    private void lock(String kind) {
        switch(kind) {
            case "CART" -> assertTrue(carts.findByUserIdForUpdate(4L).isPresent());
            case "FOOD" -> assertEquals(1,foods.findAllByIdForUpdate(List.of(1L)).size());
            case "ORDER" -> assertTrue(orders.findByIdForUpdate(1001L).isPresent());
            default -> throw new IllegalArgumentException(kind);
        }
    }
    @ParameterizedTest @ValueSource(strings={"CART","FOOD","ORDER"})
    void actualRepositoriesFailFastRollbackAndMapTo409(String kind) throws Exception {
        int markerBefore = db.queryForObject("SELECT stock_quantity FROM foods WHERE id=14",Integer.class);
        var ready=new CountDownLatch(1);var release=new CountDownLatch(1);
        var pool=Executors.newFixedThreadPool(2);var timer=Executors.newSingleThreadScheduledExecutor();
        long[] holderConnection={0},held={0}; long started=System.nanoTime();
        List<String> causes=new CopyOnWriteArrayList<>();Map<String,Object> evidence=new LinkedHashMap<>();
        var holder=pool.submit(() -> transactions.executeWithoutResult(s -> {
            lock(kind);holderConnection[0]=db.queryForObject("SELECT CONNECTION_ID()",Long.class);
            long acquired=System.nanoTime(); ready.countDown();
            try {if(!release.await(10,TimeUnit.SECONDS))throw new AssertionError("holder release timeout");}
            catch(InterruptedException e){Thread.currentThread().interrupt();throw new AssertionError(e);}
            held[0]=System.nanoTime()-acquired;
        }));
        try {
            assertTrue(ready.await(10,TimeUnit.SECONDS));
            timer.schedule(release::countDown,3200,TimeUnit.MILLISECONDS);
            var http=MockMvcBuilders.standaloneSetup(new LockProbeController(gateway,causes)).setControllerAdvice(new GlobalErrors()).build();
            var contender=pool.submit(() -> http.perform(post("/repository-probe/"+kind)).andReturn().getResponse());
            var response=contender.get(2,TimeUnit.SECONDS);
            assertFalse(holder.isDone(),"holder must still own lock after contender rollback/HTTP response");
            evidence.put("response_status",response.getStatus());evidence.put("response_body",response.getContentAsString());
            evidence.put("cache_control",Objects.toString(response.getHeader("Cache-Control"),""));
            assertEquals(409,response.getStatus());assertEquals("CONCURRENT_UPDATE",json.readTree(response.getContentAsString()).path("code").asText());
            assertEquals("no-store",response.getHeader("Cache-Control"));assertNull(response.getHeader("Retry-After"));
            assertFalse(response.getContentAsString().contains("3572"));
            assertTrue(gateway.connectionId()>0);
            assertTrue(gateway.elapsedNanos()>0);
            assertNotEquals(holderConnection[0],gateway.connectionId());
            assertTrue(gateway.elapsedNanos()<TimeUnit.SECONDS.toNanos(1),"PROVISIONAL target <1000ms; not official threshold approval");
            assertTrue(causes.stream().anyMatch(c -> c.contains("CannotAcquireLockException")||c.contains("PessimisticLock")));
            assertTrue(causes.stream().anyMatch(c -> c.contains("3572")));
            assertTrue(SqlCapture.SQL.stream().anyMatch(sql -> sql.toLowerCase().contains("for update nowait")));
            assertEquals(markerBefore,db.queryForObject("SELECT stock_quantity FROM foods WHERE id=14",Integer.class),"marker update rolls back with failed lock");
            holder.get(6,TimeUnit.SECONDS);
            assertTrue(held[0]>TimeUnit.SECONDS.toNanos(3));
            transactions.executeWithoutResult(s -> lock(kind)); // locks are usable after completion
            evidence.put("result","LOCAL_VERIFIED_PROVISIONAL_TARGET");
        } finally {
            release.countDown();timer.shutdownNow();pool.shutdownNow();assertTrue(pool.awaitTermination(5,TimeUnit.SECONDS));
            evidence.put("kind",kind);evidence.put("source_sha",System.getProperty("byteme.source.sha","UNRECORDED"));
            evidence.put("patch_sha256",System.getProperty("byteme.patch.sha256","UNRECORDED"));
            evidence.put("holder_connection",holderConnection[0]);evidence.put("contender_connection",gateway.connectionId());
            evidence.put("contender_elapsed_ns",gateway.elapsedNanos());evidence.put("holder_lock_held_ns",held[0]);
            evidence.put("cause_chain",causes);evidence.put("sql",new ArrayList<>(SqlCapture.SQL));
            evidence.put("target","PROVISIONAL_TECHNICAL_TARGET — HUMAN_APPROVAL_PENDING");
            evidence.put("scope","Actual ORM repositories -> transactional gateway -> real GlobalErrors; test-only route, production mutation proof still required");
            evidence.put("total_ns",System.nanoTime()-started);
            Path out=Path.of(System.getProperty("byteme.evidence.dir","target/nowait-evidence"));Files.createDirectories(out);
            json.writerWithDefaultPrettyPrinter().writeValue(out.resolve(kind+"-"+UUID.randomUUID()+".json").toFile(),evidence);
        }
    }
    @TestConfiguration(proxyBeanMethods=false) static class ProbeConfiguration {
        @Bean LockProbeGateway lockProbeGateway(CartRepository c,FoodRepository f,OrderRepository o,JdbcTemplate db) {return new LockProbeGateway(c,f,o,db);}
    }
    public static class LockProbeGateway {
        final CartRepository carts;final FoodRepository foods;final OrderRepository orders;final JdbcTemplate db;
        volatile long connection,elapsedNanos;
        LockProbeGateway(CartRepository c,FoodRepository f,OrderRepository o,JdbcTemplate d){carts=c;foods=f;orders=o;db=d;}
        public long connectionId() { return connection; }
        public long elapsedNanos() { return elapsedNanos; }
        @Transactional public void probe(String kind) {
            connection=db.queryForObject("SELECT CONNECTION_ID()",Long.class);
            db.update("UPDATE foods SET stock_quantity=stock_quantity+1 WHERE id=14");
            long start=System.nanoTime();
            try {switch(kind){case "CART" -> carts.findByUserIdForUpdate(4L);case "FOOD" -> foods.findAllByIdForUpdate(List.of(1L));case "ORDER" -> orders.findByIdForUpdate(1001L);default -> throw new IllegalArgumentException(kind);}}
            finally {elapsedNanos=System.nanoTime()-start;}
        }
    }
    @RestController static class LockProbeController {
        final LockProbeGateway gateway;final List<String> causes;
        LockProbeController(LockProbeGateway g,List<String> c){gateway=g;causes=c;}
        @PostMapping("/repository-probe/{kind}") void probe(@PathVariable String kind) {
            try {gateway.probe(kind);}catch(RuntimeException e){
                for(Throwable t=e;t!=null;t=t.getCause())causes.add(t.getClass().getName()+(t instanceof SQLException sql?" vendor="+sql.getErrorCode()+" state="+sql.getSQLState():""));
                if(!(e instanceof PessimisticLockingFailureException))throw new AssertionError("Unexpected exception translation",e);
                throw e;
            }
        }
    }
}
