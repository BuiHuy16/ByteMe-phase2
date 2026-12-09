> **Preparation reconciliation 2026-12-06T16:44:59.450801+00:00:** Integrated source2e1d54b now has actual [G5 evidence](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md):275 full-suite/45 eligible C1/C2/C4/NOWAIT/query/Arch/D gates; [G5-02 review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) recommend approval, human decisions pending. Earlier C/D-unmerged/B-R01-runtime/OD01-pending wording below is historical. G6 execution/evaluation remains BLOCKED: Huy actual G5-07 freeze SHA/JAR, AFTER comparator/smoke/run archives, final minimum decision/aggregate or shortfall not supplied. Available G5 evidence is an input map, not completed G6-08/12 or a benchmark substitute. No incident/no-incident/final evaluation created here.

# Đánh giá tính đúng đắn và ranh giới hiệu năng

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Tổng hợp actual BEFORE/AFTER đúng protocol/source

**Phạm vi / Task IDs:** Preparedanalysis, final AFTER inputs PENDING · G6-12; review G6-10/11/13.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Thực hiện tại thời điểm CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Những phát hiện thực tế có thể kết luận tại thời điểm ghi nhận

BEFORE G2.3 C1oversell6/15, C4 lost update 12/15; officialIntelBEFOREC10/45, C437/45, C2 data 0/45/servererror 1/45. Khác protocol nên không gộpdenominator/tính100%improvement. Querydiagnostic4/8/23/53SELECT cho1/5/20/50; official latency/config baseline ở lockedaggregate.

Local A164 PASS /campaign45eligible PASS /rollback/NOWAIT/real 409 proves deterministic correctness trên A patch published f81378c; noallinterleavingclaim. MainA+B đã merge, new B wrapper static fixed; recorded B08 query budget 3/nonempty và135/175 khôngrawindependentnewrunhere. C39 /CD 187 proves snapshot boundaries/Auth compatibility; D79 role/probe/invalid+32 regression PASS, standalone 168/1 scope failure. All these scopes different; official A+B+C+D/G5 and freeze/AFTER pending.

## Quy trình đánh giá cuối cùng khi đủ đầu vào

1. Check task dependencies G6-10+G5-01/02 and raw source/group. Freeze application SHA/JAR, docsSHAseparate; actual build toolchain/config/schema/workload/dataset locks, review and G5 gates.
2. Review Huycomparator exact manifest reports: CPUmodel/core/quota/cpu set/cgroupmemory, runtime image/tool binary versions, lock hashes. ExistinghostMemTotaltolerance1MiB không generalconfigwaiver; useactualcomparatorrules, don'trewrite for pass.
3. Match [ADRcriterionmatrix](03_ADR_ACCEPTANCE_MATRIX.md) each criterion→source/test/raw/run/denominator/result/limit. C1actualoverlap/DB invariants, C2/C4 state/conservation/rollback, B SQLcounts/contracts, CArch/Auth, D18 /probe/headers/context. Requiredintegratedproofcannotbeassembledbyaddingisolated PASS counts.
4. Performance only after minimum PASS ≥3 valid same-treatmentIntel. Compare median of từng run percentiles, successful/committed throughput/conflicts, CPU/RSS/GC/DB rows/digest/locktelemetry; rawmetricsmustsupportcausalclaim. Exact guards/thresholds from matrix unchanged.
5. Missing AFTER/minimumNOT_MET→performance INCONCLUSIVE; writevalidobservations/shortfall/limitations andfinishreports/submissionduties, nofakeaggregate. Actualmetcriterioncan PASS only with its applicable scope/evidence; formal acceptance by reviewer separate.

## Đầu ra cần có để hoàn tất G6-12

Criterion table hoàn chỉnh với source SHA/JAR/patch, BEFORE/AFTER protocol/hardware/lockequivalence, raw refs/checksums, pass/fail/inconclusive/pending, residualtradeoffs/assumptions, Huy review. No invented throughput/latency/resource/improvementvalues. Prepared procedure complete; finaldata/evaluationacceptancependingexternally. CP7 prompt/commands available.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
