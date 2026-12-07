> **Actual G5 execution 2026-12-06T08:29:30.110918+00:00 — current record:** [Run g5-20261206T082051Z-6df3d9](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md) on clean integrated `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`: G5-01 **275/275 PASS**, G5-03 **45/45 eligible C1 PASS** plus C2/C4/rollback/NOWAIT PASS; G5-06 **NO_FIX_NEEDED for tested scope**. All three **REVIEW_READY / HUY_REVIEW_PENDING**. Preflight **GO** using task-local JDK21 and authorized Docker access. This actual record supersedes earlier NOT_RUN/NO_GO statements below for these three tasks only. No source/test fix, official acceptance, tracker DONE, freeze or benchmark. Huy's independent G5-02/04/05 remain pending. [Raw evidence and checksums](../Evidence/g5-20261206T082051Z-6df3d9/SHA256SUMS), [RTM26](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json).

# G5-03 — integrated concurrency invariant verification

06/12/2026 · Hoàng owner / Huy reviewer · **NOT_RUN**. [Approved G4-A plan](../../phase2/implementation/G4-A_CONCURRENCY.md), [detailed A cases](../G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md), [master remote authority](00_MASTER_EXECUTION_PLAN.md), [RTM](06_TEST_INVENTORY_AND_TRACEABILITY.md). Local official docs are older; verify approved fixture/semantics against pinned remote authority before execution.

## Actual implementation and mandatory contracts

CartRepository.findByUserIdForUpdate / FoodRepository.findAllByIdForUpdate / OrderRepository.findByIdForUpdate use PESSIMISTIC_WRITE and `jakarta.persistence.lock.timeout=0`. Checkout CartService.getItemsForCheckoutLocked → FoodService.reserveStocks → order/header/items → clearCart stays in outer OrderService.create transaction. Admin update/delete lock Food; cancellation locks Order then distinct ascending Food IDs, aggregates quantities, releases once. Food validates all rows/overflow before mutation. No production hook, retry, global isolation change or mock replaces real locking.

| Case | Committed fixture and requests | Required business and database assertions |
|---|---|---|
| C1 | Active food1 stock10; independent customers4/5, two carts each food1 quantity7; real overlapping checkout POST /api/orders | Exactly one201, one expected409; final stock3; one new order with quantity7 and correct item/name/price snapshots; winner cart empty, loser still7; no negative stock, oversell, lost update, orphan/partial order or 5xx. Stock =10−sum(committed new order quantities) |
| C2 | food1 stock10; customer4 single cart quantity2; two requests use same cart identity while holder owns Cart lock | Exactly one201; overlap loser409 CONCURRENT_UPDATE/no-store; one order/consumption2, final stock8, cart empty once; post-commit checkout400 EMPTY_CART; no duplicate/double deduction or loser partial effects |
| C4 | food1 stock10; admin absolute assignment20; customer4 checkout quantity3; both transactions coordinated at Food | Both succeed only serial final17 (admin then checkout) or20 (checkout then admin), one order quantity3/cart empty. Admin200 + checkout409 → stock20/order0/cart3. Admin409 + checkout201 → stock7/order1/cart0. Both fail or any other state is failure for this fixture. Expected lock conflicts409 CONCURRENT_UPDATE/no-store; no lost update/5xx |

Approved C1 permits a serialized insufficient-stock loser409 INSUFFICIENT_STOCK when lock becomes available before reservation; deterministic TARGET_LOCK_CONTENTION holds the row until contender rollback and should produce409 CONCURRENT_UPDATE. Record any other C1 business conflict and inspect timeline; do not silently claim it proves the intended NOWAIT schedule. EMPTY_CART400 is valid only for the sequential C2 follow-up, not the scheduled overlapping loser. C4 is absolute assignment: never apply C1's conservation equation across the admin write. Pair HTTP outcomes with fresh DB state and transaction completion, not status alone.

## Existing harness: use without redesign

`src/test/java/org/example/OrderConcurrencyIntegrationTest.java` already contains `@RepeatedTest(45) preIntegrationC1CampaignHasEligibleTransactionOverlap`, calling the C1 case. The method name is historical, and fresh execution on verified integrated source may supply G5 proof. It does not make historical runs official.

- @BeforeEach asserts no ambient transaction, resets only its disposable MySQL container tables, commits seed in TransactionTemplate, resets food1/2 stock10/active, and creates each cart before worker calls. Fixture identity includes seed/schema hashes and before-state rows.
- Two executor workers call production MockMvc routes with real token/security/service/transaction/ORM/MySQL paths. CyclicBarrier awaits5s; holder-ready and completion latches bound10s; futures bound15s; termination bound5s. These are harness safeguards, not NOWAIT acceptance budgets.
- Test-only Observer inserts advice at index0 on existing Spring proxies and calls original chain once. Transaction-bound JDBC and Hibernate `CONNECTION_ID()` must match per actor and differ between actors. TransactionSynchronization records COMMIT/ROLLBACK; StatementInspector records actual generated SQL. Transaction IDs are not collected: NOT_AVAILABLE, connection IDs plus transaction events provide independent-transaction proof.
- TARGET_LOCK_CONTENTION: winner pauses after successful Food locking query (Cart for C2, Order for cancellation). It records TARGET_LOCK_HELD, opens holderReady; stale actor enters production request, performs contested SQL and completes rollback before winner proceeds to commit. Latch handoff proves held-lock overlap; HTTP barrier alone does not.
- Events contain monotonic `elapsed_ns` relative to scenario origin, actor, connection_id and transaction_active. Do not compare nanoTime across JVMs or invent UTC per-event timestamps. Case UTC is execution envelope; exact SQL-start/response-completion values unavailable from events must be marked NOT_AVAILABLE with proxy event boundary specified.
- `freshState()` opens a new connection after worker completion and reads foods/cart_items/carts/orders/order_items. Cleanup shuts down workers before another round reset. If workers do not quiesce, quarantine the disposable container; do not erase fixtures while workers are active.

Mandatory audit for each counted C1: correct committed fixture; two distinct nonzero connection IDs; winner TARGET_LOCK_HELD; stale transaction active and contested `FOR UPDATE NOWAIT` SQL while holder owns row; stale ROLLBACK before winner COMMIT; responses and final rows; no harness failure. Check actual ordering with `elapsed_ns` and latch semantics. Raw assertSchedule only checks part of this evidence, so independently audit full timeline. The holder-release timestamp is not directly emitted: use winner completion as a documented upper bound plus latch ordering, mark exact release NOT_AVAILABLE; never fabricate a physical DB-release timestamp. Missing essential overlap proof → INCONCLUSIVE even if JUnit is green.

## Mandatory related scenarios versus supplementary work

All existing required A regression methods run in G5-01 and are audited here: reversedMultiFoodCartsHaveConsistentStockAndNoDeadlock (Food1/2 reversed cart insertion; final3/7, one order); concurrentCancellationReleasesStockAtMostOnce (one release, valid state); realMutationRoutesMapHeldLocksTo409AndRollback (CART, FOOD, FOOD_ADMIN_UPDATE, FOOD_ADMIN_DELETE, ORDER_CANCEL, ORDER_CONFIRM); laterFoodRejectionRollsBackEarlierReservation (inactive/insufficient later row); clearFailureAfterOrderSaveRollsBackAllDatabaseEffects (intentional500, full rollback); FoodBatchStockTest validate-all-before-mutate/overflow/sorted locking; OrderMutationBatchTest aggregation/status rollback; OrderServiceTest transition matrix/ownership; OrderIntegrationTest database atomicity and state/timestamps.

Synthetic fault500 is expected only in its named fault-injection scenario, excluded from C1/C2/C4 denominator with explicit reason. Any unexpected5xx in concurrency scenarios fails. Extra scheduling directions, longer campaigns, deadlock stress and G6 comparisons are supplementary; do not weaken mandatory tests or claim45 rounds prove all interleavings. Approved G6 C2/C4 3×15 and latency thresholds remain separate gates, not newly imposed G5 minimums.

## Campaign protocol and failure policy

Before execution register campaign ID/source/test tree/protocol SHA, C1-001…C1-045 and attempt mapping; default single @RepeatedTest45 series from full verify. Single C1 test and reversed-food case are audited separately, not silently counted as extra repeated campaign rounds. Keep all generated case JSON files and XML repetition IDs; mapping must be one-to-one even though JSON UUID/display names differ from JUnit testcase names.

Use fresh full-run raw records when complete. Only if a documented source/harness change or evidence gap requires it, execute a new focused attempt in a new evidence directory:

```bash
./mvnw --batch-mode --no-transfer-progress -Dstyle.color=never   "-Dbyteme.evidence.dir=$TASK_RUN/raw"   "-Dbyteme.source.sha=$TASK_SOURCE_SHA"   "-Dbyteme.patch.sha256=$TASK_PATCH_SHA"   -Dbyteme.concurrency.profile=TARGET_LOCK_CONTENTION   '-Dtest=OrderConcurrencyIntegrationTest#preIntegrationC1CampaignHasEligibleTransactionOverlap' test   > "$TASK_RUN/reports/maven-console.log" 2>&1
TASK_MAVEN_EXIT=$?
```

Apply G5-01 preflight/source/exit/report collection protocol to every focused command; never overwrite the previous `$TASK_RUN`. If C2/C4 evidence is missing or affected, select the entire OrderConcurrencyIntegrationTest and RepositoryNowaitIntegrationTest, retain exact selector and reason, and reconcile its full inventory. No new production hook is allowed; harness changes require a scoped later implementation/fix and reviewer review.

| Classification | Count / action |
|---|---|
| Eligible PASS | Genuine overlapping C1 with complete premise/evidence and all assertions correct |
| Eligible FAIL | Genuine overlap but business/HTTP/rollback/invariant failure; stays in eligible denominator and fails campaign |
| Ineligible | Proven setup/protocol/fixture error prevents required schedule; retain exact reason, never reclassify business failure |
| Infrastructure failure | Docker/image/DB/host prevents valid round; retain diagnostics, stop and repair environment |
| Harness failure | Hooks/latches/worker cleanup invalid; retain and diagnose, stop campaign pending scoped repair |
| Inconclusive | Missing source/timeline/DB/case mapping prevents conclusion; retain missing fields and evidence |

Ledger must satisfy total attempts = eligible passed + eligible failed + ineligible + infrastructure + harness + inconclusive (mutually exclusive primary classes). Secondary counts include unexpected5xx, oversell/lost-update violations, rollback failures. Report all attempts and eligible total; minimum **45 eligible overlapping C1** and **zero eligible failures**. Preserve business failures even if a later fixed-source campaign passes. A changed-source campaign is a separate cohort; never pool sources to reach45. Additional attempts for proven ineligibility have new attempt IDs and predeclared reason; no rerun-until-green. A business violation immediately fails this campaign and opens G5-06, not a replacement round.

## NOWAIT acceptance and proof scope

Latest remote decision register records **Huy-approved contender <1000ms, holder >3000ms**, warm connection, timer immediately before repository lock call; technical threshold, not API latency SLO. OD02 accepts staged real ORM/repository/test-adapter proof plus mandatory production mutation routes. Root personal register still has stale pending text; use [remote decision basis](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/huyhoang/06_OPEN_DECISION_REGISTER.md).

RepositoryNowaitIntegrationTest.actualRepositoriesFailFastRollbackAndMapTo409 covers Cart/Food/Order: independent connections, actual FOR UPDATE NOWAIT, MySQL3572/cause chain, Spring CannotAcquireLock/PessimisticLock translation,409 CONCURRENT_UPDATE/no-store, no Retry-After/vendor leakage, marker rollback, lock reusable afterwards, elapsed and held duration. lockingQueriesReturnAscendingDistinctFoodsAndMissingOptionals captures EXPLAIN primary traversal/no filesort. Production route parameterized proof complements the test-only /repository-probe adapter. Verify no unexpected retry from source and actual SQL/event attempts, not just an absent response header. Do not infer API latency from repository timer.

Raw JSON/assertion wording still says PROVISIONAL/HUMAN_APPROVAL_PENDING and `task_id=G4-A-01`, `application_nowait_acceptance=false`; preserve raw records. Sidecar interpretation must link actual current decision basis, scope, integrated identity and assertions without changing raw values or treating false as true. A current success cannot be obtained by editing labels, disabling tests or altering isolation/native SQL/retry behavior.

## Acceptance recommendation

G5-03 PASS recommendation requires verified integrated source, ≥45 eligible overlapping C1, required C1/C2/C4/state/multi-lock/cancel/rollback and NOWAIT contracts met,0 oversell,0 lost update,0 unexpected targeted5xx,0 duplicate orders/double mutations, complete raw evidence/mapping/manifests and reviewer assessment. FAILED for genuine violation; BLOCKED for missing prerequisites/environment; INCONCLUSIVE for missing essential proof. [Per-round schema and database reads](05_EVIDENCE_COLLECTION_SPECIFICATION.md) specify recorded fields. No actual result is supplied in this documentation phase.


<details>
<summary>Historical documentation before 06/12/2026 — superseded current-state claims</summary>

# Official concurrency campaign contract

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Định nghĩa eligible attempts, full invariants và reproducible evidence

**Phạm vi / Task IDs:** Actual integrated source; no new campaign run here · G5-03; A08; G6-12.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Local record và official entry

Archived `Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json` ghi 45 attempts/45 eligible/45 PASS, all 45 hashes match,0oversell/lost update/targeted5xx trên A patch f4385276 …base b10fbe6. Nó không official G5 vì chưa A+B+C+D. Integratedcampaign cần fourmerges/required review và exact source/raw case collection.

## Fixture và execution

Existing `OrderConcurrencyIntegrationTest` uses committed fixtures, independent workers/proxiedtransactions, transactionboundconnectionIDs, latches/observer andcompletionevents. C1 stock 10/twocartsq7, C2samecartq2, C4 initial 10/admin absolute 20/checkout 3; final state đọc fresh transaction sau workers quiescent. Repeated method `preIntegrationC1CampaignHasEligibleTransactionOverlap` @RepeatedTest (45) có trong full verify; reuse actual eligible cases nếu đầy đủ. Tên method không tự quyết định official scope; entry/source/run manifest quyết định.

```bash
# Future focused campaign only when full integrated run did not already provide complete proof,
# or a documented source/harness change requires retest:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=OrderConcurrencyIntegrationTest#preIntegrationC1CampaignHasEligibleTransactionOverlap' test
```

All attempts giữ uniqueIDs/source+patch/JVM/protocol hash/UTC. Không dùng workload reset trên user DB; Testcontainers dedicated DB hoặc authorized disposable namespace. HTTPbarrier alone không chứng minh transaction overlap: cần actortransactionstart/completion intervals intersect, distinct actualconnections, contender NOWAIT SQL while holder vẫn giữ row, observed typed failure/commit/rollback time line.

## Eligibility và classification

| Label | Definition | Denominator / next action |
|---|---|---|
| Eligible PASS | Fixture committed, distincttx/connections, actualoverlap, outcomes/fresh DB/invariants complete và đúng | Count trong≥45 eligible |
| Eligible FAIL | Premise đủ nhưng invariant/targeted unexpected5xx/security/businesscontract vi phạm | Count eligible failure, giữ nguyên; không chuyểnINVALID để đẹp rate |
| INVALID | Setup/namespace/source/worker harness premise sai đã được chứng minh | Giữ attempt/raw reason, không dùng như proof; bổsung uniqueattempts sau scopedfix |
| INCONCLUSIVE | Thiếu overlap/connection/time line/final DB/provenance nên chưa kết luận | Giữ missing proof rõ ràng; collect valid attempts, không PASS |
| Infrastructure blocked | Docker/network/image/worker không hoàn tất | Preserve/diagnose; stop cleanup khi worker chưa quiescent |

## Required assertions

C1: stock final=initial−sum(committedneworderqty), sum≤initial, nooversell/lost update, failed cart retained, order header/items đúng, stock≥0. C2:≤1 new order/stock consumption, cart clear once; actualoverlaploser409 CONCURRENT_UPDATE, request sau commit EMPTY_CART 400 hợp lệ. C4: both success final 17/20; nếu conflict, expected state dựa committed actors; không ápC1conservation với admin absolute assignment.

C2/C4/rollback/reversedcarts/concurrent cancellation phải chạy existing methods trong suite; cancellation release once/group quantities/overflow/status rollback; later Food rejection/clear failure restoreallDBeffects. A03 NOWAIT actualrepo/hint/current read/typed 409/no-store và marker rollback không bị thay bằng JDBCcapability. Expected injectedfault500 tách khỏi unexpectedtargetedconcurrency5xx.

Fresh DB checks scoped fixture: foodsstock/status, orders header/user/state/timestamps, order_items qty/prices/names/orphans, carts/itemswinnerloser; all after workers completed. Giữ query SQL/params dạng sanitized IDs, không fullcredential. Cleanup chỉ fixtures/owned namespace; never reset official evidence DB.

## Acceptance / remaining

≥45 eligible C1,0invariantviolation/targeted5xx; otherrequiredcases/final DB correct và raw proof/source identity/reviewer. Counts attempted/eligible/pass/fail/invalid/inconclusive phải reconcile; không discardfailure. Protocol G2.3C1 6/15 và IntelBEFORE0/45 khác nhau, không tính100%improvement. Finite 45 rounds không chứng minh mọi interleaving/no-deadlock. G6 official 3×15C2/C4 comparison vẫn cần separate comparableInteldata.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Concurrency verification tích hợp

> **PRE-INTEGRATION VERIFICATION performed:** [A full](../Evidence/deferred-20261201T103453Z/A08-full-regression.json)164PASS; [campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json)45attempts/45eligible/45PASS,0invalid/inconclusive/oversell/lostupdate/targeted5xx; all attempts retained. C2/C4,rollback and finalDB checks pass separately,not claimed as45official rounds. CD compatibility187PASS; D standalone sharedfixture gap preserved. RCA: test-proxy field measurements fixed via getters; stale per-food release unit assertion replaced by exactbatch; no test skipped or rules disabled. Mandatory official G5 rerun on merged A+B+C+D remains; no freeze/JARchecksum approval yet.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G5-03; G4-A-08; G6-12. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Mục tiêu và chuẩn

Trên integrated A+B+C+D SHA, C1 tối thiểu45 overlapping rounds,0 oversell/lost update và0 targeted5xx; C2/C4/order transitions/rollback/final DB integrity đúng. [A case specification](../G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md) định nghĩa fixtures/assertions, không đổi protocol để làm xanh. Official C2/C43×15 rounds G6 là evidence thêm, không bị G5 thay thế.

## Thực thi

- Dùng dedicated test DB/namespace, commit fixture trước workers. Cho C1 stock10 hai cartq7; reset độc lập mỗi round, lưu checksum/counts trước-sau. Tối thiểu45 round hợp lệ có timeline overlap; không thay round fail bằng round mới rồi bỏ fail cũ.
- Barrier HTTP chỉ near-simultaneous request; cần lock/transaction timeline từ deterministic integration instrumentation để chứng minh transaction overlap. Chọn protocol tương đương hoặc tái hiện BEFORE nếu muốn claim cải thiện C1 định lượng. Nếu không có bằng chứng overlap, INCONCLUSIVE dù0 violation.
- Reuse semantics từ [W3](../../../benchmarks/phase2/workloads/w3_contention.py) `run_c1`, `run_c2`, `run_c4` và historical harness `c1_round/c2_round/c4_round`; inspect transport/reset trước dùng. Harness có destructive cleanup/reset, chỉ dùng DB test biệt lập trong phiên được phép sau này. Đợt docs không chạy harness/benchmark hoặc sửa nó.
- C2 same cartq2 stock10:≤1 order/consumption; winner cart clear; loser409 khi thực sự giữ Cart lock; sequential EMPTY_CART400 hợp lệ. C4 initial10/admin20/q3: khi both success final17/20; khi conflict chỉ tính committed transaction. Concurrent cancel/status kiểm release once, valid state/timestamps.
- Chạy rollback injection stock/header/items/cart bằng existing tests và batch validation tests; unexpected contention500 fail. Expected injected500 trong fault test phải phân loại riêng, không giả zero tất cả500 trong negative tests.

## Final database checks

Sau workers kết thúc, đọc từ transaction/connection mới; scope từng round/fixture để không trộn seed/historical orders. SQL mẫu read-only, thay IDs bằng bound parameters của fixture:

```sql
SELECT id, stock_quantity, status FROM foods WHERE id = ?;
SELECT id, user_id, status FROM orders WHERE user_id IN (?, ?);
SELECT oi.order_id, oi.food_id, oi.quantity, oi.food_name, oi.unit_price
FROM order_items oi JOIN orders o ON o.id = oi.order_id
WHERE o.user_id IN (?, ?);
SELECT c.user_id, ci.food_id, ci.quantity
FROM carts c LEFT JOIN cart_items ci ON ci.cart_id = c.id
WHERE c.user_id IN (?, ?);
SELECT oi.id FROM order_items oi
LEFT JOIN orders o ON o.id = oi.order_id WHERE o.id IS NULL;
```

Check Food stock≥0, item/cart quantities>0, header-item counts theo checkout fixture, no orphan, price/name snapshots, ownership, cart winner/loser, exact stock conservation C1/C2. Không áp conservation formula C1 qua admin absolute assignment; dùng serial outcome set C4. Cancellation đưa returned quantities vào conservation và release đúng một lần.

## Evidence/acceptance

Raw per-round requests/status/code/timestamps/lock events/final DB/invariants; summary total attempts, eligible overlapping rounds, violations và server-error rounds. Minimum45 là denominator đủ điều kiện, failures vẫn giữ trong report. Đủ45 và0 violation/targeted5xx mới đạt technical criterion, nhưng vẫn không nói proof cho mọi interleaving/distributed deployment. Cleanup có before/after namespace count, không xóa DB ngoài scope.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — eligibility, failure ledger và harness gate

Áp dụng commonprotocol/9 casecontracts/BASELINE_READ_SCHEDULE vsTARGET_LOCK_CONTENTION trong A test spec.45C1 eligible rounds phải có committedfixture,independenttx/connections,actualoverlap,timeline,HTTP outcomes vàfreshfinalDB. Genuineviolation vẫn là eligiblefailure;không phân loại invalid để loại khỏi denominator. Invalidsetup/timeouts/missingoverlap lưu riêng,giữall attempts và bổ sungnewroundIDs tới≥45 eligible.

Report attempted/eligible/invalid/inconclusive/violations/targeted5xx và source/protocol/evidencehash. Zero violations chỉ meaningful khi đủeligible và source/protocol đúng;không soG2.3 6/15→official0/45 thành100%improvement vì khácprotocol. PF20 independentJDBCcapability chỉ chứng minh primitives,không làm45 round application evidence hoặc A-01 hookPASS. Stop/quarantine disposableDB nếu worker chưaquiescent;không cleanupfixture khi worker còn chạy.

</details>

</details>
