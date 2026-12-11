<!-- G6-CURRENT-20261209 -->
## Workflow status and human checkpoint

**PUBLISHED_PENDING_WORKFLOW_RECONCILIATION — candidate evidence reconciliation, not accepted official task execution.** The primary task is not `REVIEW_READY` or `DONE`. Prerequisite review is `HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION`; actual Hoàng APPROVE decisions are recorded; owner workflow reconciliation remains pending. Huy has not accepted this primary deliverable.

[Prerequisite review and exact decision scope](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md). No historical exception is extended. No official tracker, production/test/harness, frozen artifact or raw evidence was edited. No new application test or benchmark was run. Candidate technical findings below can be promoted only after the mandatory gate is actually open.

# G6-12 — candidate correctness and ADR evaluation

Prepared at 2026-12-09T09:08:34.635046+00:00; primary Nguyễn Văn Huy Hoàng; Huy acceptance pending.

## Executive summary and evaluation scope

All 20 approved G3.2 criteria have evidence-backed **candidate technical PASS** conclusions, with nonblocking limits retained. These are prepared analytical results, not final acceptance: G6-10 is still IN_PROGRESS on a draft stacked PR and actual Hoàng approvals still require owner workflow reconciliation. G5-01/02 are already DONE. G6-11 is supporting input, not a prerequisite. No G7 deliverable is finalized.

The evaluation covers C1/C2/C4, transaction/rollback/NOWAIT, query/pagination, dependency boundaries and fail-closed authorization. It does not prove all schedules, all workloads or complete system security. [Exact 20-criterion matrix](03_ADR_ACCEPTANCE_MATRIX.md) is authoritative for this candidate's criterion mapping; [approved ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md) remain the normative thresholds.

## Source/artifact identity and evidence applicability

| Role | Identity |
|---|---|
| Observed local main / refreshed remote main | `3db2a574525613d8b4a2a9e37427e84c219e52d2` / `b24b03c95cdb27ee887c6a71b5ea692d54bbe576` |
| Historical integrated G5 tested source | `2e1d54b1daedc2babb0fef9b64d557f4df8852cb` |
| Frozen application source | `780193d86361833453c771c74174de83f9b55c0b` |
| Frozen JAR SHA-256 / size | `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` / 66,985,480 bytes |
| AFTER bundle manifest SHA-256 | `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11` |
| Benchmark repository/protocol SHA | `72a8addab67774dc2eba07e44765fe7a01f2cd20` / `510f6415b6af535ceec77213f0b0c7d5082123f7` |
| Reviewed publication heads | PR19 `627f677…`; PR20 `aedee49…`; PR21 `7f8571106825d72d71e02e975380afe538b12362` |

`src/main`, `src/test`, POM, Dockerfile, Compose, Maven wrapper and `.mvn` identities match historical G5, frozen source and current main. The PR21 source/test trees match those identities. This preserves G5 source/test-contract applicability; it is **not a new execution or independent remeasurement of the external frozen JAR**. JAR/bundle bytes remain externally preserved under owner build/copy/runtime records. The benchmark ZIPs contain manifests, not JAR bytes. Publication SHA, repository SHA and treatment SHA stay separate.

## Evidence inventory

| ID | Evidence | Applicability / integrity / limit |
|---|---|---|
| E1 | [Integrated G5 result](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md), XML/raw cases | 337/337 sealed hashes; 275 tests, architecture 7 / security 82 / query 8 are subsets, not additive campaigns; same source trees |
| E2 | [G5 C1 campaign](../Evidence/g5-20261206T082051Z-6df3d9/analysis/campaign-summary.json) |45 attempts / 45 eligible overlapping / 45 pass; 0 oversell, lost update or targeted 5xx; no historical-round substitution |
| E3 | [G5-02 API](../../phase2/evidence/G5-02/SUMMARY.md) |272 checks; 18 operations / 72 role combinations; actual prior approval, runtime-provenance limits retained |
| E4 | [G5-04 query](../../phase2/evidence/G5-04/result.json) |8 invocations; sizes 1/5/20/50 = 3 SELECT, 0 collection fetch; missing original targeted XML/environment retained; integrated XML separate |
| E5 | [G5-05 Docker/contract](../../phase2/evidence/G5-05/SUMMARY.md) |16 focused checks/OpenAPI/cleanup; cached-build/CRLF/owner-JAR limits retained |
| E6 | [G5-06 reconciliation](../Evidence/g506-final-20261207T193326Z/evidence-applicability.json) |17/17 sealed hashes; no new source fix; raw historical pending fields untouched |
| E7 | [Freeze](../../phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json) |M4 accepted by Huy exception; no invented Hoàng freeze approval/external artifact measurement |
| E8 | [Locked BEFORE](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json) |3 Intel ZIPs, 62 checksums each; source 510f641 / JAR f802904; 2 historical AMD excluded |
| E9 | [Offline reviewer JSON](../Evidence/g6-review-20261209/offline-review.json) |7 official archives plus smoke checked; 9 cross-group comparisons; 6 owner aggregate sections reconciled; independent stats/C4/digest attribution |
| E10 | [G6 prerequisite review](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md) |Technical recommendations and separately recorded actual Hoàng APPROVE decisions dated 2026-12-09 for nine prerequisite tasks (G6-01/02/03/04/05/06/07/09/10); each approval applies only to its specified task, reviewed SHA and evidence scope. Neither recommendations nor approval records establish formal workflow reconciliation or Huy acceptance of G6-12; exact heads and portability adaptation retained |
| E11 | [G6-08 candidate incident disposition](01_BENCHMARK_INCIDENT_PROCEDURE.md) |6 actual findings; no additional fix recommendation, unknown causes retained; gate pending |

E9 `g5_cases` lists the exact original paths for all 81 raw security case JSON files: 72 matrix, 4 unlisted, 3 invalid bearer and 2 public-infrastructure cases. The context-isolation invocation is covered in XML, giving 82 test invocations rather than 82 raw files. All four unlisted records have actual controller invocation count 0; matrix controller counters match allowed/denied outcomes. No historical `limitations` or pending wording inside sealed records is rewritten.

Owner inputs at immutable revision: [aggregate JSON](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-10/AFTER_AGGREGATE.json), [aggregate Markdown](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-10/AFTER_AGGREGATE.md), [quantitative report](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-11/BEFORE_AFTER_EVALUATION.md). No nonexistent current-main G6-10 path is used.

## Comparability and measurement method

The accepted repository comparator `b46b9e…` yields 9/9 matching BEFORE×AFTER Intel pairs. Hardware: Intel Xeon @ 2.20GHz, 4 logical cores / quota 4 / cpuset 0-3, memory cgroup 32,212,254,720 bytes; Ubuntu 24.04 / kernel 6.18.55+; runtime-image fingerprint 73b7688c…031c2ec. Java 21.0.13 / MySQL 8.4.13 / k6 v0.55.2 and binary/libaio/config/workload/dataset hashes match. MemTotal tolerance ≤ 1 MiB is the approved comparator exception; cgroup limit remains exact. Kaggle uses portable user-space processes, not an application Docker image deployment.

Locks: JVM Xms512m/Xmx768m/G1; Hikari 10/10; RR/MySQL locked config; standard dataset; warmup 60s, W1/W2 measurement 180s, cooldown 30s; W1 rates 10/5/5 RPS / page 20; W2 = 10 VUs; W3 = 15 rounds/scenario. Warmup is excluded. Smoke and AMD remain separate; only approved source/JAR treatment changes between groups. [Protocol](../../../benchmarks/phase2/kaggle/README.md) controls validity, including CPU/RSS, reset, cleanup, secret scan and sidecar policy.

Each run is one statistical unit. Percentiles are computed within each run, then median/min/max/populationCV are computed across 3 values. Δ=AFTER−BEFORE; Δ%=Δ/BEFORE×100; BEFORE 0 → N/A. Missing values stay null. No request pooling, run pairing or causal attribution from mere correlation.

## Correctness reconciliation

| Observation | BEFORE | AFTER / scope | Interpretation |
|---|---|---|---|
| Official C1 |0/45 raw violation |0/45;0 server-error |Regression/invariant observation; client barrier does not prove DB overlap |
| Targeted overlap C1 |Historical G2.3:6/15, different protocol |G5:45/45 eligible, 0 oversell/lost update/targeted 5xx |Detailed correctness proof; no cross-protocol percentage improvement |
| Official C2 |0/45 data; 1/45 server-error |0/45 data; 0/45 server-error; 1 order/cart |No duplicate stock consumption observed |
| Official C4 |37/45 raw and supplementary;0 server-error |0/45 raw and supplementary;0 server-error |37 fewer violations; 82.222 percentage-point drop; 100% relative observed reduction |
| Query captured sizes1/5/20/50 |4/8/23/53 |3/3/3/3 |All≤4; no per-order item SELECT |
| Architecture |1 top-level cycle / 2 reverse imports |Integrated 7 rules pass; 0 cycle/reverse dependency |Test/source-verified boundary change |
| Authorization |Authenticated fallback; expectedRED unlisted proof |72 matrix cases + boundary tests within 82 invocations; controller counter 0 |Application test proof, not load-derived security claim |

C1/C2 states were independently checked across 45 selected AFTER rounds/scenario: one committed order, quantities 7/2, stock 3/8, cart_items 1/0 respectively; client-visible loser non-5xx. NOWAIT source/SQL/typed 3572/rollback/no-store/no-retry evidence is [G5 NOWAIT verification](../Evidence/g5-20261206T082051Z-6df3d9/analysis/nowait-verification.json). Approved <1000ms contender / >3000ms holder is a staged repository/transactional adapter measurement; production-route checks complement it. It is not a benchmark/API SLO.

## ADR-001 — pessimistic locking

Problem: lost updates/oversell and same-cart/stock consistency. Decision: outer transaction and row locking with fail-fast conflict translation. G5 provides eligible overlap, atomicity/rollback/order/cart/stock and regression evidence; official C4/C2 provide 45-round coverage. Candidate A1–A5 PASS with scoped limits. Benefits: observed serial/committed-actor correctness and no targeted unexpected 5xx. Cost: checkout median p95/p99 increase and lower rate; Run3 excursion/variation retained. Residual risk: unobserved interleavings, missing exact W2 deadlock graph and unknown Run3 cause. This is correctness within tested scope, not proof locking lowers latency.

## ADR-002 — two-step fetching

Problem: captured SELECT N+3 and per-order item loading. Source uses ID-page, bulk left-fetch, explicit count and page-ID assembly. E4/independent integrated XML preserve pages, total, filter, stable createdAt DESC / id DESC, ownership and zero/multi-item DTOs. Candidate B1–B5 PASS after the concrete B5 attribution below. W1 order-list median p95/p99 improve 24.23%/23.62%, with 5 RPS and 0 errors/rejections/server errors. Benefits are query efficiency and measured latency under this workload; no universal throughput or lower-memory claim. Fetch-join rows examined can increase; large collections remain a risk.

### B5 — concrete SELECT/digest/time/rows attribution

For each run, subtract W1-before from W1-after performance_schema digest counters; exclude warmup/reset/other workload windows. Attribute only known order-page/count/item-or-bulk-fetch SELECTs using generated SQL plus repository/query-capture source proof. Digest text may be truncated (bulk-fetch text is 1024 characters); its hash is an attribution identifier, not SQL semantics by itself. No background traffic isolation stronger than the recorded protocol is claimed. Request denominator is that run's raw `order_list` count. Individual per-run values, full digest hashes and SQL snippets are in E9 `b5`.

BEFORE digests: `184b29…` page, `639f09…` count, `f4757c…` per-order items. AFTER: `33667e…` page IDs, `639f09…` count, `376ffb…` bulk fetch. The N+1 digest is absent in AFTER snapshots; absence is not converted into a measured zero time. Targeted E4 independently proves no per-order lazy query.

| Group/run | Requests | Page/count/items-or-fetch SELECT counts | Attributed SELECT/request | DB time total(ms) | Rows examined / sent |
|---|---:|---|---:|---:|---:|
| BEFORE g25-before-20261121T103301Z | 900 | 900 / 900 / 18000 | 22.000 | 7864.369 | 990000 / 54900 |
| BEFORE g25-before-20261121T145826Z | 901 | 901 / 901 / 18020 | 22.000 | 8190.079 | 991100 / 54961 |
| BEFORE g25-before-20261121T151926Z | 901 | 901 / 901 / 18020 | 22.000 | 7822.607 | 991100 / 54961 |
| AFTER g604-after-run1-20261208T145307Z | 901 | 901 / 901 / 901 | 3.000 | 5510.214 | 1874080 / 54961 |
| AFTER g605-after-run2-20261208T155303Z | 901 | 901 / 901 / 901 | 3.000 | 5314.117 | 1874080 / 54961 |
| AFTER g606-after-run3-20261208T164511Z | 900 | 900 / 900 / 900 | 3.000 | 4972.110 | 1008000 / 54900 |

The three attributed digests imply 22 SELECT/request BEFORE versus 3 AFTER for standard page 20. This is **not** the same instrumentation as targeted captured 23 → 3: the targeted harness includes additional captured statements; do not silently equate the counts. The report gives captured counts separately. BEFORE item SELECT alone: median 18,020 calls / 4,415.712ms / 72,080 rows examined / 36,040 rows sent. AFTER bulk fetch per run: 901/901/900 calls, 2,088.586/2,002.034/1,406.739ms, 955,060/955,060/90,000 rows examined and 36,040/36,040/36,000 rows sent. Query count drops while join scan work increases in the first two runs; do not claim every DB cost decreased or latency has one proven cause.

## ADR-003 — dependency boundaries

Problem: one service↔repository cycle/two reverse imports. Decision: repository-local exceptions and service translation plus default reverse-dependency/cycle rules. E1 architecture 7/7 and Auth regression, source cause-preservation and duplicate409/no-vendor-leakage evidence support candidate C1–C5 PASS. Reviewed G4-C diff `553e9fc…→245eed6…` touches only Auth repository/service/exception and owned tests, not OrderService/OrderRepository/Cart/Food/DTO/entity/schema. Benefits to modifiability/testability are qualitative and enforced by automated rules; no measured percentage or system-wide clean/hexagonal claim. No performance causality is assigned to this ADR.

## ADR-004 — default-deny authorization

Problem: authenticated unlisted-route fallback. Decision: terminal `.anyRequest().denyAll()` with existing explicit policy. Source and integrated E1 support candidate D1–D5 PASS: 18 operations including public ones × 4 caller classes = 72 matrix cases; unlisted CUSTOMER/EMPLOYEE/ADMIN 403, anonymous 401 and actual controller invocation 0; invalid bearer 401 / counter 0; context isolation; Auth/Food/Cart/Order/C gates and no-store/error contracts. [FailClosedAuthorizationTest](../../../src/test/java/org/example/FailClosedAuthorizationTest.java) spies production controllers and counts synthetic probe invocation. E1 raw D-UNLISTED/D-INVALID/UC records, not HTTP denial alone, prove non-invocation. G4-D diff `245eed6…→213db40…` changes only terminal security fallback and D-owned test setup/tests; no production endpoint/schema/JWT expansion. This is scoped security-modifiability evidence, not absolute security assurance.

## Verified quantitative results and trade-offs

| Workload / metric | BEFORE median [min,max]; CV | AFTER median [min,max]; CV | Δ | Δ% |
|---|---|---|---:|---:|
| w1 order_list latency_p50_ms | 17.974716 [16.734302,19.041165]; 5.261% | 13.908015 [13.569867,13.911782]; 1.162% | -4.066701 | -22.625% |
| w1 order_list latency_p95_ms | 27.032217 [25.027640,28.397822]; 5.161% | 20.482340 [20.004297,21.019140]; 2.022% | -6.549877 | -24.230% |
| w1 order_list latency_p99_ms | 33.971056 [32.125794,35.181936]; 3.722% | 25.948725 [25.608032,31.325427]; 9.478% | -8.022331 | -23.615% |
| w1 order_list request_rate_rps | 5.004304 [4.999107,5.005066]; 0.053% | 5.004373 [4.999430,5.005045]; 0.050% | 0.000069 | 0.001% |
| w2 checkout latency_p50_ms | 25.485393 [21.061458,28.235249]; 11.855% | 27.729639 [24.367398,35.630047]; 16.143% | 2.244246 | 8.806% |
| w2 checkout latency_p95_ms | 47.809504 [41.995575,51.515739]; 8.318% | 50.716280 [50.296830,68.684980]; 15.152% | 2.906776 | 6.080% |
| w2 checkout latency_p99_ms | 69.857877 [60.579221,73.407351]; 7.960% | 75.607633 [71.739628,99.404130]; 14.871% | 5.749756 | 8.231% |
| w2 checkout request_rate_rps | 95.677486 [86.658309,114.841522]; 11.863% | 88.569242 [66.753050,98.610450]; 15.711% | -7.108244 | -7.429% |

Checkout median p95/p99 remain ≤52.591/76.844ms; server errors 0. W1 median p95/p99 remain ≤28.384/35.670ms and meet improvement thresholds 24.329/30.574ms. Guard scope is **group median**, not every individual run or productSLO. AFTER W2 cart-add 409 counts 8/5/11 versus BEFORE 10/15/4; no stability improvement is inferred from only 3 sessions. Total 24 AFTER conflicts is an inventory count, not a pooled error-rate statistic. C4 relative observed reduction 100% differs from 82.222 percentage points; C1 official 0 → 0 has Δ% = N/A.

## Incident impact and limitations

E11 retains AMD exclusion, expected 409/deadlocks, Run3 latency, raw C4 false-positive interpretation, I/O missingness and workflow gaps. Existing reset/post-workload CONSISTENT does not constitute per-request W2 transaction tracing. Unknown deadlock graph / Run3 cause remains unknown; no artificial patch, new benchmark or weakened guard is warranted. CPU/RSS and whole-lifecycle GC are descriptive, not causal proof. ExternalJARattestation, originalG5targeted XML/runtimeprovenance limits, truncatedSQLdigest text and minimum-only 3 runs are explicit.

## Overall technical recommendation and reviewer acceptance checklist

Candidate four-ADR technical recommendation: **RECOMMEND_APPROVAL_WITH_RETAINED_LIMITATIONS**, conditional on actual prerequisite closure and Huy review. All 20 candidate criterion results are in the matrix; no criterion is accepted merely from a plan. This document does not execute G6-10/11/13 or finalize G7.

- [x] Same-source applicability, available archive integrity and comparator checked.
- [x] All 20 approved criteria mapped; B5 has measured count/time/rows attribution.
- [x] Per-run statistics and C4 outcomes independently reconciled; no pooling.
- [x] Source/test/qualitative claims separated from measured metrics and unknown hypotheses.
- [x] Nine actual Hoàng APPROVE decisions recorded on 2026-12-09; see [decision record](../Evidence/g6-review-20261209/human-approvals.json).
- [ ] Huy reconciles G6-10 formal workflow/publication.
- [ ] Huy reviews G6-08 disposition and G6-12 candidate findings/limitations.
- [ ] Authorized publication/integration and final task acceptance recorded.


## Actual approval checkpoint — 2026-12-09

Nguyễn Văn Huy Hoàng explicitly approved all nine prerequisite scopes at S19/S20/S21; [decision record](../Evidence/g6-review-20261209/human-approvals.json) contains full SHAs, exact task titles/criteria, retained findings and the actual recording date. No reapproval is requested for these unchanged scopes, and no GitHub APPROVED event is invented. This package publishes the approvals; actual remote verification is recorded in the PR receipt. The owner tracker/integration is not changed here. Status: **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**; Huy primary acceptance remains pending. PR22 is now merged into main; PR21 remains draft with an ancestry-only head update and identical reviewed tree.


## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.

<details>
<summary>Historical snapshots preserved verbatim</summary>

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

</details>
