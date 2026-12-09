# Architecture improvement report — current G7-01 deliverable

**REVIEW_READY for G7-01**, prepared 2026-12-09T11:00:09.246270+00:00; reviewer Bùi Công Huy. This completes the architecture-report deliverable against the available evidence, with pending G6 outcomes explicitly labelled. G7-01's direct prerequisites are the four G4 merges, all DONE. It does not wait for an invented G6-13 dependency. **G7-03 final workflow remains blocked** by G7-01/G7-02 acceptance and G6-12; no final architecture acceptance or G7 task DONE is claimed.

## Scope and source/artifact provenance

ByteMe is a Java21/Spring Boot3.5.16 single deployable with REST JSON, MySQL/InnoDB and existing JWT/RBAC. The frozen source is `780193d86361833453c771c74174de83f9b55c0b`, source tree `2f000eb414c4c45ebfb005a3cccbec3402535811`, test tree `167368709a9d6fe477ff49284044a46ac8fc46b6`. External frozen JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` is an owner build/copy/runtime attestation, not remeasured bytes here. Historical G5 source `2e1d54b…` has the same relevant source/test/build identities. [Freeze](../../phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json), [current diagrams](02_ARCHITECTURE_DIAGRAMS.md), [criterion/source RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md).

The application uses layered controller/service/repository packages, retained DTO/entity coupling, Spring-managed transactions and two production security chains. Auth/Food/Cart/Order are use-case areas, not independent services. Compose builds an application image and MySQL container; official Kaggle benchmark runs the preserved JAR and portable MySQL/k6 in user space. These arrangements are not interchangeable artifact attestations. No broker, payment service, external identity provider, distributed transaction or schema redesign was introduced.

## Problems, decisions and implemented locations

| ADR | Original problem | Frozen implementation | Evidence-backed effect | Cost / remaining risk |
|---|---|---|---|---|
| ADR-001 | Stale stock/cart/order mutation and lost admin updates | `OrderService.create/cancel`, locked Cart/Order access, `FoodService.reserveStocks/lockFoods/updateFood`; pessimistic NOWAIT, ascending Food IDs, one outer transaction | G5 overlap45 eligible with0targetedviolations; officialC4 37/45→0/45, C2no duplicate consumption/5xx | Checkout median latency increases, rate falls; W2deadlocks/conflicts retained; finite schedules and unknown Run3cause |
| ADR-002 | N+1 lazy item SELECTs; captured4/8/23/53 | `OrderRepository.findPageIds/findWithItemsByIdIn/countMatching`; `OrderService.list/assemblePageContent` | Captured3/3/3/3; page/filter/owner/DTO tests; measured W1order-list p95/p99 decrease | Extra assembly logic; collection result multiplication; examined join rows increase in two runs |
| ADR-003 | Two service exception imports in Auth adapter; top-level cycle | Repository-local exceptions, Register/Login translation with causes, two default architecture rules |0repository→service violations,0top-level cycle; Auth contracts/regression preserved | Qualitative maintainability/testability benefit; DTO/entity coupling remains; no productivity percentage |
| ADR-004 | Authenticated fallback allowed an unmatched registered route | `SecurityConfiguration.protectedApi` terminaldenyAll, original explicit matchers; registered probe/counters |72role combinations and four unlisted counters0;82security invocations with context isolation | Matcher maintenance for every new route; scoped test proof is not total security assurance |

The [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md) contains all20exact approved criteria and source/test mappings. [Frozen OrderService](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/OrderService.java), [Auth adapter](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/repository/MySqlAccountRepository.java), [security configuration](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/config/SecurityConfiguration.java). Repository wrappers create Spring Data pagination objects; services keep that library boundary intact. Spring transactional interception manages commit/rollback, not explicit SQL in services.

## Integrated verification and limits

[G5 execution](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md) records275/275 historical tests,21suites,0failures/errors/skips, plus45eligibleC1rounds within that run. Architecture7/security82/query8 are subsets, not extra campaigns. NOWAIT SQL/typed3572/conflict/rollback proof has its approved staged repository/adapter scope and production-route complement; its timer is not an API SLO. G5-02 adds live API observations; live denial does not replace registered controller-counter proof. G5-04 retains missing original targetedXML/environment limits. No test or benchmark was rerun to prepare this report.

## G6 quantitative observations and technical acceptance state

| Metric | BEFORE | AFTER | Interpretation |
|---|---:|---:|---|
| Official C4 violations |37/45 |0/45 |82.222percentage-point reduction;100%relative observed reduction; raw/supplementary both retained |
| Official C1 violations |0/45 |0/45 |Regression observation only; do not compare targeted6/15against official0/45 |
| Targeted G5 C1 |Different protocol |45eligible/0targetedviolations |Detailed overlap/invariant proof; finite schedules |
| Official C2 data/server-error rounds |0/45 and1/45 |0/45 and0/45 |At most one order/stock consumption per recorded fixture |
| Order-list medianp95/p99 |27.032/33.971ms |20.482/25.949ms |−24.230%/−23.615%; meets guard and≥10%improvement condition |
| Checkout medianp95/p99 |47.810/69.858ms |50.716/75.608ms |+6.080%/+8.231%; within52.591/76.844ms group guard |
| Checkout median rate |95.677RPS |88.569RPS |About−7.43%; retain cost of correctness and variability |
| Targeted captured SELECT1/5/20/50 |4/8/23/53 |3/3/3/3 |Budget≤4; independent of official digest instrumentation |

Sources: [owner quantitative report](https://github.com/BuiHuy16/ByteMe-phase2/blob/eaaa8145de6c0ffc6a22462b0d62679c5542e9aa/docs/phase2/evidence/G6-11/BEFORE_AFTER_EVALUATION.md), [published correctness report](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/02_CORRECTNESS_EVALUATION.md), [reviewer evidence](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/Evidence/g6-review-20261209/offline-review.json). Three independent Intel runs per treatment, matching locks; AMD and smoke excluded. Percentiles are per-run then summarized, not pooled. Official page20 digest attribution22→3SELECT/request is not the targeted captured23→3 measurement. B5 statement time/rows are explicit in the correctness report, including join-scan growth.

All four ADRs have **5/5 candidate technical PASS,20/20total**, pending Huy G6-12 acceptance and owner workflow reconciliation. This report states measured/test/source observations without calling those candidate outcomes officially accepted. G6-13 final owner publication is not yet available; no artifact or signature is invented. G6-03 remains IN_PROGRESS and G6-10 remains unreconciled. [Actual nine predecessor approvals](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/Evidence/g6-review-20261209/human-approvals.json) are not approval of G6-11 or Huy acceptance of G6-08/12.

## Incident dispositions and quality conclusions

[G6-08 register](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) recommends NO_ADDITIONAL_CODE_FIX_REQUIRED, pending Huy. AMD incompatibility was handled by an Intel replacement. Cart-add409/deadlock counts8/5/11 remain; exact graph and Run3cause are unknown. Run3 remains valid despite68.685/99.404ms checkout p95/p99. C4 smoke/AMD false positives require actor/DB interpretation and do not rewrite raw labels. Missing process I/O remainsnull with sidecars. The known smoke-validator CRLF/Windows-path assumptions are reproduction limitations.

Correctness/security conclusions are scoped to actual fixtures and tests; reliability here means observed invariants/error behavior, not an uptime or availability SLO. Performance shows a read-path improvement and a write-path cost; no bottleneck causality is proven. Maintainability/modifiability/testability benefits are qualitative structural/guard improvements. [Quality preparation](04_QUALITY_ATTRIBUTE_ASSESSMENT.md) keeps G7-05 finalization separate from this architecture-report review.

## G7-01 technical acceptance checklist

- [x] FourG4merge prerequisites DONE; implementation matches frozen source and four approved ADRs.
- [x] Rationale, actual architecture/source, correctness, performance, costs and remaining risks included.
- [x] Architecture/security gates and available G6 evidence/limitations included; candidate acceptance remains labelled.
- [x] Source/artifact/publication identities are separate; known/future slots are explicit.
- [ ] Huy reviews this report and records actual decision; publication authorization and official DONE are separate.
- [ ] G7-03 later finalizes under its own G7-01/G7-02/G6-12 dependencies; no claim it ran here.

<details>
<summary>Previous preparation snapshots — preserved verbatim</summary>

# Architecture Improvement Report — G7-01 permitted pre-draft

Updated 2026-12-06T16:44:59.450801+00:00. Owner Nguyễn Văn Huy Hoàng; reviewer Bùi Công Huy. **PERMITTED_PRE_DRAFT_COMPLETE / FINAL_G6_INPUTS_PENDING**. Four G4 merge dependencies are DONE. This is the most complete report supported by current integrated source and existing actual evidence; it is not G7-03 finalization, human acceptance or benchmark PASS.

## Project context and evidence boundary

ByteMe is a single-restaurant layered Java21/Spring Boot3.5.16 backend, MySQL8.4/InnoDB and JWT RS256, with18 operations and CUSTOMER/EMPLOYEE/ADMIN roles. Approved changes target competing stock/cart/order writes, N+1 order listing, reverse repository dependency and permissive unmatched-route fallback. No broker/distributed system/schema redesign was introduced.

[Official G7-01 requirement](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/TASK_TRACKER.md): draft rationale/implementation/correctness before/during G6; final report must match four merged ADRs and incorporate architecture/security gates and complete G6 evidence/limitations. [Approved ADRs/G3.2](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/03_ARCHITECTURE_DECISIONS.md), [Git workflow](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/GIT_WORKFLOW.md). Current integrated main **2e1d54b1daedc2babb0fef9b64d557f4df8852cb**, production subtree2f000eb414c4c45ebfb005a3cccbec3402535811/test subtree167368709a9d6fe477ff49284044a46ac8fc46b6. A PR6/c63ece3→B PR7/553e9fc→C PR8/245eed6→D PR9/213db40; PR10 reconciles G4 acceptance. Local root553e9fc is stale/dirty, not the current architecture snapshot.

Evidence strength is stated explicitly: approved decision≠implementation acceptance; actual local integrated verification≠human acceptance/freeze; query-count reduction≠measured response-time improvement. All current runtime numbers below come from [actual integrated G5 package](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md), not a new execution or a sum of older snapshots. G5-01/03/06 are REVIEW_READY, not official DONE. G5-02/04 technical reviews now recommend approval, with human decision pending.

## Baseline problems and structural before/after

| Concern | Before source/evidence | Integrated approved implementation |
|---|---|---|
| Concurrent checkout/admin/order writes | Ordinary entity read/check/modify could use stale state; transaction rollback alone did not serialize actors; G2.3 C1 oversell6/15, C4 lost-update12/15 | PESSIMISTIC_WRITE+hint0; checkoutCart→Food IDs ASC, cancelOrder→Food IDs ASC; adminFood locks; one outer transaction |
| Order page item loading | Lazy DTO mapping amplified SELECT4/8/23/53 at sizes1/5/20/50 | IDs paginated, nonpaginated left-fetch items, explicit filtered count, validate/reorder then DTO |
| Auth dependency graph | MySqlAccountRepository imported two service exceptions; one top-level cycle service↔repository | Repository-local exceptions, service mapping with cause preservation, executable reverse/cycle rules |
| Authorization default | Explicit existing18 policies plus terminal authenticated(), allowing a newly registered unmatched route for any valid role | Same explicit policies then denyAll(); test-only registered probe proves denied controller invocation0 |

Current architecture flow is controller→service use cases/transactions→repository interfaces/adapters→MySQL. Services map repository errors to outward service contracts; repository does not import service/controller. Config/platform enforce existing JWT/RBAC. DTO/entity coupling remains deliberately in scope of the existing layered model, not claimed to be fully hexagonal. [Source OrderService](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/main/java/org/example/service/OrderService.java), [FoodService](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/main/java/org/example/service/FoodService.java), [repositories](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/main/java/org/example/repository/OrderRepository.java), [SecurityConfiguration](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/main/java/org/example/config/SecurityConfiguration.java).

## ADR-001 — locking, atomicity and conflict behavior

Checkout validates request, locks Cart before materializing items, locks distinct Food rows ascending, validates all quantities/availability/stock before any managed mutation, snapshots name/price, saves Order/items and clears cart in the same outer transaction. Cancellation locks Order before transition and aggregates quantities overflow-safely before one batch release. Admin update/delete use the same Food locking protocol. Isolation stays DEFAULT/MySQL REPEATABLE READ; no SERIALIZABLE, version column, native fallback or server retry introduced.

Repository PESSIMISTIC_WRITE with jakarta.persistence.lock.timeout=0 generates actual FOR UPDATE NOWAIT. Contention propagates through Hibernate/Spring to409 CONCURRENT_UPDATE/no-store, with rollback and no vendor-message leak or Retry-After. Insufficient stock/unavailable food retain their existing409 business codes. Sequential request after a cleared cart remains400 EMPTY_CART; it is not reclassified as a concurrency defect.

| Current actual proof | Observation / scope |
|---|---|
| C1 repeated campaign |45 attempts/45 eligible/45 pass,0 failed/ineligible/infra/harness/inconclusive; actual distinct transaction connections and holder-lock→contender SQL→rollback→holder commit; initial10/two carts7→one201/one409, stock3/order1/quantity7/winner0/loser7 |
| C2 | Same cart quantity2, exactly one order/consumption, stock8/cart empty; overlapping loser409, post-commit request400 EMPTY_CART |
| C4 | Initial10/admin assignment20/checkout3; observed admin200/checkout409, stock20/order0/cart3. Both-success17/20 remain approved allowable serial outcomes, not both claimed observed in this schedule |
| Atomicity/related paths | Later-food rejection and post-save clear fault restore DB state; reversed multi-Food stock3/7, cancellation restores stock once; six production mutation-route held-lock conflicts rollback; batch/overflow/transition tests pass |
| NOWAIT Cart/Food/Order | Contender4.190973/3.515596/3.015754ms; holder3200.632819/3200.164055/3200.203819ms; actual SQL/vendor3572/typed cause, independent connections, marker rollback,409/no-store, lock reuse |

[Campaign](../Evidence/g5-20261206T082051Z-6df3d9/analysis/campaign-summary.json), [45 per-round records](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rounds/), [DB assertions](../Evidence/g5-20261206T082051Z-6df3d9/analysis/database-invariants.json), [NOWAIT](../Evidence/g5-20261206T082051Z-6df3d9/analysis/nowait-verification.json), [test source](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/test/java/org/example/OrderConcurrencyIntegrationTest.java). Huy approved budget<1000ms contender/>3000ms holder at warm repository-call boundary and staged real-repository/test-adapter proof plus production-route coverage. This timer is not an API latency SLO. Exact physical unlock time/database transaction IDs are NOT_AVAILABLE; connection-bound callbacks/latches/SQL ordering establish the required overlap without fake precision.

Trade-off: short exclusive locks provide serial business outcomes but visible409 rejection and potential hot-row contention. Sorted application lock order reduces risk, not a proof physical deadlocks cannot occur. Finite deterministic45 rounds do not prove all interleavings, distributed coordination, concurrent CartCRUD or first-cart creation; those remain out of approved scope.

## ADR-002 — bounded fetching and unchanged contract

OrderRepository.findPageIds applies filters/owner/status/type and createdAt DESC,id DESC with pagination. findWithItemsByIdIn uses nonpaginated DISTINCT LEFT JOIN FETCH; countMatching uses the same filter. OrderService.list in one read-only transaction validates ID set, restores page order and maps DTOs; empty pages skip fetch. PageRequest remains repository-local, preserving the approved business-layer dependency rule (historical B-R01 fixed).

Current actual query measurements at sizes1/5/20/50 are **3 application SELECT,3 captured statements,0 collection fetch**. Eight integration invocations cover ID query/count, zero/multi-item roots, owner/status/type scopes, tie ordering, adjacent pages/total, DTO snapshots/item order and query shape. [Current query evidence](../Evidence/g5-20261206T082051Z-6df3d9/analysis/query-counts.json), [raw XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.OrderQueryCountIntegrationTest.xml), [G5-04 technical review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md).

This establishes bounded round trips in the tested scope. It does not establish lower W1 latency, CPU/RAM/GC improvement or production performance. Trade-off: extra ID assembly logic and result-set multiplication by item count; validate/reorder guards make mismatched roots explicit.

## ADR-003 — dependency boundaries and exception semantics

Repository exceptions AccountRepositoryException/DuplicateAccountRecordException retain cause and no service/controller/HTTP dependency. MySqlAccountRepository preserves existing duplicate detection/entity behavior and emits repository contracts. RegisterService/LoginService alone map those failures to existing service exceptions; validation/hash/credential semantics remain unchanged. Auth duplicate remains409 ACCOUNT_CONFLICT/no-store, general persistence failure remains generic500 without vendor details.

Current ArchitectureTest **7/7**, including0 repository→service dependencies and0 top-level package cycles; AuthIntegration **8/8** plus repository/service/web mapping tests pass on integrated source. [Architecture XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.ArchitectureTest.xml), [Auth XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.AuthIntegrationTest.xml), [mapping test](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/src/test/java/org/example/service/AuthServiceExceptionMappingTest.java).

Trade-off: two local exception types and mapping boilerplate for a narrow coupling fix. No maintenance-time/productivity measurement was performed. Existing broader DTO/entity/layer coupling is not claimed solved.

## ADR-004 — fail-closed authorization and test isolation

Protected chain preserves explicit Auth/Food/Cart/Order/health/docs policies and ends denyAll for unmatched requests. Independent roles are unchanged; notably CUSTOMER+EMPLOYEE can read/list orders with customer owner scope, ADMIN has no implicit role inheritance. Test-only Auth scope fixture chain is confined to its two exact synthetic routes and does not leak into the boundary test context.

Current **82 security invocations** =72 operation/caller matrix +4 registered-unlisted callers +3 invalid bearer +2 infrastructure +1 production-chain context-isolation. Denied controller invocation0; anonymous401/Bearer, wrong-role or valid-unlisted403, no-store/error body, public bearer nuances preserved. Real filter/controller policy tests use mocked decoder/services; real AuthIntegration keys/MySQL provide complementary persistence coverage, not a vulnerability-free system claim. [Security audit](../Evidence/g5-20261206T082051Z-6df3d9/analysis/security-boundary.json), [raw D XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.FailClosedAuthorizationTest.xml).

Published Huy G5-02 adds actual live HTTP272 assertions, including72 role combinations/4 unlisted denials/cleanup, at owner-declared same backend source. [Technical review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) records provenance limits: live403 alone does not prove a handler was registered; the integrated D test supplies registration/counter proof. Build/image attestation still belongs to pending G5-05/07. Trade-off: explicit matcher maintenance for every new legitimate route and careful separation of test-only policies.

## Combined regression, traceability and defect disposition

One actual clean integrated full wrapper verify ran08:23:17.988529Z–08:25:45.846993Z on06/12: **21 classes/140 methods/275 invocations,0 failures/errors/skips**, exit0. Environment JDK21.0.12.1/Maven3.9.11/Docker29.1.3/MySQL8.4.13; all six suite DB containers were isolated and self-cleaned. [Exact command/source/exit](../Evidence/g5-20261206T082051Z-6df3d9/reports/run.json), [inventory](../Evidence/g5-20261206T082051Z-6df3d9/analysis/full-regression.json), [RTM26 current G5 mappings](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json), [manifest337](../Evidence/g5-20261206T082051Z-6df3d9/SHA256SUMS).

G5-06 actual defect register has no scoped blocker; **NO_FIX_NEEDED** references this run/campaign/source. No source or test change was manufactured to close the task; no focused rerun needed. Huy review/publication and independent G5-05 remain pending. Historical CP2/C193/CP45/D82/old45 are useful context but are neither added to275 nor reused as this campaign. Existing broader69-task RTM remains a pre-final artifact; current source/evidence mapping here is preparation, not premature G7-02 final acceptance.

## Performance evaluation — pending official AFTER inputs

Verified locked [BEFORE Intel baseline](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md): three valid Intel runs02/04/05, reference application510f641/JARf802904…, locked configuration/workload/dataset and Java21.0.13. AMD runs remain separate. G2.3 targeted C1/C4 and official BEFORE protocols differ; no pooled denominator or100% improvement claim.

| Pending input / task | Required artifact and owner | Current conclusion |
|---|---|---|
| G5-05/07, Huy | Actual Docker/build/contract report; all G5 human decisions; approved frozen full SHA/JAR/build/config manifest | Not received; no freeze inferred from main/test PASS |
| G6-01/02/03, Huy with Hoàng review | AFTER bundle, comparable Intel hardware/runtime/binary/config/workload/dataset manifests, comparator and smoke/reset/telemetry/cleanup | Pending, no official AFTER samples here |
| G6-04…10, Huy | Every attempt retained/classified; final08/12 minimum PASS iff≥3 valid comparable same-treatment Intel, otherwise actual NOT_MET shortfall artifact | Final decision not issued; do not pre-fill NOT_MET now |
| G6-11/12/13, Huy/Hoàng | Per-run metrics/aggregation or limited report, criterion-level evaluation and actual review | Response-time/resources/throughput acceptance INCONCLUSIVE until applicable evidence |

Use median of per-run percentiles and min/max/CV; no request-sample pooling, mixed CPU/SHA/JAR or cherry-picking. Preserve exact approved criteria: W1 order-list p95≤28.384ms/p99≤35.670ms and separate response-time-improvement gate p95≤24.329 OR p99≤30.574; W2 checkout p95≤52.591ms/p99≤76.844ms; official C2/C4 three×15 rounds criteria remain G6 requirements. No AFTER value/percentage is supplied. Local NOWAIT budget is not a benchmark substitute. A real final NOT_MET still requires honest limited reports and delivery, not fabricated performance or abandoned G7.

## Limitations, risks and lessons learned

Current correctness/query/boundary/security statements are scoped to identified tests, source and schedules. Remaining risks: missing G5 publication/human review, freeze/AFTER comparability and constrained08/12 delivery/09/12 submission; no approved deadline change. No new broad refactor/security/schema/CI changes authorized.

Lessons grounded in recorded work: annotations need real DB proof; rollback and validate-all-before-mutate are complementary; query reduction and latency are distinct; registered handler/counter proof avoids false security confidence; source/protocol identity and immutable failure retention matter more than summed test counts; stale personal prose must not reopen accepted G4 work or invent new approval gates.

## Finalization checklist — not yet executed

- [ ] Huy actual G5 review/acceptance and authorized publication; G5-05 complete, actual G5-07 freeze/source/JAR.
- [ ] Applicable G6 data or actual final shortfall/minimum record; finish G6-12 and Huy quantitative report.
- [ ] Final source/diagrams/RTM/quality conclusions reconciled through their own prerequisites; accepted limitations explicit.
- [ ] Actual Huy review of this report; G7-03 finalization record, no agent signature.

Independent G7-01 pre-draft work is complete on available inputs; final task remains partial externally gated. No official tracker/ADR changed.

<details>
<summary>Historical pre-draft before independent completion06/12/2026 — superseded current-state claims</summary>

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

</details>

</details>
