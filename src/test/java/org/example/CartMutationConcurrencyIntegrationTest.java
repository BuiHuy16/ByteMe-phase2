package org.example;

import org.example.service.*;
import org.example.dto.*;
import org.example.entity.*;
import org.example.shared.api.*;
import org.junit.jupiter.api.*;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Import;
import org.springframework.beans.factory.SmartInitializingSingleton;
import org.springframework.aop.framework.Advised;
import org.aopalliance.intercept.MethodInterceptor;
import org.springframework.transaction.support.TransactionSynchronizationManager;
import org.springframework.transaction.support.TransactionSynchronization;
import org.hibernate.resource.jdbc.spi.StatementInspector;
import org.example.repository.CartRepository;
import org.example.repository.UserRepository;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.init.ResourceDatabasePopulator;
import org.springframework.core.io.ClassPathResource;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.testcontainers.containers.MySQLContainer;
import org.testcontainers.junit.jupiter.*;

import java.util.*;
import java.sql.Connection;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
@Testcontainers
@Import(CartMutationConcurrencyIntegrationTest.LockObserverConfiguration.class)
class CartMutationConcurrencyIntegrationTest {
    @Container static MySQLContainer<?> mysql = new MySQLContainer<>("mysql:8.4")
            .withDatabaseName("cart_diagnostic").withInitScript("db/schema.sql");
    @DynamicPropertySource static void props(DynamicPropertyRegistry p) {
        p.add("spring.datasource.url", mysql::getJdbcUrl);
        p.add("spring.datasource.username", mysql::getUsername);
        p.add("spring.datasource.password", mysql::getPassword);
        p.add("spring.jpa.properties.hibernate.session_factory.statement_inspector", () -> SqlTimeline.class.getName());
        TestAuthKeys.register(p);
    }
    @Autowired CartService cart;
    @Autowired OrderService orders;
    @Autowired JdbcTemplate db;
    @Autowired MockMvc http;
    @Autowired ObjectMapper json;
    @Autowired TokenIssuer tokens;
    static final AtomicInteger failures = new AtomicInteger();
    static final AtomicReference<Gate> gate = new AtomicReference<>();
    static final ThreadLocal<Boolean> worker = ThreadLocal.withInitial(() -> false);
    static final ThreadLocal<String> actor = new ThreadLocal<>();
    static volatile boolean firstCartRace;
    static volatile boolean differentUserFirstCartRace;
    static final class Gate {
        final CyclicBarrier barrier = new CyclicBarrier(2);
        final AtomicInteger activeTransactions = new AtomicInteger();
        final ConcurrentLinkedQueue<String> events = new ConcurrentLinkedQueue<>();
    }
    public static final class SqlTimeline implements StatementInspector {
        @Override public String inspect(String sql) {
            Gate g=gate.get();
            if (g!=null && worker.get()) g.events.add(actor.get()+":SQL:"+sql.replaceAll("\\s+"," "));
            return sql;
        }
    }
    @TestConfiguration static class LockObserverConfiguration {
        @Bean SmartInitializingSingleton cartLockObserver(CartRepository carts, UserRepository users, JdbcTemplate db) {
            return () -> {
                install(carts, "findByUserIdForUpdate", false, db);
                install(users, "findByIdForUpdate", true, db);
            };
        }
        private void install(Object bean, String method, boolean firstOnly, JdbcTemplate db) {
            ((Advised) bean).addAdvice(0, (MethodInterceptor) invocation -> {
                Gate g = gate.get();
                if (worker.get() && g != null && !differentUserFirstCartRace && firstCartRace == firstOnly
                        && invocation.getMethod().getName().equals(method)) {
                    if (!TransactionSynchronizationManager.isActualTransactionActive())
                        throw new AssertionError("Lock call outside service transaction");
                    g.activeTransactions.incrementAndGet();
                    String who=actor.get();
                    g.events.add(who+":LOCK_ATTEMPT:"+method);
                    TransactionSynchronizationManager.registerSynchronization(new TransactionSynchronization() {
                        @Override public void afterCompletion(int status) {
                            g.events.add(who+":"+(status==STATUS_COMMITTED?"COMMIT":"ROLLBACK"));
                        }
                    });
                    g.barrier.await(10, TimeUnit.SECONDS);
                }
                try {
                    Object result=invocation.proceed();
                    if (worker.get() && g!=null && differentUserFirstCartRace
                            && method.equals("findByUserIdForUpdate")
                            && invocation.getMethod().getName().equals(method)) {
                        Integer springIsolation=TransactionSynchronizationManager.getCurrentTransactionIsolationLevel();
                        String mysqlIsolation=db.queryForObject("SELECT @@session.transaction_isolation", String.class);
                        org.junit.jupiter.api.Assertions.assertEquals(Connection.TRANSACTION_READ_COMMITTED, springIsolation);
                        org.junit.jupiter.api.Assertions.assertEquals("READ-COMMITTED", mysqlIsolation);
                        g.events.add(actor.get()+":ISOLATION:"+mysqlIsolation);
                        if (((Optional<?>) result).isEmpty()) {
                            g.activeTransactions.incrementAndGet();
                            g.events.add(actor.get()+":EMPTY_CART_LOCKING_READ");
                            g.barrier.await(10, TimeUnit.SECONDS);
                        }
                    }
                    if (worker.get() && g!=null && invocation.getMethod().getName().equals(method))
                        g.events.add(actor.get()+":LOCK_ACQUIRED:"+method);
                    return result;
                } catch (Throwable error) {
                    if (worker.get() && g!=null && invocation.getMethod().getName().equals(method))
                        g.events.add(actor.get()+":LOCK_FAILED:"+error.getClass().getSimpleName());
                    throw error;
                }
            });
        }
    }
    record Outcome(boolean ok, String type) {}
    record State(int stock, int cart1, int cart2, int orders, int ordered1, int ordered2) {}

    @BeforeEach void resetRaceMode() { firstCartRace=false; differentUserFirstCartRace=false; }
    void reset() {
        for (String t: List.of("order_items","orders","cart_items","carts","foods","categories","users")) db.update("DELETE FROM " + t);
        new ResourceDatabasePopulator(new ClassPathResource("db/seed.sql")).execute(Objects.requireNonNull(db.getDataSource()));
        for (String t: List.of("order_items","orders","cart_items","carts")) db.update("DELETE FROM " + t);
        db.update("UPDATE foods SET stock_quantity=100, status='ACTIVE' WHERE id IN (1,2)");
    }
    long item(long food, int qty) {
        cart.addToCart(4, new AddToCartRequest(food,qty));
        return db.queryForObject("SELECT ci.id FROM cart_items ci JOIN carts c ON c.id=ci.cart_id WHERE c.user_id=4 AND ci.food_id=?",Long.class,food);
    }
    Outcome checkout() { try { orders.create(4,new CreateOrderRequest(OrderType.DINE_IN,"T1",null,null,null,PaymentMethod.CASH,null)); return new Outcome(true,"201"); }
        catch (Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome add(long food,int qty) { try { cart.addToCart(4,new AddToCartRequest(food,qty)); return new Outcome(true,"200"); }
        catch (Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome update(long id,int qty) { try { cart.updateCartItem(4,id,new UpdateCartItemRequest(qty)); return new Outcome(true,"200"); }
        catch (Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome remove(long id) { try { cart.removeCartItem(4,id); return new Outcome(true,"200"); }
        catch (Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    String bearer() { return bearer(4); }
    String bearer(long userId) { return "Bearer "+tokens.issue(new AuthenticatedUser(Long.toString(userId),Role.CUSTOMER)).value(); }
    Outcome httpUpdate(long id,int qty) { try { var r=http.perform(put("/api/cart/items/"+id).header("Authorization",bearer()).contentType("application/json").content("{\"quantity\":"+qty+"}")).andReturn().getResponse(); return new Outcome(r.getStatus()==200,r.getStatus()+":"+r.getContentAsString()); }
        catch(Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome httpAdd(long food,int qty) { return httpAdd(4, food, qty); }
    Outcome httpAdd(long userId,long food,int qty) { try { var r=http.perform(post("/api/cart/items").header("Authorization",bearer(userId)).contentType("application/json").content("{\"foodId\":"+food+",\"quantity\":"+qty+"}")).andReturn().getResponse(); return new Outcome(r.getStatus()==200,r.getStatus()+":"+r.getContentAsString()); }
        catch(Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome httpRemove(long id) { try { var r=http.perform(delete("/api/cart/items/"+id).header("Authorization",bearer())).andReturn().getResponse(); return new Outcome(r.getStatus()==200,r.getStatus()+":"+r.getContentAsString()); }
        catch(Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    Outcome httpCheckout() { try { var r=http.perform(post("/api/orders").header("Authorization",bearer()).contentType("application/json").content("{\"orderType\":\"DINE_IN\",\"tableNumber\":\"T1\",\"paymentMethod\":\"CASH\"}")).andReturn().getResponse(); return new Outcome(r.getStatus()==201,r.getStatus()+":"+r.getContentAsString()); }
        catch(Exception e) { return new Outcome(false,e.getClass().getSimpleName()); } }
    State state() {
        int stock=db.queryForObject("SELECT stock_quantity FROM foods WHERE id=1",Integer.class);
        int c1=db.queryForObject("SELECT COALESCE(SUM(ci.quantity),0) FROM cart_items ci JOIN carts c ON c.id=ci.cart_id WHERE c.user_id=4 AND ci.food_id=1",Integer.class);
        int c2=db.queryForObject("SELECT COALESCE(SUM(ci.quantity),0) FROM cart_items ci JOIN carts c ON c.id=ci.cart_id WHERE c.user_id=4 AND ci.food_id=2",Integer.class);
        int n=db.queryForObject("SELECT COUNT(*) FROM orders WHERE user_id=4",Integer.class);
        int o1=db.queryForObject("SELECT COALESCE(SUM(oi.quantity),0) FROM order_items oi JOIN orders o ON o.id=oi.order_id WHERE o.user_id=4 AND oi.food_id=1",Integer.class);
        int o2=db.queryForObject("SELECT COALESCE(SUM(oi.quantity),0) FROM order_items oi JOIN orders o ON o.id=oi.order_id WHERE o.user_id=4 AND oi.food_id=2",Integer.class);
        return new State(stock,c1,c2,n,o1,o2);
    }
    List<Outcome> race(Callable<Outcome> a,Callable<Outcome> b) throws Exception {
        ExecutorService pool=Executors.newFixedThreadPool(2); CountDownLatch start=new CountDownLatch(1);
        Gate current=new Gate(); gate.set(current);
        try { Future<Outcome> x=pool.submit(()->{worker.set(true);actor.set("A");try {start.await();return a.call();} finally {worker.remove();actor.remove();}}); Future<Outcome> y=pool.submit(()->{worker.set(true);actor.set("B");try {start.await();return b.call();} finally {worker.remove();actor.remove();}}); start.countDown();
            List<Outcome> result=List.of(x.get(15,TimeUnit.SECONDS),y.get(15,TimeUnit.SECONDS));
            org.junit.jupiter.api.Assertions.assertEquals(2,current.activeTransactions.get(),"both transactions must reach lock barrier");
            lastEvents=current.events.toString();
            return result;
        }
        finally {gate.set(null);pool.shutdownNow();}
    }
    static volatile String lastEvents;
    void verify(String name,int round,List<Outcome> o,State s,boolean valid) {
        System.out.println("G4-CA-ROUND scenario="+name+" round="+round
                +" http="+o.stream().map(x -> x.type().split(":",2)[0]).toList()
                +" committed="+o.stream().map(Outcome::ok).toList()+" state="+s+" serial="+valid
                +" bodies="+o.stream().map(Outcome::type).toList()+" timeline="+lastEvents);
        if(!valid) failures.incrementAndGet();
        org.junit.jupiter.api.Assertions.assertTrue(valid, () -> name+" round="+round+" outcomes="+o+" state="+s);
        for (Outcome x:o) if (!x.ok()) {
            boolean expected = x.type().startsWith("409:") || x.type().startsWith("404:")
                    || x.type().startsWith("400:") && x.type().contains("EMPTY_CART");
            org.junit.jupiter.api.Assertions.assertTrue(expected,
                    () -> name+" unexpected HTTP/exception: "+o);
        }
    }
    @Test void addNewVsCheckout() throws Exception {
        for(int i=0;i<45;i++) { reset(); item(1,1);
            List<Outcome> o=race(()->httpAdd(2,1),this::httpCheckout); State s=state();
            boolean valid=s.stock==100-s.ordered1 && s.ordered1+s.cart1==1
                && s.ordered2+s.cart2==(o.get(0).ok()?1:0)
                && s.orders==(o.get(1).ok()?1:0);
            verify("add-new",i,o,s,valid);
        }
        System.out.println("G4-CA add-new: 45 concurrent-start rounds PASS");
    }
    @Test void addExistingVsCheckout() throws Exception {
        for(int i=0;i<45;i++) { reset(); item(1,1);
            List<Outcome> o=race(()->httpAdd(1,1),this::httpCheckout); State s=state();
            boolean valid=s.stock==100-s.ordered1 && s.ordered1+s.cart1==1+(o.get(0).ok()?1:0)
                && s.orders==(o.get(1).ok()?1:0);
            verify("add-existing",i,o,s,valid);
        }
        System.out.println("G4-CA add-existing: 45 concurrent-start rounds PASS");
    }
    @Test void updateVsCheckout() throws Exception {
        for(int i=0;i<45;i++) { reset(); long id=item(1,1);
            List<Outcome> o=race(()->httpUpdate(id,2),this::httpCheckout); State s=state();
            boolean valid=s.stock==100-s.ordered1 && s.orders==(o.get(1).ok()?1:0)
                && (o.get(0).ok()? (s.ordered1==2 && s.cart1==0 || s.orders==0 && s.cart1==2)
                    : (s.ordered1==1 && s.cart1==0 || s.orders==0 && s.cart1==1));
            verify("update",i,o,s,valid);
        }
        System.out.println("G4-CA update: 45 concurrent-start rounds PASS");
    }
    @Test void removeVsCheckout() throws Exception {
        for(int i=0;i<45;i++) { reset(); long id=item(1,1);
            List<Outcome> o=race(()->httpRemove(id),this::httpCheckout); State s=state();
            boolean valid=s.stock==100-s.ordered1 && s.cart1==0
                && (o.get(0).ok()? !o.get(1).ok() && s.orders==0 : o.get(1).ok() && s.orders==1 && s.ordered1==1);
            verify("remove",i,o,s,valid);
        }
        System.out.println("G4-CA remove: 45 concurrent-start rounds PASS");
    }
    @Test void firstCart() throws Exception {
        firstCartRace=true;
        for(int i=0;i<45;i++) { reset();
            List<Outcome> o=race(()->httpAdd(1,1),()->httpAdd(2,1)); State s=state();
            int carts=db.queryForObject("SELECT COUNT(*) FROM carts WHERE user_id=4",Integer.class);
            boolean valid=carts==1 && s.cart1==(o.get(0).ok()?1:0) && s.cart2==(o.get(1).ok()?1:0)
                && s.orders==0 && s.stock==100;
            verify("first-cart",i,o,s,valid);
        }
        firstCartRace=false;
        System.out.println("G4-CA first-cart: 45 concurrent-start rounds PASS");
    }
    @Test void firstCartDifferentUsers() throws Exception {
        differentUserFirstCartRace=true;
        for(int i=0;i<45;i++) { reset();
            List<Outcome> outcomes=race(()->httpAdd(4,1,1),()->httpAdd(5,2,1));
            int carts=db.queryForObject("SELECT COUNT(*) FROM carts WHERE user_id IN (4,5)", Integer.class);
            int first=db.queryForObject("SELECT COUNT(*) FROM cart_items ci JOIN carts c ON c.id=ci.cart_id WHERE c.user_id=4 AND ci.food_id=1 AND ci.quantity=1",Integer.class);
            int second=db.queryForObject("SELECT COUNT(*) FROM cart_items ci JOIN carts c ON c.id=ci.cart_id WHERE c.user_id=5 AND ci.food_id=2 AND ci.quantity=1",Integer.class);
            int orders=db.queryForObject("SELECT COUNT(*) FROM orders WHERE user_id IN (4,5)",Integer.class);
            boolean valid=outcomes.stream().allMatch(Outcome::ok) && carts==2 && first==1 && second==1 && orders==0;
            System.out.println("G4-CA-ROUND scenario=first-cart-different-users round="+i+" overlap=2 http="
                    +outcomes.stream().map(x->x.type().split(":",2)[0]).toList()
                    +" carts="+carts+" items="+first+","+second+" orders="+orders+" serial="+valid
                    +" timeline="+lastEvents);
            org.junit.jupiter.api.Assertions.assertTrue(valid, "Different-user first-cart round "+i);
        }
        differentUserFirstCartRace=false;
        System.out.println("G4-CA first-cart-different-users: 45 overlapping rounds PASS");
    }
}

