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
