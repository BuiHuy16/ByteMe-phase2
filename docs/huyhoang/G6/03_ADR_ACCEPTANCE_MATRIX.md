> **Preparation reconciliation 2026-12-06T16:44:59.450801+00:00:** Integrated source2e1d54b now has actual [G5 evidence](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md):275 full-suite/45 eligible C1/C2/C4/NOWAIT/query/Arch/D gates; [G5-02 review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) recommend approval, human decisions pending. Earlier C/D-unmerged/B-R01-runtime/OD01-pending wording below is historical. G6 execution/evaluation remains BLOCKED: Huy actual G5-07 freeze SHA/JAR, AFTER comparator/smoke/run archives, final minimum decision/aggregate or shortfall not supplied. Available G5 evidence is an input map, not completed G6-08/12 or a benchmark substitute. No incident/no-incident/final evaluation created here.

# Bảng theo dõi nghiệm thu từng tiêu chí ADR

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Trace every approved criterion with source/test/evidence/limitations

**Phạm vi / Task IDs:** No threshold rewrite or fabricated acceptance · G6-12; G7-03/05; review G6-11/13.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

| Yêu cầu | Tiêu chí đã phê duyệt | Phần triển khai/task thực tế | Kiểm thử/protocol | Evidence áp dụng | Phạm vi source | Kết quả tại thời điểm ghi nhận | Bằng chứng còn thiếu | Owner | Reviewer |
|---|---|---|---|---|---|---|---|---|---|
| ADR001/QAS-A1 | ≥45 eligible overlappingC1,0oversell/lost update/targeted5xx | OrderService.create/Cart locked/Food reserve; A01 /04/05/06/08, G503 | OrderConcurrencyIntegrationTest C1+45repetitions | A08 /campaign45local PASS | b10fbe6 + f4385276 …→ f81378c | Local PASS / integrated PENDING | Official G5 same-source cases+review | Hoàng | Huy |
| ADR001/QAS-A2 | 3validIntelAFTER×15C4=0/45violations/servererrors | FoodService.updateFood /admin lock/checkout; A05 /06/08, G6 | C4 targeted +W3run_c4 | Local C4 PASS; official AFTER absent | A patch for local; frozen AFTER PENDING | PENDING official criterion | Frozen JAR/group/rawW3/validity | Hoàng correctness/Huy runs | Huy/Hoàng cross review |
| ADR001/QAS-A3 | Atmost1order/consumption;0/45 data/servererror rounds | Cart/Order transaction; A04 /06/08 | C2 targeted+W3run_c2 | Local C2 PASS; official AFTER absent | A patch local | PENDING official criterion | ComparableIntelrounds/DB/cart/status proof | Hoàng/Huy | Cross review |
| ADR001implementation | PESSIMISTIC_WRITE /hint0actualNOWAIT, Cart/Order→Food AS C, rollback/no-store/no autoretry | Repository locking/Cart/Food/Order/ GlobalErrors | RepositoryNowaitIntegrationTest; real Mutation Routes; batch tests | Corrected A03 /real A08 proof PASS local; OD01scopepending | b10fbe6 +2cb9cc… A03; f438… A08 | LOCAL_VERIFIED; formal/integrated pending | HuyOD01/proof scope/new gates | Hoàng | Huy |
| ADR001/QAS-A4 | W2medianp95≤52.591ms/p99≤76.844ms, servererrors0 | G6-11/12; frozen A behavior | LockedW2, resources/committed throughput/conflicts | No official AFTER | Frozen SHA/JAR PENDING | INCONCLUSIVE | ≥3validIntelrawmetrics/comparator/minimum | Huy runs/Hoàngeval | Cross review |
| ADR002/QAS-B1 | Nonempty3appSELECT/captured≤4, sizes1/5/20/50, no per-order item SELECT | OrderRepository page IDs/left fetch/count; OrderService.list; B01 …06 | OrderQueryCountIntegrationTest SQL/statistics | Historical query 8 PASS; new B08 records 3 SELECT,135/175 | eaf2597 historical; ce68896 recorded; main 553e9fc | SOURCE_FIX_VERIFIED / new head runtime pending | ExactnewheadArch/list/query raw | Huy | Hoàng |
| ADR002/QAS-B3 | Empty/zero/multi/ties/owner/filter/page/total/DTO unchanged | B04 /05/08/09; G504 | OrderServiceTest / OrderQueryCountIntegrationTest | Historical/recorded B proof | B heads as above | REVERIFICATION_REQUIRED | New combined source page/API reports | Huy | Hoàng |
| ADR002/QAS-B2 | W1arrival5RPS/error/businessreject/servererror 0, p95≤28.384ms, p99≤35.670ms | G6-11/12 | LockedW1/DBdigest/time/rows/resources | No official AFTER | Frozen AFTER PENDING | INCONCLUSIVE | Minimum≥3comparableIntelgroup | Huy | Hoàng |
| ADR002response-time claim | Onlyifp95≤24.329ms ORp99≤30.574ms; separatefromqueryefficiency | G7 quality/experiment | Median-of-runs, no pooling | No AFTER latency | Frozen AFTER PENDING | INCONCLUSIVE | Actual raw percentiles/minmaxCV/variance | Huyexperiment/Hoàng quality | Cross review |
| ADR003/QAS-C1/C2 | 0 repository→service,0top-level cycles, defaultArchrules | C 8d4dc39 repoexceptions/service mapping | ArchitectureTest 7 rules | C39 /CD187contains7Arch PASS | 8d4dc39 (+CD patch for CD) | Local PASS / integrated PENDING | CnewA+Bbase/ C07 /D impacted gates | Huy | Hoàng |
| ADR003/QAS-C3 | Duplicate 409 ACCOUNT_CONFLICT /general 500, no-store/cause/no DB leak/auth preserve | Register/Login/MySqlAccountRepo/ C05 /06 | C service/repo/Auth web/MySQL race | C39 /CD187 PASS snapshot | 8d4dc39 snapshot | Local PASS / integrated PENDING | Same-source Auth handoff/raw/review | Huy | Hoàng |
| ADR004/QAS-D1 | Registeredunlisted3roles403/an on 401/counter 0 | D terminal denyAll / D01 /02/04 | FailClosedAuthorizationTest 4 probe+3 invalid | D79 +32 PASS local | b10fbe6 + b13ed4 … | Local PASS / main not integrated | Ready C base/D final gates/review | Hoàng | Huy |
| ADR004/QAS-D2/D3 | 18×4 same policy, ApiError /401 Bearer/no-store, Auth context/C gates | D03 /05/06/07 | D72 matrix/Auth/security/Arch | CD187 PASS; D standalone 168 PASS /1 FAIL | 8d4dc39 + 468c85 … vs b10fbe6 + b13ed4 … | Integrated PENDING / standalone FAIL known | D05 context/full coverage/same-source proof | Hoàng | Huy |
| Crosscutting/DoD | AllG5/noP0/actual reviewed freeze/full SHA/JAR, source/config scope preserved | G5-01…07/fourmerges | Full/API/Docker/cleanup/integrity | No official integrated G5/freeze | Actual frozen pending | PENDING | Mandatory gates/freeze/approval record | Owners per tracker | Othermember |

## Đầu vào và quy tắc đánh giá

BEFORE: lockedIntelaggregate/source/config at `docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json` và markdown; actual BEFORE JAR/schema/workload/dataset/toolchain/hardware lock manifests trong run archives. AFTER: actual frozen application SHA/JARSHA256/build provenance/config/schema/workload/dataset locks, hardware group, per run manifest/raw metrics/resources/comparator/validity/minimum decision — hiện chưa có official group trong relevant artifacts.

≥3validcomparableIntelsametreatmentruns mới minimum PASS; target5stretch,08/12bufferchốthiếuthìNOT_MET. Attempt task DONE có thể INVALID/INCOMPATIBLE nếu attempt/evidence/classificationđãlưu, nhưng không minimum PASS. NoAMD/Intel/mixedSHA/JAR/local/Kagglepooling; median of từng run, min/max/CV, khôngrequestsamplepool/cherry-pick. Missing CPU/RAM/GC/DB/Hikaritelemetry làunavailable, không 0. Local elapsed NOWAIT không benchmark latency. 409fastreject phải xét cùng successful/committed throughput/businessconflictrate.

G3architectureapprovedkhôngG4implementationaccepted. Local criterion PASS giữ đúng scope, missing integrated proof→ PENDING / REVERIFICATION_REQUIRED, performance INCONCLUSIVE. Actual reviewer/decision record separate. [Evaluationprocedure](02_CORRECTNESS_EVALUATION.md), [incidentrunbook](01_BENCHMARK_INCIDENT_PROCEDURE.md), CP7 ready.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
