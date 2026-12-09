<!-- G6-CURRENT-20261209 -->
## Workflow status and human checkpoint

**PUBLISHED_PENDING_WORKFLOW_RECONCILIATION — candidate evidence reconciliation, not accepted official task execution.** The primary task is not `REVIEW_READY` or `DONE`. Prerequisite review is `HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION`; actual Hoàng APPROVE decisions are recorded; owner workflow reconciliation remains pending. Huy has not accepted this primary deliverable.

[Prerequisite review and exact decision scope](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md). No historical exception is extended. No official tracker, production/test/harness, frozen artifact or raw evidence was edited. No new application test or benchmark was run. Candidate technical findings below can be promoted only after the mandatory gate is actually open.

# G6-12 — exact20criterion candidate acceptance matrix

IDs A1–D5 are the numbered acceptance paragraphs within approved G3.2 workstreams, not QAS numbers (A1 evaluates QAS-A2). The **Exact requirement** cells reproduce all 20 official paragraphs. Threshold wording is unchanged, including historical “đề xuất” wording; approval status comes from the project decision. PASS means a prepared technical evidence result, not final acceptance or a bypass of the pending G6-10 gate.

Evidence IDs resolve in the [Correctness Evaluation inventory](02_CORRECTNESS_EVALUATION.md#evidence-inventory). Each row references applicable historical G5 and frozen source identities, not a new JAR execution. [Reviewer JSON](../Evidence/g6-review-20261209/offline-review.json) provides calculations, archive hashes, states and security case paths; [prerequisite review](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md) records exact publication heads.

| ADR / criterion | Exact requirement / expected threshold | Actual prepared result | Evidence | Source identity | Limitation | PASS/FAIL/INCONCLUSIVE |
|---|---|---|---|---|---|---|
| ADR-001 A1 | Trên tối thiểu **3 AFTER run Intel-compatible × 15 round/scenario**, QAS-A2 đạt **0/45** invariant violation và **0** server-error round. | 3 Intel × 15 C4; 0/45 violations and 0 server errors | E9 records.c4_rounds; E8/E9 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | 45 rounds; client barrier does not prove DB overlap | **PASS — candidate technical** |
| ADR-001 A2 | QAS-A1 phải đạt **0** oversell/lost update trong ít nhất **45 overlapping rounds** bằng protocol có thể chứng minh transaction overlap hoặc tái hiện được BEFORE. Nếu official client-barrier protocol tiếp tục không tái hiện baseline C1, chỉ được tuyên bố “đóng regression/invariant”, không tuyên bố định lượng mức cải thiện C1 từ 6/15 xuống 0/45 nếu protocol không tương đương. | G5 C1: 45/45 eligible overlapping rounds; 0 oversell/lost update/targeted 5xx | E1/E2 campaign and raw rounds | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Targeted 6/15 and official client-barrier 0/45 are different protocols | **PASS — candidate technical** |
| ADR-001 A3 | QAS-A3 đạt **0/45** data violation, **0/45** server-error round và tối đa một committed order/stock consumption mỗi cart. Exact 4xx/conflict response là quyết định API cần chốt ở design review G4, nhưng 5xx không được chấp nhận cho expected contention. | 45 C2 states: 1 order, quantity 2, stock 8, cart 0; 0 data/server-error rounds | E9 records.c1_c2_state_review/w3; E1 targeted C2 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Recorded fixtures and schedules only | **PASS — candidate technical** |
| ADR-001 A4 | Guard hiệu năng đề xuất để review: median-of-runs W2 checkout p95 không quá **52.591 ms** và p99 không quá **76.844 ms** (tối đa +10% so với BEFORE); server error vẫn bằng 0. Ngưỡng +10% là budget đánh đổi dự kiến cho correctness, chưa phải SLO sản phẩm. | Group median p95 50.716280ms / p99 75.607633ms; server errors 0 | E9 metrics and raw-derived W2 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Run3 68.685/99.404ms; cause unknown; guard is not a product SLO | **PASS — candidate technical** |
| ADR-001 A5 | Existing sequential checkout/cancel/rollback behavior, ownership/RBAC và order snapshot phải giữ nguyên; full regression hiện có cùng targeted concurrency tests mới đều pass trên MySQL thật. | Integrated 275 PASS; C1/C2/C4, NOWAIT, rollback, RBAC and snapshot assertions pass | E1 XML/raw; E3 API; linked NOWAIT JSON | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Same-source proof; not a fresh frozen-JAR run | **PASS — candidate technical** |
| ADR-002 B1 | Targeted query-count test trên MySQL thật trả **≤4 captured SELECT/request** cho page size 1, 5, 20 và 50; query count không tăng theo số order trong page và không còn pattern một `order_items` SELECT/order. | Sizes 1/5/20/50 captured 3/3/3/3 SELECT ≤4; 0 collection fetch | E4 result; E1 query XML; repository source | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Original targeted XML/environment missing; integrated XML is separate | **PASS — candidate technical** |
| ADR-002 B2 | Pagination, total/count, sort, filter, ownership/RBAC và Order DTO/item snapshot không đổi; không duplicate/missing row; existing regression cùng query-count tests mới đều pass. | Eight query invocations and integrated list/contract regression pass | E4 cases; E1 XML; OrderService.list/assemble | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Fixture bounds; no universal page/workload claim | **PASS — candidate technical** |
| ADR-002 B3 | Trên tối thiểu ba AFTER run hợp lệ, W1 order-list giữ **0 error, 0 business rejection, 0 server error** và arrival rate tương đương lock 5 RPS. | 3 valid Intel runs; order_list errors/rejections/server errors 0; about 5 RPS | E9 operations; immutable owner aggregate | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Locked arrival rate; no maximum-capacity claim | **PASS — candidate technical** |
| ADR-002 B4 | Guard bắt buộc: median-of-runs p95 không quá **28.384 ms** và p99 không quá **35.670 ms** (tối đa +5% so với BEFORE). Chỉ tuyên bố **response-time improvement** nếu p95 hoặc p99 giảm ít nhất 10% (p95 ≤ **24.329 ms** hoặc p99 ≤ **30.574 ms**); nếu không đạt, chỉ tuyên bố cải thiện data-access efficiency dựa trên query count/DB telemetry. | Median p95 20.482340ms / p99 25.948725ms; Δ −24.230% / −23.615% | E9 metrics; evaluation quantitative table | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Guard +5%; improvement threshold −10%; three runs | **PASS — candidate technical** |
| ADR-002 B5 | AFTER report phải ghi total order-list SELECT/request và DB query digest/time/rows; không dùng riêng endpoint latency để suy ra nguyên nhân. | Captured and attributed 3 SELECT/request; count/time/rows for all six runs reported | Evaluation B5 tables; E9 b5 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Truncated digest text; attribution is not causal proof; join rows examined increase | **PASS — candidate technical** |
| ADR-003 C1 | Hai ArchUnit rules chạy trong default suite và chứng minh **0** `repository → service` dependency, **0** top-level package cycle. | Seven default ArchUnit checks pass, including reverse dependency 0 and cycle 0 | E1 Architecture XML; ArchitectureTest source | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Imported production package graph scope | **PASS — candidate technical** |
| ADR-003 C2 | Repository dùng exceptions nội bộ; `RegisterService`/`LoginService` map sang service exceptions hiện hữu và giữ cause cần thiết. | Repository-local exceptions; Register/Login translation preserves causes | RepositoryExceptionTest/AuthServiceExceptionMappingTest XML and source | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Scope limited to the approved Auth boundary | **PASS — candidate technical** |
| ADR-003 C3 | Auth unit/web/integration regression pass; duplicate account vẫn là `409 ACCOUNT_CONFLICT`, persistence failure khác không lộ DB/vendor message. | Auth unit/web/MySQL pass; duplicate 409 ACCOUNT_CONFLICT; no vendor detail leak | E1 Auth XML; E3/E5 API; C06 evidence | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Retained G5 runtime-provenance limitations | **PASS — candidate technical** |
| ADR-003 C4 | Không sửa `OrderService`, `OrderRepository`, Cart/Food paths, DTO/entity, schema, endpoint/payload hoặc method ownership G4-A/G4-B. | Merged G4-C diff contains owned Auth boundary/tests; no A/B-owned paths | git diff 553e9fc → 245eed6; C07 record | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Inspect this workstream diff, not the entire integrated history | **PASS — candidate technical** |
| ADR-003 C5 | Không dùng G4-C để tuyên bố toàn hệ thống đã chuyển sang clean/hexagonal architecture; DTO/entity và hotspot refactor vẫn deferred. | Qualitative boundary/testability benefit only; deferred scope explicit | Evaluation ADR-003 and limitations | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | No percentage or system-wide clean/hexagonal claim | **PASS — candidate technical** |
| ADR-004 D1 | Protected chain kết thúc bằng `.anyRequest().denyAll()`; explicit matcher của 18 endpoint giữ nguyên. | Protected chain terminal denyAll; explicit 18-operation policy preserved | SecurityConfiguration; D diff 245eed6 → 213db40 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | The 18 operations include public routes | **PASS — candidate technical** |
| ADR-004 D2 | Role matrix bao phủ **18/18** endpoint và bốn caller classes; public/role behavior không drift. | 72/72 matrix cases within 82 security test invocations | E1 UC records/FailClosedAuthorizationTest XML; E3 | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | Real controllers/filter chains; services and JWT decoder mocked; live API support separate | **PASS — candidate technical** |
| ADR-004 D3 | Synthetic test-only unlisted route trả 403 cho valid CUSTOMER/EMPLOYEE/ADMIN, 401 cho anonymous và controller invocation bằng 0. | Three valid roles 403, anonymous 401; actual probe invocation counter 0 | E9 g5_cases.unlisted_cases; E1 four D-UNLISTED raw files | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | HTTP denial alone is not controller-counter proof | **PASS — candidate technical** |
| ADR-004 D4 | Existing Auth/Food/Cart/Order security regression, C architecture/Auth gates và 401/403/no-store contract pass sau integration. | Integrated security/Auth/C gates pass; 401/403/no-store preserved | E1 XML: Auth 8 / Arch 7 / D 82; E3/E5 contracts | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | 82 is a subset of 275, not another campaign | **PASS — candidate technical** |
| ADR-004 D5 | Không thêm endpoint production, wildcard allow-list, JWT key rotation/revocation, observability hoặc business/database change. | D production diff changes terminal fallback only; probe is test-only | Reviewed D diff and actual source | G5 2e1d54b / e330be6; frozen 780193d; publication 7f85711 | No JWT rotation/revocation or complete-security claim | **PASS — candidate technical** |

## Decision boundary and remaining acceptance

All 20 candidate criteria have applicable evidence; no FAIL or INCONCLUSIVE is forced or hidden. PASS remains scoped to the recorded fixtures, protocol and provenance. Unknown incident causes are not missing criterion evidence when the approved invariant or group guard was directly measured. The primary task remains **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION** until G6-10 workflow opens; Huy can request changes to this candidate.

- [x] Actual Hoàng upstream APPROVE decisions recorded on 2026-12-09; see [decision record](../Evidence/g6-review-20261209/human-approvals.json).
- [ ] G6-10 formal workflow/publication reconciled.
- [ ] Huy accepts G6-08/G6-12 deliverables and retained limitations.
- [ ] Authorized publication completed; official tracker reconciled by the appropriate owner.


## Actual approval checkpoint — 2026-12-09

Nguyễn Văn Huy Hoàng explicitly approved all nine prerequisite scopes at S19/S20/S21; [decision record](../Evidence/g6-review-20261209/human-approvals.json) contains full SHAs, exact task titles/criteria, retained findings and the actual recording date. No reapproval is requested for these unchanged scopes, and no GitHub APPROVED event is invented. This package publishes the approvals; actual remote verification is recorded in the PR receipt. The owner tracker/integration is not changed here. Status: **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**; Huy primary acceptance remains pending. PR22 is now merged into main; PR21 remains draft with an ancestry-only head update and identical reviewed tree.


## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.

<details>
<summary>Historical snapshots preserved verbatim</summary>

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

</details>
