# Báo cáo kỹ thuật cải tiến kiến trúc ByteMe Phase2

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Báo cáo có lập luận, implementation mapping và evidence thực tế

**Phạm vi / Task IDs:** Prepared final narrative; conclusions bounded by missing official inputs · G7-01/03; G6-12.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Executive summary

ByteMe giữ kiến trúc layered monolith phục vụ một nhà hàng. Phase2 chọn bốn thay đổi hẹp dựa trên correctness, query amplification, dependency graph và authorization fallback evidence. A đã hiện thực locking/atomicity và vào main trước B; B đã hiện thực two-step fetch, sửa business-layer pagination dependency và merge. C có implementation trên branch riêng, D có local fail-closed implementation và tests; cả hai chưa vào main ở observation 553e9fc. Vì thế báo cáo có thể kết luận local correctness/security và static architecture changes trong phạm vi đã kiểm, chưa thể kết luận toàn bộ integrated system accepted hoặc performance improved.

G3 architecture decisions và plans được project chấp thuận28/11, không phải individual implementation sign-off. Official tracker giữ G3DONE và A09 / B07 / B08 DONE theo records; các task khác có trạng thái riêng. Documentation hoàn chỉnh về phương pháp và traceability không thay runtime/approval/freeze/submission.

## Project context và architecture problem

Một Java 21/SpringBoot3.5.16 application với controller→service→repository, MySQL 8.4/ InnoDB, JWT RS256 và18 operations cho CUSTOMER/EMPLOYEE/ADMIN. Hai thành viên, scope giữ nguyên business/API/schema/config để isolate application treatment. Không có evidence đòi microservices, broker hay distributed cache.

BEFORE checkout ordinaryreads Cart/Food rồi read–modify–write; @Transactional giữ rollback nhưng không serialize competing reads. Stock≥0 vẫn có thể oversell vì hai orders cùng tiêu thụ một snapshot. Admin absolute stock assignment tạo lost update; same-cart/order state paths cần consistency guards. G2.3 tái hiện C1 6/15/C4 12/15; official Intel BEFORE ghi C1 0/45, C4 37/45, C2 servererror 1/45. Các protocols không tương đương nên không gộp observations hoặc tuyên bố giảm100% bằng denominator khác.

Order list lazy item mapping tạo diagnostic SELECT4/8/23/53 theo size1/5/20/50; Auth adapter có hai service exception imports tạo service↔repository cycle. Protected security chain kết thúc authenticated nên route mới không matcher vẫn cho mọi valid role qua.18 endpoints hiện tại đều có explicit policy; đây là exposure khi thay đổi route, không kết luận production exploit đã xảy ra.

## Approved decisions và actual implementation

| ADR | Rationale / tactic | Actual implementation và integration |
|---|---|---|
|001 | Pessimistic row locks, NOWAIT, Cart/Order→Food AS C; ít migration hơn optimistic version, preserve aggregate atomicity | f81378c /merge c63ece3 trong main: Cart locked snapshot, batch validate/reserve/release, admin and Order mutation locks, rollback/typed 409/no-store/no automatic retry |
|002 | Paginate IDs, nonpaginated left-fetch items, validate/reorder, explicit count in readOnly transaction | ce68896 / 3398fb1 →merge 553e9fc : owner/filter/sort/page/DTO unchanged; PageRequest constructed in repository wrapper, business-layer ban unchanged |
|003 | Repository-local exceptions/service mapping and executable direction/cycle gates | C 8d4dc39 chưa main; adapter 0 service imports, cause/vendor mapping preserved,7Archrules/Auth tests |
|004 | Terminal denyAll for unmatched routes, preserve explicit 18 role policies, registered probe guard | D dirty work tree base b10fbe6, not main;79 cases plus32regression; D05 scoped Auth fixture patch thửdetachedCD, final integration pending |

Checkout locks Cart before readingitems, batchloads distinct Food IDs orderedASC, validates all rows/quantities/state before mutation, creates immutable item snapshots and saves Order/clears Cart in caller transaction. Cancellation locks Order, groups quantities overflow-safely and releases once under same Food protocol; confirm/status/admin paths participate in approved lock graph. No Food→Cart/Order in version introduced with in scope; implicit FK/flush locks vẫn có thể deadlock, handled typed rollback/conflict. Không hứa absolute deadlock freedom.

B's graph query preserves zero-item orders viaLEFTJOIN, avoids collection pagination, validates exact ID set then reorders deterministically. C local exceptions remove reverse dependency without claiming whole-system hexagonal architecture. D does not replace JWT/principal/error/ownership infrastructure; only terminal policy changes. Its narrow test-only scope fixture policy is isolated from fail-closed probe proof, not production allow-list.

## Correctness evidence và architecture compliance

Archived A164/164 PASS and 45 attempts/45 eligible/45 PASS,0oversell/lost update/targeted5xx; corrected A03 real repository SQL NOWAIT, distinctconnections/holder>3.2s/typed 3572/Spring rollback/HTTP409; later A08 real mutation route proof.13/13 archived A source hashes match published f81378c. Current main has 3 shared files changed byB, so official combined proof requires new gates.

B-R01 SOURCE_FIX_VERIFIED — RUNTIME_RETEST_PENDING independently on current head. B08 records A+B135/full 175, query 3 for allrequiredsizes/0 collection fetch, but raw exact new head 175 package not found in inspected relevant artifacts. Historical eaf2597 Archfailure remains valid old source observation, not unresolved current source defect.

 C39 selected pass and detachedCD187pass include7Archrules/Auth/cause/no-leak. Main still pre-C reverse exception imports; C integration/gate on A+B pending. D79 actual chains/controller counters preserve 72 policy cases and4registeredunlisted+3 invalid bearer; D standalone 168 PASS /1 FAIL fixture echo 403, detachedCD187 PASS with test-only policy. Different source scopes can not be pooled as integrated acceptance.

Exact source/test/raw mapping in [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md), [evidence index](../Evidence/EVIDENCE_INDEX.md), [ADR criterion ledger](../G6/03_ADR_ACCEPTANCE_MATRIX.md). Historical failures and invalid measurement retained; no skipped gates or fabricated reviewer decisions.

## Performance evaluation boundary

Query efficiency is separately testable from endpoint latency. There is no reviewed frozen A+B+C+D JAR or valid official AFTER group available in current evidence. W1/W2 latency, successful/committed throughput, CPU/RSS/GC/DB metrics and improvement percentages remain PENDING / INCONCLUSIVE. Local NOWAIT timings are not benchmark samples. Compare only ≥3validcomparableIntel same-treatment runs with locked config/workload/dataset/toolchain; median of từng run, min/max/CV, no samplepooling/cherry-picking. Exactthresholds remain approved in ADRcriterionledger. MinimumNOT_MET still requires honest limited report and submission duties.

## Trade-offs, limitations và remaining integration

Exclusive locks serialize competing stock writers but create visible 409 rejection and possible contention latency; no automatic retry/idempotencycontract. Two-step fetch controls roundtrips but adds assembly logic and still multiplies rows by item cardinality; memory/DB resource impact unmeasured. Local exception mapping adds types but scopes cycle removal. denyAll increases explicit route policy maintenance and requires carefully isolated test fixtures.

Concurrent CartCRUD/first-cartcreation, broad DTO/entitycoupling, Foodsearch/index/cache tuning, JWTrotation/revocation/proxy/TLS/audit are deferred. Finite 45 rounds and registered probe tests do not prove all interleavings or vulnerability-free deployment. Missing publicinfra/precedence/body coverage must be assessed on final D source, not presumed complete from 79 count.

Shortestremainingpath: Huy C integration/new head proof/ C05 - C06 handoff/ C07 merge → Hoàng D05 owned setup/ D06 same-source gates → Huy D review/authorized D merge → official G5/freeze → Huy AFTER/evaluation + Hoàng correctness/report → final G7 review/package/receipt. [Unifiedplaybook](../07_CODING_EXECUTION_PLAYBOOK.md) provides exactcheckpoints; no designrestart needed, actual new source may require bounded impact review.

## Conclusion và closure inputs

Implemented local tactics have evidence supporting their targeted mechanisms and invariants. Main already contains A+B; C/D final integration, new combined verification, formal dispositions and performance evaluation remain external inputs. Finalizing G7-03 requires actual G7-01/G7-02/G6-12deliverables: append integrated/frozen SHA/JAR, per criterion results/limitations/raw links and real review. Do not replace this bounded conclusion with “all Phase2 passed” without those artifacts.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Báo cáo cải tiến kiến trúc

## Actual implementation report — local pre-final draft

AF01/AF02/AF04 are addressed on A feature: checkout locks Cart before materializing its item snapshot; Food IDs are sorted and loaded once using PESSIMISTIC_WRITE/hint0; validate every Food before mutation. Reservation/release use one caller transaction. Cancel/confirm/status lock Order; cancellation groups duplicate Food quantities with overflow-safe addition. Admin update/delete use the same Food lock protocol. Success DTO snapshots and role/ownership semantics remain unchanged. GlobalErrors already mapped actual translated failures to409 CONCURRENT_UPDATE/no-store; no broad exception mapping or retry was added. OpenAPI removes obsolete Phase1 no-lock statement.

AF10 is addressed on separate D branch by one terminal rule change.18×4 rolecases preserve policy; registered unlisted route denies anonymous401 and each authenticatedrole403 with controller0. No new productionroute/permission/schema/isolation/dependency.

Evidence: [A full164PASS](../Evidence/deferred-20261201T103453Z/A08-full-regression.json),[45overlapC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[D/CD results](../Evidence/deferred-20261201T103453Z/completion-final.json). Actual same-cart baseline500 is replaced by409 while laterrequest retains400 EMPTY_CART; admin20/checkout3 no longer produces invalid-success final7 in deterministicC4. These observations are scoped to recorded tests,not proof of everyinterleaving.

Trade-offs: exclusive locks create contention rejection; latency/conflict rate under officialload not measured. CartCRUD/first-cart races remain outofscope. Batch queryplan observed PRIMARY/range/no-filesort on fixtures,not a universal optimizer guarantee. Local architecture tests pass,while B-R01 still blocks valid integrated acceptance. DsharedAuth fixture patch tested only in CD. Freeze/benchmark/review pending; topology remains layeredmonolith.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-01, G7-03; G6-12. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Mục tiêu và bối cảnh

ByteMe phục vụ một nhà hàng, Java 21/Spring Boot3.5.16/MySQL8.4, layered monolith. Phase2 cải tiến thuộc tính chất lượng dựa trên evidence và so sánh một cấu hình phần cứng theo P2-01…04. Không có evidence cần microservices, broker hoặc distributed cache. Bản này có phân tích rationale/implementation gap thật, chưa là final report được nghiệm thu.

## As-Is quan sát tại snapshot

Controller→service→repository/entity; service giữ transaction; JWT/roles ở hai security chains. Checkout đọc cart, reserve từng Food theo read–modify–write, save OrderItem snapshot, clear cart. `@Transactional` giữ atomicity nhưng không serialize competing writers. Order list root page rồi mapper chạm lazy items, phù hợp N+1 observed BEFORE. Auth adapter import hai service exceptions tạo reverse boundary. Security unmatched routes chỉ cần authenticated. Source baseline executable tree không diff với application SHA510f641… trên src/POM/Docker/Compose/scripts trong Git diff đã chạy; đó là code identity, không current runtime pass.

## Evidence khiến chọn bốn lát thay đổi

- Consistency: G2.3 C1oversell6/15 và admin12/15; official Intel admin37/45. Same-cart dữ liệu đúng nhưng server-error1/45 là guard. Hai protocol C1 khác nhau, không xóa hoặc pool observations.
- Data access: G2.3 capturedSELECT4/8/23/53 cho1/5/20/50 Orders; latency đơn request diagnostic không là official benchmark.
- Maintainability: Auth adapter hai reverse imports, một service↔repository cycle; main ArchUnit chưa chặn hướng này/cycles.
- Security/modifiability: authenticated fallback khiến route mới quên matcher được mọi valid role qua; không khẳng định production exploit hoặc18 endpoint hiện tại sai quyền.

Nguồn: [G2.3 concurrency](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md), [query](../../phase2/evidence/g2.3/2026-11-19/query/summary.md), [Intel BEFORE](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md), ADR findings AF-01/02/03/07/10.

## To-Be đã duyệt và implementation trace

| ADR | Tactic và rationale | Actual snapshot / bước còn thiếu |
|---|---|---|
|001 |Pessimistic row locks, Cart/Order→FoodASC, no-wait0; ít migration hơn optimistic version, snapshot nhất quán hơn custom atomic SQL riêng |Main chưa locks/batch; Hoàng A thực hiện và chứng minh MySQL hint/rollback/409 |
|002 |ID page → nonpaginated left-fetch items → deterministic reorder → count cùng read-only transaction; không paginate collection join |B branch đã có methods/list assembly và tests; chưa main, raw evidence/rebase/merge pending |
|003 |Repository-local exceptions rồi service mapping, ArchUnit direction/cycle; giữ narrow scope thay refactor ports/models rộng |C branch có code/tests; main vẫn reverse imports; raw review/integrated gate pending |
|004 |Terminal denyAll, explicit roles/public không đổi; route mới fail-safe |Main vẫn authenticated fallback; Hoàng D test matrix/probe/Auth shared integration pending |

Chi tiết source/task/test/evidence ở [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md); diagrams tách rõ observed/planned ở [architecture diagrams](02_ARCHITECTURE_DIAGRAMS.md).

## Correctness và evaluation method

A kiểm serial outcomes/stock conservation/order-cart atomicity và no-wait typed409, C1≥45 overlapping rounds. B kiểm query≤4 và page/owner/items/total không đổi. C kiểm0 reverse/cycle và Auth error contract. D kiểm18/18 policies, unlisted3 roles 403/anonymous 401/counter 0. Official W1/W2/W3 trên≥3 valid Intel same-treatment runs mới so latency/query/resource trade-offs. [Acceptance ledger](../G6/03_ADR_ACCEPTANCE_MATRIX.md) giữ thresholds; current AFTER results đều PENDING/INCONCLUSIVE.

## Trade-offs và technical debt còn lại

Locks tăng contention/conflicts, không có idempotency/retry contract; phải đọc committed throughput và conflict rate cùng latency. Two-step fetch thêm queries/helpers và root multiplication theo item cardinality; memory/rows telemetry vẫn cần. Repository exceptions thêm mapping nhưng không biến toàn hệ thống thành hexagonal. DenyAll cần developer khai báo matcher/test khi thêm route; wildcard public Food/Auth path semantics giữ nguyên theo scope.

Deferred: concurrent cart edits/first-cart race, DTO/entity coupling/OrderService hotspot, full schema migration lifecycle, food search/index optimization, JWT rotation/revocation và deployment hardening khác. Không suy kết quả boundary nhỏ thành bảo đảm production security hoặc mọi interleaving.

## Finalization sau evidence — PENDING

Điền bốn merge SHAs, frozen application/JAR, G5 reports, G6 minimum PASS/NOT_MET, per-ADR criterion results, W1/W2 resource/latency/conflict/throughput comparisons, limitations và reviewer decision. G7-03 chờ G7-01/G7-02/G6-12; không kết luận “cải thiện đã đạt” tại snapshot này.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.

</details>
