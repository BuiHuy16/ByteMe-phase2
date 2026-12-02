# Executable concurrency test specification

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Đồng bộ fixture/observer/transactions/assertions với actual methods

**Phạm vi / Task IDs:** Không tạo test code hoặc run tests · A01 /03/05/06/08; G5-03.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current implementation và evidence boundary

A đã vào main qua f81378c → c63ece3 trước B; branch tên chuẩn `feature/g4-a-pessimistic-locking` vẫn b10fbe6 không phải actual implementation head. [A08-full-regression.json](../Evidence/deferred-20261201T103453Z/A08-full-regression.json) ghi 164/164 PASS trên base b10fbe6 +patch SHA f4385276 …;13/13 archived source hashes khớp f81378c. Main hiện A+B khác3 shared files do B, nên old A PASS không là new integrated proof. A09 DONE theo canonical PR6one-time decisionbasis; A01 …08 TODO, OD01/ A03 scope chưa có disposition riêng rõ ràng. Không cần implement lại A; cần review/reconciliation/official integrated verification.

## Common fixture/harness contract

 OrderConcurrencyIntegrationTest dùng @SpringBootTest /Testcontainers MySQL, committed fixtures trước workers, stock 10/C1cartq7cho2customers, C2samecartq2, C4 admin set 20/checkoutq3. Workers gọi proxiedservice/HTTP, không new Service by pass transaction. Fresh DB state từ connection/transaction sau worker completion; expected injectedfailure tách targeted unexpected5xx.

Observer `SmartInitializingSingleton` giữ originalAdvisedSpringproxies, addAdvice (0) để observe actual method entry/exit và delegate đúng 1 lần; ThreadLocal actor/scenario để chỉ gate test worker. Nó kiểm transaction active, transactionbound CONNECTION_ID, ghi COMMIT/ROLLBACK qua TransactionSynchronization, latches phối hợp. Không productionhook, không đổi lock/transaction behavior. `observerKeepsOriginalProxiesAndDelegatesReadExactlyOnce` kiểm premise.

 BASELINE_READ_SCHEDULE đặt overlap tại old read; TARGET_LOCK_CONTENTION giữ actual rowlock tới contender completion. HTTPbarrier đơn lẻ không đủ. Contentionproof cần khácconnection, overlappingtransactionintervals, holderchưanhả, actual NOWAIT SQL/typed cause, final DB checks. Timeout chỉ harness guard, không elapsedSLO.

## Actual test methods

| File/line | Method | Requirement mapping | Available result |
|---|---|---|---|
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:157 | c1DistinctCartsCannotCommitMoreUnitsThanInitialStock | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:187 | c2SameCartCommitsAtMostOnceWithoutServerError | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:210 | c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:241 | laterFoodRejectionRollsBackEarlierReservation | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:259 | clearFailureAfterOrderSaveRollsBackAllDatabaseEffects | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:276 | holderContenderSkeletonUsesIndependentConnectionsAndBoundedRelease | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:318 | observerKeepsOriginalProxiesAndDelegatesReadExactlyOnce | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:336 | preIntegrationC1CampaignHasEligibleTransactionOverlap | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:341 | reversedMultiFoodCartsHaveConsistentStockAndNoDeadlock | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderConcurrencyIntegrationTest.java:399 | concurrentCancellationReleasesStockAtMostOnce | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ RepositoryNowaitIntegrationTest.java:59 | lockingQueriesReturnAscendingDistinctFoodsAndMissingOptionals | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ RepositoryNowaitIntegrationTest.java:85 | actualRepositoriesFailFastRollbackAndMapTo409 | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ FoodBatchStockTest.java:22 | laterRowFailureDoesNotMutateEarlierManagedRow | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ FoodBatchStockTest.java:31 | reserveLocksSortedIdsOnceAndReturnsImmutableSnapshots | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ FoodBatchStockTest.java:38 | releasePermitsInactiveButOverflowDoesNotPartiallyMutate | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ FoodBatchStockTest.java:45 | invalidQuantityRejectedBeforeDatabaseAccessAndEmptyBatchIsNoop | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderMutationBatchTest.java:23 | cancellationAggregatesRepeatedFoodAndLocksOrderBeforeOneRelease | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderMutationBatchTest.java:28 | releaseFailureLeavesStatusAndCancellationTimestampUnchanged | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |
| src/test/java/org/example/ OrderMutationBatchTest.java:32 | quantityAggregationOverflowRejectsBeforeFoodMutation | A01 / A03 / A05 / A06 / A08 theo case; actual execution in A08 XML | PASS local snapshot; integrated G5 pending |

## Case assertions và classification

- C1: consumed committed≤initial, exactstockconservation/cartwinnerloser/header items; stock≥0 không đủ.
- C2:≤1 order/consumption; actualoverlaploser409, requests auth commit later EMPTY_CART 400 đúng.
- C4: finalserialset hoặc committed actor state; không dùng C1formula với absolute assignment.
- Rollback: later Food missing/inactive/insufficient no earlier managedmutation; clearfailureaftersave restoresstock/header/items/cart; cancellation overflow/status unchanged on failure.
- Reversedcarts: two food input orders khác nhau, observed SQL/plan và final state; no absolute deadlockguarantee.
- BEFOREexpectedRED phải do invariant/security outcome, không compile error/mocktrick; unexpected PASS không épRED. Initial observer/timer defects labelled harness, preserve both runs.
- Eligibleviolation vẫn FAIL ED eligible attempt, không gọiINVALID để bỏ denominator; invalid setup/missingoverlap/infra giữ riêng vàbổsungnewIDs tới≥45 eligible. INCONCLUSIVE khi thiếu premise/evidence.

## Future execution/acceptance

Full verify trên integrated source đã có @RepeatedTest (45), có thể dùng case evidence đó nếu đầy đủ; không rerun 45 vô cớ. Exact CP6 trong [playbook](../07_CODING_EXECUTION_PLAYBOOK.md). Minimum 45 actual eligible/0oversell/lost update/targeted5xx và C2/C4/rollback/API guards đúng; raw/source/patch/log preserved; Huy review. Source class name `preIntegrationC1CampaignHasEligibleTransactionOverlap` giữ nguyên dù được reuse trên official G5 source; official scope do run manifest/entryconditions, không renamecode trong docsphase.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Đặc tả kiểm thử concurrency

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Implemented test-first 01/12/2026:** [OrderConcurrencyIntegrationTest](../../../src/test/java/org/example/OrderConcurrencyIntegrationTest.java) trên branch A. [Raw counts](../Evidence/implementation-20261201T080424Z/A01-04-assertion-review-counts.json):8 invocations,5 PASS/3 Expected RED. `c1DistinctCartsCannotCommitMoreUnitsThanInitialStock`, `c2SameCartCommitsAtMostOnceWithoutServerError`, `c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome` có two transaction connections + overlap timeline và invariant violations. Hai `laterFoodRejectionRollsBackEarlierReservation` cases, `clearFailureAfterOrderSaveRollsBackAllDatabaseEffects`, `holderContenderSkeletonUsesIndependentConnectionsAndBoundedRelease`, `observerKeepsOriginalProxiesAndDelegatesReadExactlyOnce` PASS. TARGET_LOCK_CONTENTION chỉ là scaffold chưa chạy trên future repository methods; không phải application NOWAIT proof hay 45-round G5 verification. Xem [ledger](../IMPLEMENTATION_EXECUTION_LOG.md).

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-01, G4-A-03, G4-A-08, G5-03. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Hạ tầng và harness PLANNED

Dùng MySQL Testcontainers như [OrderIntegrationTest](../../../src/test/java/org/example/OrderIntegrationTest.java); capture image digest/actual version, Hibernate/dialect, isolation và source SHA. PLANNED file `OrderConcurrencyIntegrationTest.java` chưa tồn tại. Các mã `A-C1`, `A-C2`… dưới đây là test-case IDs đề xuất, không phải JUnit method đã có.

Không bọc cả test trong một rollback transaction làm workers không thấy fixture. Commit fixture trước start; mỗi worker gọi Spring proxied service trong transaction riêng và connection riêng. Read final state bằng JdbcTemplate/transaction mới sau commit/rollback. Không rely persistence-context cache. Dùng executor có deadline và shutdown trong finally; failure/future timeout giữ nguyên report, không retry.

Synchronization: ready latch cho cả worker, start barrier cho request, test-only observer/decorator latch tại boundary đã acquire lock để tạo contention thật. Không thay production API/behavior để thêm test hook. Ghi `lock_acquired`, `contender_started/finished`, `holder_released`; holder release trong finally. Không đặt barrier đợi cả hai acquire cùng exclusive lock vì deadlock harness. HTTP test phải gọi đúng controller/error handler; direct service test chỉ assert typed exception, không gán HTTP409 nếu chưa qua web boundary.

## Cases cụ thể

| Case | Preconditions / data / actors | Steps & synchronization | Expected HTTP / final DB | Failure / evidence |
|---|---|---|---|---|
| A-C1 | Hai CUSTOMER, hai cart, một ACTIVE Food stock10, mỗi cart q7 | Fixture commit; workers start barrier; test observer giữ winner sau Food lock, contender chạy khi lock còn giữ; release winner; đọc DB | Winner201, loser409 CONCURRENT_UPDATE khi contention; serialized loser có thể409 INSUFFICIENT_STOCK. Một new order q7, stock3; winner cart rỗng, loser còn7 | 201+201, sum14, stock≠10−sum, any5xx, wrong cart clear đều fail; raw responses/timeline/SQL state |
| A-C2 | Một CUSTOMER/cart q2, stock10 | T1 giữ Cart lock trước items; T2 checkout same cart; separate nonoverlap call sau T1 | T1 201, overlapped loser409 CONCURRENT_UPDATE; call sau commit400 EMPTY_CART. Chính xác một order q2, stock8, cart rỗng | >1 order/consumption, 5xx, wrong empty semantics fail; order/item/cart snapshots |
| A-C4 | ADMIN set stock20 và CUSTOMER q3, initial10 | Barrier + observer Food lock; ép cả hai thứ tự acquire qua hai subcases, thêm contention case | Both success thì final17/20; admin409+checkout201 thì final7; checkout409+admin200 thì final20. Failed checkout giữ cart/no new order | Both success final7 fail; any5xx fail; lưu status/body và commit outcome không chỉ stock |
| A-RB1 | Hai Food, Food thứ hai inactive hoặc insufficient | Checkout validate-all trước mutation; spy/unit kiểm Food1 chưa mutate; DB test assert rollback | 409 FOOD_UNAVAILABLE/INSUFFICIENT_STOCK; stocks, carts nguyên; 0 new headers/items | Chỉ kiểm rollback không đủ chứng minh validate-all-before-mutate; cần unit observation |
| A-RB2 | Cart hợp lệ; inject failure tại clearCart sau order save | Existing fault-injection pattern; gọi qua transaction proxy | Generic injected error theo existing contract; DB stock/cart/header/items rollback đầy đủ | Bất kỳ row commit một phần fail; expected synthetic500 không tính expected-contention5xx |
| A-ORDER | Existing PENDING Order q2, stock đã reserve | CUSTOMER cancel vs EMPLOYEE confirm/cancel/status, latch trên Order lock | State cuối thuộc valid transition; release đúng một lần khi cancelled; loser contested409 hoặc sau commit409 INVALID_ORDER_TRANSITION | Double release/invalid transition/timestamp loss/5xx fail; lưu order trước/sau |
| A-ASC | Hai cart có Food IDs thứ tự ngược | Lock sorted distinct IDs; concurrent checkout; deadline | Không deadlock do reverse order ở application; success items vẫn theo cart order; contention có typed409 | SQL acquisition order sai hoặc partial state fail; inspect query SQL và timeline |
| A-ADMIN | Update metadata/no-stock, soft delete vs checkout | Giữ Food lock trước field reads; run both orders | Snapshot coherent; inactive Food không reserve sau lock; update no-stock giữ stock đã đọc đúng | Trộn snapshot/stock lost update fail |
| A-NW | Cart/Food/Order từng loại row | Theo NO_WAIT runbook, holder chưa release khi contender xong | Typed exception + mapping409/no-store | Holder release trước contender làm proof vô hiệu |

## Existing regression source cần giữ

`OrderIntegrationTest.cartClearFailureRollsBackHeaderItemsStockAndCart`, `unavailableOrMissingFoodRollsBackEarlierReservations`, `employeeCancellationKeepsConfirmationAndRollsBackIfSavingFails`, `cancellationRestoresStockOfFoodThatStoppedSelling`, `cartWriteAndCheckoutRollBackTogether` đã có trên main. `OrderServiceTest.checkoutUsesServerPricesInCartOrderAndClearsCartLast`, `everyStatusTransitionMatchesServingTypeAndConfirmationMetadata` và `FoodServiceTest.releaseStockRestoresEvenForInactiveFood` cũng có. Việc test tồn tại không chứng minh pass tại snapshot này.

## Evidence và acceptance

Mỗi round ghi run/round/case IDs, source/harness SHA, actor role/ID không token, ready/start/finish/lock events, HTTP status/code, stock/cart/order/items trước-sau, committed quantities, invariant result và exception classification. ≥45 rounds G5 là gate riêng; deterministic integration tests ít rounds không tự thay 45-round requirement. Không dùng Thread.sleep làm synchronization chính. Missing overlap/evidence → INCONCLUSIVE, invariant fail → FAIL, không discard round xấu.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — harness khả thi và không ép RED

### Hai profile instrumentation, cùng invariant

**A-01 compile trên API hiện hữu** (`OrderService.create`, admin `FoodService.updateFood`, cancel/status); không tham chiếu method PLANNED chưa có làm compile RED. Lưu baseline expected result theo invariant, không ép race phải xuất hiện. A-NW repository-specific proof hoàn tất tại A-03 sau khi method được tạo; ở A-01 có holder/contender scaffolding và failing fail-fast behavior qua existing mutation path, không falsely mark G4-A-03 pass.

Ưu tiên test-only `@TestConfiguration` + scoped BeanPostProcessor/ProxyFactory MethodInterceptor quanh **repository bean gốc**, `invocation.proceed()` đúng một lần. Spring AOP đã có trong resolved test/runtime classpath; không thêm dependency hay production hook. Chỉ instrument whitelisted method/case + worker ThreadLocal ID của dedicated test context. Giữ underlying Spring repository proxy/transaction/exception translation; không unwrap repository target để bypass interceptors. Existing `@MockitoSpyBean`/AopTestUtils trong OrderIntegrationTest chứng minh hạ tầng spy có sẵn, nhưng chỉ spy trước `reserveStock` không chứng minh pause sau read.

- **BASELINE_READ_SCHEDULE:** intercept sau `FoodRepository.findById` trả về nhưng trước caller mutate. Hai actors cùng có entity stock10 trong independent transactions; coordinator xác nhận cả hai `after_read` rồi cho actor thắng commit trước khi actor stale tiếp tục. Với C1, pause actor2 sau read; actor1 chỉ tiếp tục khi actor2 đã read, commit xong mới release actor2. Cách này tránh vô tình ép hai FK S-lock cùng tồn tại rồi chỉ quan sát deadlock thay vì stale-write race. C4: checkout stale-read10 bị pause; admin set20 commit; release checkout, kiểm final7 nếu cả hai success. C2: instrument **sau `CartService.getItemsForCheckout` trả Map đã materialize items**, trước `OrderService.create` tiếp tục; không pause ngay sau CartRepository header lookup khi lazy items còn chưa đọc. Cả hai actors có snapshot rồi cho winner commit trước khi stale actor tiếp tục. Target profile chuyển sang `findByUserIdForUpdate` holder-ready sau lock. Ghi cả response và final DB; baseline có thể trả typed conflict nên không ép500.
- **TARGET_LOCK_CONTENTION:** sau A-02…06 instrumentation chuyển sang locking lookup/batch method đã tồn tại, holder-ready **sau** acquire; contender chạy khi holder chưa commit. Không đợi cả hai cùng acquire exclusive lock; loser có thể fail trước `after_lock`. Test assert expected lock exception và winner final state, không reuse two-read barrier của baseline trên exclusive lock.
- Hooks phải ghi profile, matched method, actual transaction active, connection IDs, before/after read/lock, commit/rollback completion. Assert expected hook count; không event thì HARNESS_FAILURE hoặc INCONCLUSIVE, không PASS. Nếu scoped interceptor không hoạt động và cần sửa production hook/architecture, dừng A-01, ghi blocker và xin owner/reviewer quyết định; không tự thêm hook.

### Protocol chung cho mọi A-* case

Mỗi test có fixture commit bằng TransactionTemplate riêng; workers dùng Spring proxied entry point, mỗi worker transaction/connection khác nhau; test method không @Transactional bao cả workers. Executor2 threads, barrier await≤5s, worker Future≤15s và cleanup termination≤5s là **harness protection proposals**, không acceptance elapsed budget. Reviewer chỉnh protection deadlines theo hạ tầng trước run, không dùng để hợp thức hóa no-wait chậm. Không sleep làm synchronization chính.

`finally`: signal tất cả release latches→cancel outstanding Futures→shutdown executor→await bounded termination→rollback/close held connections. Nếu worker/connection chưa quiescent thì không xóa fixture khi transaction vẫn chạy; quarantine disposable Testcontainers DB/container và mark harness failure, giữ evidence. Cleanup theo fixture IDs đúng namespace, FK child→parent, không seed shared DB; Testcontainers lifecycle chỉ resources của test, không docker volume rm/prune.

Fresh final-state transaction bắt đầu **sau** worker completion, clear test persistence context nếu đã dùng trước đó; read DB qua connection mới. Không dùng entity cached của workers. Record initial fixture và expected side effects đầy đủ; rollback cases assert no new Order/header/items, stocks/cart unchanged, successful independent transaction không bị loser rollback phá.

### Case contract bổ sung

| Test ID | Task / requirement | Level / exception / negative assertions | Timeout/cleanup/evidence/result |
|---|---|---|---|
|A-C1 |A-01/04/05/06/08,G5-03 / QAS-A1 |MySQL+HTTP; lock loser typed pessimistic exception hoặc business insufficient sau serialized read; no oversell/lost update/targeted5xx; sum committed≤10 |Common protocol; per-round events+HTTP+DB; missing overlap INCONCLUSIVE; actual violation FAIL |
|A-C2 |A-01/04/06/08 / QAS-A3 |MySQL+HTTP; contested409 CONCURRENT_UPDATE, sequential empty400;≤1 order/consumption; no loser-clear winner loss |Common protocol; include extra post-commit call; any5xx FAIL |
|A-C4 |A-01/05/06/08 / QAS-A2 |MySQL+HTTP; both success only17/20; one conflict expected state theo committed actor; wrong business code/no-store fail |Common protocol; ledger actor success/commit to enumerate serial outcomes |
|A-RB1 + A-VALIDATE |A-01/05/08 / ADR001 all-before-mutate |Unit managed entities + MySQL; existing FOOD_NOT_FOUND/FOOD_UNAVAILABLE/INSUFFICIENT_STOCK; no earlier object mutation/new rows/cart clear |Unit observable object snapshots AND DB rollback; report both, một proof không thay proof kia |
|A-RB2 |A-01/06/08 / atomic rollback |MySQL+HTTP fault injection; synthetic generic failure theo existing contract; no partial commit |Injected500 ghi riêng, không đưa vào contention server-error denominator |
|A-ORDER |A-06/08 / transition guard |MySQL+HTTP; typed conflict or INVALID_ORDER_TRANSITION sau commit; no double release, timestamps/owner preserved |PENDING actual state fixtures; test cả confirm/cancel/status paths |
|A-ASC |A-02/05/08 / lock graph |Repository SQL+MySQL; distinct/sorted query; no reversed acquisition application path; not assume universal no-deadlock |SQL/plan + reversed carts; lock typed409 acceptable, partial data/deadline failure not acceptable |
|A-ADMIN |A-05/06/08 / QAS-A2+snapshot |MySQL; metadata-only/no-stock, soft delete/reserve; coherent price/name/status/stock |Both serial directions; inactive release regression preserved |
|A-NW + A-TX |A-03/08 / hint0+REQUIRED |MySQL+web; full JDBC→Hibernate→Spring cause chain; active transaction, held lock, marker rollback; no Retry-After/retry |Approved elapsed threshold NEEDS_APPROVAL; future timeout is NO proof; app evidence PENDING |

Expected RED = compiled valid test violates approved invariant under proven schedule. Unexpected baseline PASS = preserve result, inspect schedule and hypothesis, never change assertion/fixture to manufacture RED. Infrastructure failure = Docker/JDK/image issue; harness failure = bad hooks/latches/fixture visibility; missing overlap = INCONCLUSIVE. A-01 technical gate needs test suite/evidence satisfying approved skeleton acceptance and reviewer recognition; downstream does not open merely because test file exists.

### Denominator 45 rounds (G5-03)

Predeclare round IDs and protocol. Eligible round requires fixture valid, actors/transactions independent, actual transaction intervals overlap with required schedule, responses+final DB recorded. **Genuine violations remain eligible failures**, never relabel invalid to exclude. Setup/timeouts/missing events are separate invalid/inconclusive attempts with reason; retain all attempts, add new IDs until≥45 eligible overlapping rounds, report attempted/eligible/invalid/inconclusive/violations/5xx counts. PASS criterion requires eligible≥45 AND violations0 AND targeted5xx0; missing data cannot reduce denominator silently. Official3×15 C2/C4 and performance remain G6 gates, local45 does not replace them.

</details>
