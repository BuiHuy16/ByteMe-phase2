# Phương pháp đánh giá correctness và comparability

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
> Task: G6-12; G6-08; reviewer G6-10/G6-11/G6-13. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Entry và current observations

G6-12 chờ G6-10, G5-01, G5-02; snapshot chưa đủ. BEFORE Intel có3 valid runs02/04/05;01/03 AMD giữ riêng. CRC +62 checksum nội bộ mỗi ZIP đã được kiểm tra read-only trong khảo sát30/11; điều này xác minh integrity, không tái chạy workload hoặc chứng minh AFTER.

## Evaluation procedure

1. Lấy frozen application full SHA/JAR checksum và G5 test/black-box/concurrency/query/security reports. Phân biệt repository/docs SHA với executable treatment SHA. Comparator yêu cầu provenance present; within AFTER group phải cùng app/JAR, BEFORE→AFTER chỉ application treatment được khác theo protocol.
2. Chạy/đọc comparator output do Huy cung cấp. So CPU model/core/quota/cpuset/cgroup memory/OS/kernel/runtime image, exact tool versions/binary hashes, configuration/workload/dataset locks. Chỉ host MemTotal có tolerance1MiB đã có trong comparator; cgroup limits match tuyệt đối. Không gộp AMD/Intel, local Docker/Kaggle hoặc mixed treatment.
3. Gate correctness theo [ADR matrix](03_ADR_ACCEPTANCE_MATRIX.md): raw rounds + final DB cho C1/C2/C4/rollback; query SQL/count và full pagination; ArchUnit AFTER và Auth regression;18 rows/unlisted controller counter/error contract. Kiểm report source SHA, denominator, skipped/error, missing evidence.
4. C1 G2.3 6/15 còn official BEFORE0/45: cần comparable overlap protocol để nói định lượng. Nếu AFTER0/45 chỉ là invariant/regression observation theo protocol mới, không tính “100% improvement” từ hai protocol khác.
5. Khi minimum run gate PASS, đọc median-of-runs percentiles/throughput/variance, không pool samples. W2 guard p95≤52.591 ms/p99≤76.844 ms/server errors0; W1 order-list guard p95≤28.384 ms/p99≤35.670 ms,0 errors/business rejections/server errors. Chỉ response-time improvement nếu W1 p95≤24.329 ms hoặc p99≤30.574 ms. Query-count improvement không tự đồng nghĩa response-time improvement.
6. Báo conflict rate, successful/committed throughput, resource CPU/RSS/GC/DB query/lock telemetry. Nhanh hơn do409 không đủ performance improvement. Missing Hikari/live telemetry là unavailable/NA, không gán0.
7. Mỗi criterion = PASS/FAIL/INCONCLUSIVE/PENDING với evidence cụ thể. Minimum NOT_MET → performance acceptance INCONCLUSIVE; correctness local đủ evidence có thể kết luận trong phạm vi protocol của nó, không gắn official combined acceptance PASS.

## Report template để cập nhật

| Nhóm | BEFORE quan sát đã có | AFTER | Result / limitation |
|---|---|---|---|
| C1 | G2.3 6/15; official0/45 | PENDING | PENDING, cần protocol equivalence |
| C2 | official0/45 data;1/45 server-error rounds | PENDING | PENDING |
| C4 | official37/45 violations | PENDING | PENDING |
| Query |4/8/23/53 SELECT sizes1/5/20/50 | PENDING integrated report | PENDING |
| Dependency |main2 reverse imports;1 cycle assessed | C branch code OBSERVED, raw review PENDING | INCONCLUSIVE integrated |
| Authorization |main authenticated fallback; subset policy tests | PENDING18/18+probe | PENDING |
| W1/W2 |Locked Intel aggregate | PENDING | INCONCLUSIVE performance acceptance |

Open issues: Huy cung cấp frozen AFTER group, raw branch and integrated reports; team chốt NO_WAIT budget trước test; không đổi thresholds hồi tố. Chưa có claim Phase2 hoàn tất.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — evidence layers và entry gate

[Preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) bổ sung currentmain90 pass,B snapshotArchfailure,C selected39 pass và JDBC NOWAITcapability. Không kết quả nào là officialAFTER/integratedG5 hoặc appG4-A-03 acceptance. Phiên preflight hostJava21.0.12.1 không exactbenchmarklock21.0.13;không compare latency preflight với IntelBEFORE.

G6-08 chờ HuyG6-03,diagnose incident/no-incident record với source/JAR/harness/lockidentity;proposedfix không tự runtimeconfigurationdrift. G6-12 chờ G6-10+G5-01/02,đánh từngcriterion pass/fail/inconclusive từactualrawdata,không thresholdrewrite. Approval/appintegration/runtime thiếu ghi [readiness](../05_IMPLEMENTATION_READINESS_GATE.md)/[decisionregister](../06_OPEN_DECISION_REGISTER.md). Testbaseline/component compatibility không thay MySQLapplication/concurrency/officialminimum≥3 evidence. Stop mismatchCPU/SHA/JAR/protocol,bảo toànfailedruns;NOT_MET vẫn báo limitation và hoàn thiệnG7.
