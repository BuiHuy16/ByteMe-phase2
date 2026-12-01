# Benchmark incident support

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
> Task: G6-08; reviewer G6-01…07/G6-09/G6-10/G6-11/G6-13. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Ownership và hiện trạng

Huy sở hữu toàn bộ official AFTER preparation, smoke, runs, aggregation và quantitative comparison. Hoàng chỉ hỗ trợ incident và review, không tự vận hành benchmark chính thức. Current harness [KaggleSession.run_official](../../../benchmarks/phase2/kaggle/kaggle_runtime.py), [lock](../../../benchmarks/phase2/kaggle/configuration-lock.json), [comparator](../../../benchmarks/phase2/kaggle/compare_manifests.py), [aggregator](../../../benchmarks/phase2/tools/aggregate_runs.py) tồn tại. AFTER evidence chưa thấy trong tree; G6-08 chưa mở vì G6-03 chưa đủ.

## Triage và preservation

1. Huy gửi run ID, frozen application/JAR, actual manifest, phase failure và sanitized logs; Hoàng xác định application vs harness vs environment. Preserve raw ZIP/report/checksums, failed phase, timestamps và reset/cleanup evidence; không sửa archive cũ.
2. Application outcome (business rejection, contention409, performance regression, W3 violation/500) không tự làm harness invalid. Protocol thiếu phase/duration/raw/reset/telemetry/cleanup/integrity mới là invalid-run candidate. CPU mismatch là INCOMPATIBLE, không gọi app defect.
3. Đối chiếu actual manifest với locked Intel BEFORE và SHA/JAR treatment; không chỉnh quota/JVM/pool/DB isolation/dataset/workload/tool versions âm thầm. Root cause record có expected/actual, evidence, owner, patch proposal và effect on comparability.
4. Application fix cần đúng method owner + reviewer, regression/freeze SHA/JAR mới; toàn bộ comparable AFTER group cùng application version, rerun theo workflow. Harness/protocol change có thể làm lock khác: báo điều phối/ADR/protocol review, không tự normalize comparator cho pass.
5. Nếu chỉ infrastructure incident, Huy chạy fresh session/rerun có record; failed/AMD artifacts vẫn archive. Không chạy benchmark từ đợt tài liệu này.

## Review criteria

G6-01 bundle source/build/JAR/schema/workload/dataset checksums; G6-02 comparator/hardware/toolchain/config; G6-03 smoke reset/telemetry/cleanup. G6-04/05/06 attempt records có thể DONE dù INVALID/INCOMPATIBLE nếu attempt/evidence/classification đã lưu; không suy minimum gate pass. G6-07 chỉ gap report; G6-09 cuối buffer08/12 chốt PASS iff≥3 valid comparable Intel same application SHA/JAR, target5 chỉ stretch. G6-10 aggregate khi PASS; nếu NOT_MET thì limited-evidence summary. G6-11 không claim performance acceptance khi thiếu minimum; G6-13 publish report/limitations dù NOT_MET.

## Incident log template

Run/task ID; source/JAR/harness/locks; failure phase; classification/rationale; raw refs/hash; root cause; affected acceptance; owner/reviewer; patch/no-change decision; re-freeze/rerun impact; next action/date; closure. Nếu không có incident khi G6 chạy xong, log no-incident closure cùng run refs, không dùng NOT_APPLICABLE trước khi window hoàn tất.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — evidence layers và entry gate

[Preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) bổ sung currentmain90 pass,B snapshotArchfailure,C selected39 pass và JDBC NOWAITcapability. Không kết quả nào là officialAFTER/integratedG5 hoặc appG4-A-03 acceptance. Phiên preflight hostJava21.0.12.1 không exactbenchmarklock21.0.13;không compare latency preflight với IntelBEFORE.

G6-08 chờ HuyG6-03,diagnose incident/no-incident record với source/JAR/harness/lockidentity;proposedfix không tự runtimeconfigurationdrift. G6-12 chờ G6-10+G5-01/02,đánh từngcriterion pass/fail/inconclusive từactualrawdata,không thresholdrewrite. Approval/appintegration/runtime thiếu ghi [readiness](../05_IMPLEMENTATION_READINESS_GATE.md)/[decisionregister](../06_OPEN_DECISION_REGISTER.md). Testbaseline/component compatibility không thay MySQLapplication/concurrency/officialminimum≥3 evidence. Stop mismatchCPU/SHA/JAR/protocol,bảo toànfailedruns;NOT_MET vẫn báo limitation và hoàn thiệnG7.
