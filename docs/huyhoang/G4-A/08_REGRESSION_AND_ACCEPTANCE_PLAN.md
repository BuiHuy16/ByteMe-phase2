# Local regression record và integrated acceptance plan

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Gắn164/45kết quả đúng source, chuẩn bị official verification

**Phạm vi / Task IDs:** Historical PASS not current integrated PASS · A08; G5-01/03; G6-12.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current implementation và evidence boundary

A đã vào main qua f81378c → c63ece3 trước B; branch tên chuẩn `feature/g4-a-pessimistic-locking` vẫn b10fbe6 không phải actual implementation head. [A08-full-regression.json](../Evidence/deferred-20261201T103453Z/A08-full-regression.json) ghi 164/164 PASS trên base b10fbe6 +patch SHA f4385276 …;13/13 archived source hashes khớp f81378c. Main hiện A+B khác3 shared files do B, nên old A PASS không là new integrated proof. A09 DONE theo canonical PR6one-time decisionbasis; A01 …08 TODO, OD01/ A03 scope chưa có disposition riêng rõ ràng. Không cần implement lại A; cần review/reconciliation/official integrated verification.

## Actual local results

[A08-full-regression.json](../Evidence/deferred-20261201T103453Z/A08-full-regression.json): full 164 tests,0fail/errors/skips; complete patch SHA `f4385276d280994deaea66985771495c31e6ce724eda4b1186faf0642b711ad6`. [G5-provisional-C1-campaign.json](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json):45 attempts/45 eligible/45 PASS,0 invalid/inconclusive/oversell/lost update/targeted5xx; all 45 artifact SHA256 checks pass in current reconciliation. C2/C4/reversed/rollback/cancel cases be long same A suite but not 45 official benchmark rounds.

Earlier A04 - A07 target 58/1 failure stale per food assertion and A05 - A07 focused 45 PASS retained; no source failure concealed or test skipped. A03 initial0nsmeasurement invalid retained/corrected. LaterB08narrative records A+B target 135/full 175 at ce68896; no independent new raw 175 found, do not substitute old A 164 XML.

## Official integrated verification procedure

Use CP6 /[G5fullrunbook](../G5/01_FULL_REGRESSION_PLAN.md) onlyafterfourG4merges/reviews. Capture full head/source/dirty patch, Java 21 process/tool versions/test inventory; run full verify once with case source properties. Verify required classes/methods from source, not fixed 164/175/187 totals. Reuse fullsuite 45 eligible evidence if complete; focused rerun only with reason. C1/C2/C4 fresh DB/overlap/rollback, B query/pagination, CArch/Auth, D matrix/probe/context, Huyblackbox/Docker/cleanup required. All failures/skips classified/preserved, noP0beforefreeze.

## Acceptance/remaining work

Local technical proof PASS; actual integrated A+B+C+D proof pending; HuyOD01/ A03 scope/owned review and canonical A01 …08reconciliationpending. No claim all interleavings/deadlockimpossibility/official performance. Huy freeze after G5 full set, Hoàng reviews; G6 performance independent.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Regression và acceptance A

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-08; G5-01/G5-03; G6-12. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Gates theo thứ tự

Các lệnh là hướng dẫn PLANNED, chưa chạy trong khảo sát30/11. Java 21/Docker daemon khả dụng và isolated test database trước run. Không gọi suite chưa được tạo là existing suite.

```bash
./mvnw test -Dtest=FoodServiceTest,OrderServiceTest,OrderWebTest
./mvnw test -Dtest=OrderIntegrationTest,OrderConcurrencyIntegrationTest
./mvnw test
```

Lệnh thứ hai chỉ sau khi PLANNED `OrderConcurrencyIntegrationTest` đã tồn tại. Full existing + new suite là gate trong plan A; full integrated G5 sau bốn merge vẫn phải chạy đúng SHA mới. Archive Surefire XML/text/log, command/exit, discovered counts và fail/error/skip; baseline 90 không phải expected count cố định sau thêm tests.

## Acceptance ledger

| Tiêu chí | Gate/evidence | Snapshot result |
|---|---|---|
| C1 zero oversell/lost update, zero targeted5xx | Deterministic MySQL + G5 ≥45 overlapping rounds; final DB conservation | PENDING |
| C2 at most one order/consumption, zero data/server-error rounds | Same-cart test; official3×15 rounds acceptance | PENDING |
| C4 serializable admin/checkout outcomes, zero server errors | Deterministic tests + official3×15 rounds =0/45 | PENDING |
| NO_WAIT hiệu lực | Holder/contender SQL/timeline/typed409 proof | PENDING |
| Sequential snapshot/owner/state/rollback | Existing unit/web/MySQL regressions + new cases | PENDING current run |
| W2 checkout median p95≤52.591 ms, p99≤76.844 ms, server errors0 | G6 ≥3 comparable Intel AFTER runs, same frozen application/JAR | PENDING, không đánh bằng integration duration |
| No drift schema/config/protocol/ownership | Diff review | PENDING implementation |

## Failure policy

Bất kỳ invariant violation hoặc expected-contention5xx là P0. Missing overlap/evidence là INCONCLUSIVE, không PASS. Docker unavailable là BLOCKED infrastructure, không SKIP rồi claim success. Giữ failed reports và reproducer; rerun khi có fix hoặc root cause/hạ tầng thay đổi được giải thích, không rerun-until-green. C4/C2 official requirements không bị thay bằng local G5 round count; performance chỉ G6 mới kết luận.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — readiness và evidence mới

Main source không đổi so với snapshot30/11; [preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) ghi baseline thực tế, không là AFTER acceptance. G4-A-01 có harness blueprint không production hook; classification Expected RED / Unexpected PASS / harness / infrastructure / missing overlap nằm trong [test spec](05_CONCURRENCY_TEST_SPECIFICATION.md). Không ép tests fail hoặc dùng compile failure làm race evidence.

GO/NO-GO theo [per-task gate](../05_IMPLEMENTATION_READINESS_GATE.md), approval pending ở [decision register](../06_OPEN_DECISION_REGISTER.md). Reviewer cần test-only isolation, exact transaction timeline, approved no-wait budget, actual outer rollback, source/Surefire provenance; không đồng nhất baseline90 pass với correctness sau implementation.

Các lệnh Maven ở phần lịch sử/spec giả định Java21. Hardening xác nhận host default17: khi thực thi phải dùng per-command `env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw ...` theo playbook; kiểm version ở một invocation không tự đổi JVM của invocation sau. Không thay global profile/config.

</details>
