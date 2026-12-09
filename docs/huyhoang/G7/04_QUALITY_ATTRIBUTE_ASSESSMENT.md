# Quality-attribute evidence preparation — G7-05

**PREPARATION_ONLY / BLOCKED_EXTERNAL** for final G7-05 execution. Official direct dependencies G7-03 and G7-04 are not complete. Prepared 2026-12-09T11:00:09.246270+00:00; no final quality acceptance is asserted and no Huy experimental report is created here.

| Attribute | Available actual evidence | Bounded conclusion / trade-off |
|---|---|---|
| Correctness |G5overlap45, atomicity/rollback, officialC2/C4, candidateADR001 |No observed target invariant violation in selected AFTER scope; not all schedules |
| Reliability |0targetedunexpected5xx and0officialAFTERW3server-error rounds |Observed error handling/invariants, not measured uptime, availability or failure-recoverySLO |
| Security |72matrixcases,4registeredunlistedcounter0,invalidbearer/context checks |Default-deny policy preservation in tested scope, not complete vulnerability assurance |
| Performance |Order-listp95/p99−24.23%/−23.62%; checkout+6.08%/+8.23%, rate−7.43% |Read-path benefit and write cost; median guard passes; Run3variance/409remain; no causal bottleneck claim |
| Maintainability |0reverse dependency/top-levelcycle; repository-local exception contracts |Qualitative narrower coupling with executable guards; no maintenance-time percentage |
| Modifiability |Explicit authorization matchers plus terminaldenyAll and regression guards |New legitimate routes require matcher maintenance; fail-closed addition risk is bounded, no measured delivery-speed claim |
| Testability |Actualcontrollercounters,overlapobservers,ArchUnit/query tests |Executable focused guards with stated mocks/fixtures/provenance; not exhaustive behavior proof |

Frozen source780193d/JAR75cb655 and candidate20/20criteria remain as documented in [report](01_ARCHITECTURE_IMPROVEMENT_REPORT.md), [matrix](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md) and [incident register](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/01_BENCHMARK_INCIDENT_PROCEDURE.md). Final G7-05 must incorporate the actual accepted G7-03/G7-04 outputs and Huy decisions; these prepared observations do not bypass those dependencies.

<details>
<summary>Previous preparation snapshots — preserved verbatim</summary>

# Quality attributes — evidence và giới hạn kết luận

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Đánh giá consistency/security/performance/maintainability/modifiability/testability

**Phạm vi / Task IDs:** No unmeasuredimprovementclaims · G7-05; G6-12.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Current assessment

| Attribute | Evidence-based conclusion | Limitation / remaining criterion |
|---|---|---|
| Data consistency | Local A 164/campaign45eligible PASS, actual Cart/Food/Order locks, validate-all/rollback/cancel/real 409; A already main | Finite/deterministic old source, main shared B changes/newC/D not official G5; CartCRUD/firstCartdeferred |
| Security | D79 actual chain/counter proof preserves 18 policy, registeredunmatched3roles403/an on 401; D05 patch CD 187 compatibility | D not main; mockdecoderbusinessboundary, context isolation/body/infrafinalcoverage and integrated C/Auth gate pending; notvulnerability-freeclaim |
| Performance | Queryplan/two-stepquerybudgetmechanism supportedhistorically/recorded B08; B-R01 static fixed | No frozen comparable AFTER group; latency/throughput/CPU/RAM/GC/improvement INCONCLUSIVE. NOWAIT local elapsed not benchmark |
| Maintainability | Static service PageRequest dependencyremovedunchangedArchrule; C narrow reverse exception cleanup/Arch7snapshotpass | C not integrated; mainpre-C cycle known; no measured maintenance time/change-coststudy |
| Modifiability | Executablecycle/direction gate and registered new route fail closed guard makepolicyregressiondetectable | Guard verified on snapshots, no measureddevelopmentproductivitygain; explicitmatchermaintenancecost |
| Testability | Test-onlyobserverrecordsrealoverlap/transactions withoutproductionhooks; actual chains/probes/body cases archived | Observer/proxy initial defects retained/corrected; instrumentationvalidity/source/JVM mustrecheckeachproof; no claim all interleavings |

## Evaluation discipline

Trace each claim→approvedQAS/task→source/test→raw hash/applicable run→result scope→actual review. Test count/doccount/annotationpresence alone không chất lượngmetric. Querycountimprovementcanbedistinctfromresponse-time claim; exactADR002W1guardsand10%claim threshold remain unchanged. Fast409mayreduceapparentlatencywhilecommittedthroughputdrops; needconflictrate/successful throughput/resources before performance conclusion.

## Closure

G7-05dependsG7-03 and Huy G7-04. Need actual integrated G5/freeze/G6 criterion results or limited evidence, Huyexperimentreport/raw metrics/comparability/minimum decision, then final pass/fail/inconclusive per criterion. IfminimumNOT_MET, documentperformance INCONCLUSIVE andknownobservationswithoutinventingimprovement. Currentanalysiscompletewithinavailableevidence; final acceptance external. [ADRmatrix](../G6/03_ADR_ACCEPTANCE_MATRIX.md), [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md).


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Quality attributes — assessment có giới hạn

## Evidence-based provisional findings

|Attribute|Observed result|Limit / final conclusion|
|---|---|---|
|Consistency|A full164PASS;45actual-overlapC1 rounds0violations/5xx;C2/C4,rollback,cancelrelease testsPASS|LOCAL_VERIFIED deterministicscope; integrated/official protocol pending|
|Performance|BatchFoodlocking query recorded; NOWAIT fail-fast measured|No official AFTER latency/throughput/conflict-rate results;INCONCLUSIVE|
|Security|D79casesPASS;unlistedallrolesdenied/counter0;real JWT Authregression passes inCD|LOCAL_VERIFIED boundary; Dsharedfixture/integration pending; not vulnerability-free claim|
|Maintainability|Business layer uses repository methods,not persistence imports;AexistingArchUnit5PASS,CD7PASS|BPageRequest conflict remains; no measured change-cost/whole-system integrated claim|
|Modifiability|Test-only new registeredroute failsclosed without matcher;explicit policy remains inspectable|Guard behavior verified; no measured feature-development time improvement|

Evidence and patch identities: [completion](../Evidence/deferred-20261201T103453Z/completion-final.json),[campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Review/freeze/benchmark remain pending; no PASS for unmeasured performancecriterion.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-05; G6-12. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Phương pháp

Mỗi kết luận cần requirement/QAS→ADR→test/evidence; không dùng số file tài liệu hay presence annotation làm proof chất lượng. G7-05 chờ G7-03 và Huy G7-04; hiện chỉ assessment methodology/pre-draft.

| Attribute | Baseline và tactic | Response measure / evidence | Snapshot conclusion |
|---|---|---|---|
|Consistency |AF-01/02/04; ADR001 locks/atomic boundary |C1≥45 overlap0 violations, C2/C4 official0/45, no5xx, rollback/final DB |PENDING implementation/runtime |
|Performance |AF-03; ADR002 bounded round trips; ADR001 contention budget |SELECT≤4,size1/5/20/50; W1/W2 median guards; CPU/RSS/GC/DB; successful throughput/conflict |INCONCLUSIVE, AFTER minimum absent |
|Maintainability |AF-07; ADR003 removes reverse exceptions dependency |0 repository→service,0 cycles; default ArchUnit gate, Auth preserved |C branch OBSERVED; integrated result PENDING |
|Security |AF-10; ADR004 fail-safe defaults |18 policies preserved;unlisted3 roles 403,anonymous 401,counter 0;401/403 headers/error |PENDING; không claim tổng thể vulnerability-free |
|Modifiability |ADR003 executable boundary + ADR004 new-route guard |Synthetic change route được deny trước controller; cycles/reverse deps rejected by gate |PENDING runtime/static test results; không có measured change-cost study |

## Phân biệt kết luận

Query efficiency có thể được xác nhận khi SQL counts đủ, kể cả endpoint latency không giảm10%; response-time improvement phải đạt threshold riêng ADR002. Fail-closed mặc định giảm exposure khi thêm route quên matcher, không giải quyết token revocation/role-change lifecycle. Cycle0 chỉ chứng minh direction trong graph được import, không chứng minh toàn kiến trúc tối ưu hoặc thời gian sửa feature giảm.

Nếu AFTER minimum NOT_MET, performance INCONCLUSIVE và báo valid observations/limitations; không tạo official aggregate giả. Nếu một local correctness gate đủ evidence thì nêu pass trong phạm vi protocol/source đó, tách khỏi overall official acceptance.

## Trade-off đánh giá bắt buộc

Locks vs reject/latency; two-step fetch vs memory/root multiplication; exception mapping vs added types; explicit deny vs maintenance effort khi thêm routes. Final report ghi unmet criteria/residual risks và link evidence thay vì mô tả chung “nhanh/an toàn/dễ bảo trì hơn”.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.

</details>

</details>
