# Bốn ADR — acceptance ledger

## Provisional evaluation from actual local implementation

|Criterion|Local evidence|Official result / limitation|
|---|---|---|
|ADR001 locks/NOWAIT/rollback/API|[A164PASS](../Evidence/deferred-20261201T103453Z/A08-full-regression.json),SQL/EXPLAIN/typed3572 causes,production409cases|LOCAL_VERIFIED;OD01/proofscope humanacceptance pending; no benchmark latency acceptance|
|ADR001 C1/C2/C4|[45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),C2/C4 and cancellation/rollback cases|PRE-INTEGRATION VERIFIED,official integrated/campaign/Intel comparison pending|
|ADR002 query/page|CachedB raw query tests previously verified; B-R01 still architectureFAIL|PENDING ownerfix+integrated source; no takeover|
|ADR003 boundary/Auth|[DetachedCD187PASS](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json),7ArchUnit rules|SelectedC+D localverification; A+B+C+D integration pending|
|ADR004 failclosed|79role/boundarycasesPASS andCD Authregression|LOCAL_VERIFIED; Dsharedpatch/integration/Huy review pending|
|Performance/BEFORE-AFTER|No official frozenAFTER or minimum gate|PENDING/INCONCLUSIVE,not PASS; no metrics fabricated|

G6-08 support readiness: identify applicationSHA+workingtreepatch fromrunJSON; freeze owner must provide reviewed JARchecksum before any official attempt. Diagnose lockerrors via typedcause chain and actual SQL; retain allattempts and classify infrastructure vs correctness vs protocol mismatch. Read-only commands: `git rev-parse HEAD`, `git status --short`, `sha256sum <approved-jar>` (placeholder,not executed freeze proof), SQL/digest/log inspection on authorized isolated run. No actual benchmarkincident/no-incident closure exists; do not invent one or modify frozenapplication without incident approval/refreeze. Huy still owns officialrun. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md).


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G6-12; G7-03/G7-05. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Ledger theo từng criterion

| ADR / requirement | Task primary/review | Acceptance bắt buộc | Evidence cần có | Snapshot result |
|---|---|---|---|---|
|001 QAS-A1 |A-01/04/05/06/08; G5-03 |C1≥45 overlapping rounds,0 oversell/lost update,0 targeted5xx |Raw timeline/DB/rounds, protocol equivalence; unit/MySQL reports |PENDING |
|001 QAS-A2 |A-05/06/08 |C4 official3×15=0/45 violations,0 server-error rounds |Valid comparable Intel W3 raw + per-run summary |PENDING |
|001 QAS-A3 |A-04/06/08 |C2≤1 order/consumption,0/45 data/server-error rounds |Cart/order/stock raw, rollback and409/EMPTY_CART assertions |PENDING |
|001 implementation |A-02/03/06/07 |PESSIMISTIC_WRITE/no-wait0 real; Cart/Order→FoodASC; required rollback/no retry/no-store |Generated SQL, held-lock timeline, typed409, diff and full tests |PENDING |
|001 QAS-A4 |G6-12 review G6-11 |W2 median p95≤52.591 ms/p99≤76.844 ms,server errors0 |≥3 valid same-treatment Intel AFTER + locked BEFORE |INCONCLUSIVE |
|002 QAS-B1 |review B-01…06/G5-04 |3 app SELECT nonempty, captured≤4 for1/5/20/50; no per-order item query |SQL/statistics/raw count with nonempty item fixtures |PENDING integrated |
|002 QAS-B3 |review B-05/08/09 |Correct scope/filter/sort/ties/items/total/zero-item/empty page, DTO unchanged |Unit + real MySQL page/contract tests after A rebase |PENDING integrated |
|002 QAS-B2 |review G6-11 |W1 5RPS/error0/business rejection0/server error0;p95≤28.384 ms,p99≤35.670 ms |≥3 comparable runs; DB digest/time/rows/resources |INCONCLUSIVE |
|002 improvement claim |G7-05 |W1 p95≤24.329 ms OR p99≤30.574 ms for response-time improvement |Median-of-runs, no sample pooling |INCONCLUSIVE |
|003 QAS-C1/C2 |review C-01…07 |0 repository→service dependency,0 top-level cycles; default suite gates |ArchUnit BEFORE failure/AFTER pass, source/import graph |PENDING integrated |
|003 QAS-C3 |review C-05/06 |Duplicate409 ACCOUNT_CONFLICT;general failure generic;cause/no-store preserved |Unit/web/MySQL/raw errors after rebase |PENDING integrated |
|004 QAS-D1 |D-01/02/04 |Unlisted registered route3 roles 403/anonymous 401;invocation0 |Production-chain test context, counter/handler mapping assertion |PENDING |
|004 QAS-D2/D3 |D-03/05/06/07 |18/18 current policy;JSON401/403/no-store/WWW-Authenticate;C/Auth regression |Matrix72 cases, security/Auth/ArchUnit reports same SHA |PENDING |
|Cross-cutting |G5-01/06/G5-07 reviewer |All gates/no P0/frozen SHA/JAR;no schema/protocol/API scope drift |Full reports, merged diff, freeze manifest/review |PENDING |

## Cách chốt

Không gom tất cả thành PASS từ một report. Source OBSERVED là chỉ số tồn tại code; runtime verified cần artifact tương ứng. Nếu guard fail, báo FAIL/trade-off và đưa ADR owner xem lại theo plan, không tự trả ADR sang trạng thái khác trong tài liệu chính thức. Nếu thiếu minimum AFTER gate, report vẫn hoàn thành có limitations nhưng performance acceptance chưa đạt.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — evidence layers và entry gate

[Preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) bổ sung currentmain90 pass,B snapshotArchfailure,C selected39 pass và JDBC NOWAITcapability. Không kết quả nào là officialAFTER/integratedG5 hoặc appG4-A-03 acceptance. Phiên preflight hostJava21.0.12.1 không exactbenchmarklock21.0.13;không compare latency preflight với IntelBEFORE.

G6-08 chờ HuyG6-03,diagnose incident/no-incident record với source/JAR/harness/lockidentity;proposedfix không tự runtimeconfigurationdrift. G6-12 chờ G6-10+G5-01/02,đánh từngcriterion pass/fail/inconclusive từactualrawdata,không thresholdrewrite. Approval/appintegration/runtime thiếu ghi [readiness](../05_IMPLEMENTATION_READINESS_GATE.md)/[decisionregister](../06_OPEN_DECISION_REGISTER.md). Testbaseline/component compatibility không thay MySQLapplication/concurrency/officialminimum≥3 evidence. Stop mismatchCPU/SHA/JAR/protocol,bảo toànfailedruns;NOT_MET vẫn báo limitation và hoàn thiệnG7.
