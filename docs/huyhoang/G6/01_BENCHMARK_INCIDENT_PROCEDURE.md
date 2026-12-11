<!-- G6-CURRENT-20261209 -->
## Workflow status and human checkpoint

**PUBLISHED_PENDING_WORKFLOW_RECONCILIATION — candidate evidence reconciliation, not accepted official task execution.** The primary task is not `REVIEW_READY` or `DONE`. Prerequisite review is `HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION`; actual Hoàng APPROVE decisions are recorded; owner workflow reconciliation remains pending. Huy has not accepted this primary deliverable.

[Prerequisite review and exact decision scope](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md). No historical exception is extended. No official tracker, production/test/harness, frozen artifact or raw evidence was edited. No new application test or benchmark was run. Candidate technical findings below can be promoted only after the mandatory gate is actually open.

# G6-08 — candidate incident assessment and handoff

Prepared at 2026-12-09T09:08:34.635046+00:00; primary Nguyễn Văn Huy Hoàng, reviewer Bùi Công Huy.

## Official contract and direct gate

G6-08 depends on **G6-03**. Scope: diagnose application/harness errors without silently changing locks. Deliverable: incident log and approved remediation patch if needed. Acceptance: document root cause and impact; code changes trigger re-freeze/rerun rules. [Official tracker](../../phase2/TASK_TRACKER.md) and [Git workflow](../../phase2/GIT_WORKFLOW.md) control acceptance. No verified defect justifies an artificial patch.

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

## Benchmark coverage and attempt inventory

UTC dates are actual runtime timestamps, not the nominal plan dates. All four known official attempts and the preparation smoke are accounted for. G6-09 records the owner's decision to stop at three Intel runs without stretch4–5. No additional failed attempt is known from the published inventory; this statement does not attest unreported private sessions.

| Run | UTC start → finish | SHA-256 | CRC / internal hashes | Classification |
|---|---|---|---|---|
| [g604-after-run1-20261208T145307Z](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-04/g604-after-run1-20261208T145307Z-evidence.zip) | 2026-12-08T14:53:07.762668+00:00 → 2026-12-08T15:03:27.935525+00:00 | `d2312d0ece85cf1fd445499aa9770ac283e373105bcbc4be82bed92a46ad56ef` | PASS / 63 | VALID Intel |
| [g605-after-run2-20261208T155303Z](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-05/g605-after-run2-20261208T155303Z-evidence.zip) | 2026-12-08T15:53:03.175566+00:00 → 2026-12-08T16:03:18.976532+00:00 | `66fe926471708707257988d63f4e0982391b0e15d9fc2b20357381f4cfb9bbf6` | PASS / 62 | VALID Intel |
| [g606-after-run3-20261208T164511Z](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-06/g606-after-run3-20261208T164511Z-evidence.zip) | 2026-12-08T16:45:11.341008+00:00 → 2026-12-08T16:55:31.641762+00:00 | `14a9a50805553bbe614274dfca2e7ec8a847287a92f8f959b84a0669ed3eaf7d` | PASS / 62 | VALID Intel |
| [g606-after-run3-20261208T162726Z](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-06/g606-after-run3-20261208T162726Z-evidence.zip) | 2026-12-08T16:27:26.342757+00:00 → 2026-12-08T16:37:03.437622+00:00 | `aa48289baf6a5d54ccd055ac6d408573f0cfd463b23aa66a2007bd962447dcb1` | PASS / 62 | INCOMPATIBLE AMD; preserved |
| [g603-after-smoke-20261208T141856Z](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-03/g603-after-smoke-20261208T141856Z-evidence.zip) | 2026-12-08T14:18:56.406640+00:00 → 2026-12-08T14:21:20.298432+00:00 | `01cd67c9eae22a4bf9e9f2f4a7fbdb6ebd9f5b21ba45ad5c625d2f83b42ddb5c` | PASS / 42 | SMOKE; excluded from official group |

Official selected coverage: **3 Intel VALID, 0 INVALID, 1 AMD INCOMPATIBLE**. Intel replacement is a distinct attempt, not rewritten AMD evidence. [G6-07 inventory](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-07/PRE_BUFFER_VALIDATION_REPORT.md); [G6-09 owner minimum decision](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence/G6-09/MINIMUM_RUN_DECISION.md).

## Incident register: shared fields and classification policy

The six records below convert assessment FS-01…FS-06 into actual evidence-backed findings. Severity uses the existing **operational** P0/P1/P2/P3 mapping in [G5 procedure](../G5/03_FIX_AND_RETEST_PROCEDURE.md#severity-and-gate-effect); it is not a newly invented official G6 defect taxonomy. Task priority is separate. P1 eligibility/workflow blockers are not automatically application defects.

For every record: frozen source/JAR are the identities above; no patch, focused runtime retest, re-freeze or new official run is proposed unless explicitly stated. No record is human-closed by this agent. Huy reviews the proposed disposition; unknown root causes remain unknown. Existing reset/protocol checks show no observed partial-state failure, but do not prove every unobserved transaction interleaving. Raw references resolve inside the exact archives in the inventory.

### G608-01 / FS-01

| Field | Actual finding |
|---|---|
| Category / operational severity | Environment/comparability; P1 eligibility blocker resolved by existing replacement |
| Run/time | AMD attempt `g606-after-run3-20261208T162726Z`, 08/12/2026 UTC |
| Symptom / expected behavior | Expected Intel-compatible hardware; actual AMD EPYC7B12. Accepted comparator reports only `hardware.cpu_model` mismatch. |
| Root cause status / confirmed cause / hypotheses | Confirmed: provisioned CPU differs from Intel baseline. No application root cause or hardware defect is asserted. |
| Affected owner | Huy/runtime |
| Correctness / performance / validity / comparability impact | No correctness defect established; AMD timings are observations only. Attempt is structurally valid but INCOMPATIBLE with Intel; exclude from minimum and comparable aggregate. |
| Remediation / retest / freeze / rerun | Existing new Intel session `164511Z` is VALID; original AMD archive preserved in excluded_runs. No code change, re-freeze or further rerun required for minimum. |
| Proposed disposition / reviewer requirement | RESOLVED_BY_EXISTING_REPLACEMENT; Huy confirms disposition. |
| Raw evidence / component | `manifest/run-manifest.json`, internal SHA256SUMS, comparator; G6-06 AMD/Intel reports and G6-10 excluded_runs. |

### G608-02 / FS-02

| Field | Actual finding |
|---|---|
| Category / operational severity | Expected concurrency conflict/application observation; P2, no established mandatory failure |
| Run/time | Intel W2 Run1/2/3; UTC event ranges in reviewer JSON |
| Symptom / expected behavior | Raw cart_add has8/5/11 HTTP409; source GlobalErrors maps PessimisticLockingFailureException to409 CONCURRENT_UPDATE/no-store; zero W2 server errors. Expected contention must not become5xx. |
| Root cause status / confirmed cause / hypotheses | Confirmed proximate mechanism: backend lock-conflict warnings name MySQL deadlocks at POST /api/cart/items. Exact wait-for graph and trigger are UNCONFIRMED; W2 raw bodies are absent. |
| Affected owner | Hoàng Cart mutation/GlobalErrors; Huy benchmark |
| Correctness / performance / validity / comparability impact | No observed W3/consistency/reset failure or partial commit. W2 conflict rate is retained; before also has10/15/4 cart-add conflicts. Does not invalidate protocol or comparability. |
| Remediation / retest / freeze / rerun | Recommend no additional code fix on present evidence. Optional deeper RCA needs an actual deadlock trace if requested; no invented graph, no artificial retest. |
| Proposed disposition / reviewer requirement | NO_ADDITIONAL_FIX_RECOMMENDED_WITH_LIMITATIONS; Huy disposition pending. |
| Raw evidence / component | `w2/raw.json`, summary/validation; `logs/backend.log` specifically GlobalErrors lock-event lines (not duplicate Hibernate message counts); CartService.addToCart, GlobalErrors.lockConflict. |

### G608-03 / FS-03

| Field | Actual finding |
|---|---|
| Category / operational severity | Performance variability; P2 observation, group guard not failed |
| Run/time | Intel Run3 `164511Z`; W2 runtime window |
| Symptom / expected behavior | Checkout p95/p99=68.684980/99.404130ms; rate66.753050RPS. Expected group-median guard≤52.591/76.844ms; individual Run3 is above those values. |
| Root cause status / confirmed cause / hypotheses | UNCONFIRMED cause. CPU/RSS, whole-lifecycle GC and MySQL counters available; no controlled causal isolation or exact request/GC/DB alignment supports bottleneck attribution. |
| Affected owner | Hoàng incident analysis; Huy performance/runtime |
| Correctness / performance / validity / comparability impact | Run3 remains VALID/comparable. Group median50.716280/75.607633ms passes approved guard; W2 rate drops and CV increases. No correctness violation observed. |
| Remediation / retest / freeze / rerun | Retain run and report variability. No criterion requires a new campaign or fixing a single-run excursion. More investigation only if Huy requests a concrete question; no saturation/GC claim. |
| Proposed disposition / reviewer requirement | DOCUMENTED_LIMITATION_NO_REMEDIATION_RECOMMENDED; Huy pending. |
| Raw evidence / component | Run3 raw W2, resource TSV/sidecars, GC/backend/MySQL logs; reviewer statistics and G6-10/11. |

### G608-04 / FS-04

| Field | Actual finding |
|---|---|
| Category / operational severity | Harness outcome interpretation; P2 documented limitation |
| Run/time | Smoke C4-1 and AMD C4-2/5; 08/12/2026 |
| Symptom / expected behavior | Raw NON_SERIALIZABLE_FINAL_STOCK occurs for checkout201/admin409, order1/quantity3/cart0/stock7. Expected DB state follows the committed actor; admin assignment rolled back. |
| Root cause status / confirmed cause / hypotheses | Confirmed: raw stock-only valid-set [17,20] omits the allowed admin409 outcome. Existing pre-official supplementary rule checks statuses/codes/full DB state. |
| Affected owner | Huy harness; Hoàng correctness review |
| Correctness / performance / validity / comparability impact | Smoke raw1→supplementary0; AMD raw2→0. Selected Intel AFTER raw0→0/45; Intel BEFORE raw37→37/45. No denominator/threshold change. |
| Remediation / retest / freeze / rerun | Apply existing rule to both groups, retain every raw label/round. No harness edit/re-freeze/rerun. Client barrier still does not prove DB overlap. |
| Proposed disposition / reviewer requirement | EXISTING_INTERPRETATION_APPLIED; Huy reviews record, no fabricated closure. |
| Raw evidence / component | `w3/result.json`; C4_OUTCOME_EVALUATION_RULE.md; reviewer JSON per-round responses/state. |

### G608-05 / FS-05

| Field | Actual finding |
|---|---|
| Category / operational severity | Telemetry availability; P2 accepted methodology limitation |
| Run/time | Smoke and all official archives, warmup/W1/W2/W3 |
| Symptom / expected behavior | Some MySQL process I/O fields unavailable; sidecar rows record PermissionError for /proc/<pid>/io. Expected protocol allows I/O NA only with sidecar; CPU/RSS remain mandatory. |
| Root cause status / confirmed cause / hypotheses | Confirmed collection restriction from sidecar reason; no measured I/O value can be inferred. |
| Affected owner | Huy/runtime |
| Correctness / performance / validity / comparability impact | CPU/RSS coverage passes. Missing I/O with sidecar does not invalidate run. Cannot compare missing disk bytes or infer zero I/O; no live Hikari-gauge claim. |
| Remediation / retest / freeze / rerun | Keep missing values null and availability visible. No permission weakening, runtime restart, code change or rerun. |
| Proposed disposition / reviewer requirement | DOCUMENTED_ALLOWED_MISSING_TELEMETRY; Huy pending. |
| Raw evidence / component | `w*/resources.tsv`, `resources.unavailable.jsonl`, aggregate telemetry coverage; Kaggle methodology. |

### G608-06 / FS-06

| Field | Actual finding |
|---|---|
| Category / operational severity | Workflow/publication; P1 process gate blocker, not software defect |
| Run/time | PR19/20/21 snapshot 09/12/2026 |
| Symptom / expected behavior | PR20 originally merged into the stacked branch; PR22 has now integrated those runs into main. PR21 remains draft targeting official-runs; actual Hoàng approvals are recorded, with owner reconciliation pending. Expected direct predecessors accepted under Git workflow. |
| Root cause status / confirmed cause / hypotheses | Confirmed branch targets/statuses and owner workflow records not yet reconciled. Earlier Huy transition exceptions do not include new automatic approvals. |
| Affected owner | Huy integration/owner; Hoàng approved prerequisite review |
| Correctness / performance / validity / comparability impact | No benchmark metric changes; essential gate blocks REVIEW_READY/DONE. The official AFTER run evidence and minimum-run gate previously retained through PR20 were integrated into main through PR22 (G6-04/05/06/07/09). Evidence integration does not by itself establish formal workflow reconciliation or task acceptance; G6-10 integration/reconciliation and Huy acceptance of G6-08/G6-12 remain pending. |
| Remediation / retest / freeze / rerun | Scoped Hoàng approvals are recorded; Huy reconciles statuses/publication/integration. A new runtime test is not a substitute for this action. |
| Proposed disposition / reviewer requirement | BLOCKED_EXTERNAL_PENDING_OWNER_RECONCILIATION. |
| Raw evidence / component | Exact PR heads/metadata, reviewed tracker and prerequisite review table. |

## Run3 telemetry and interpretation limits

W2 backend CPU means across Run1/2/3 are166.743/175.022/152.148% (process accounting may exceed100% across cores); maxima321/327/328%. W2 backend RSS maxima840,355,840 /850,309,120 /860,385,280bytes. Whole-lifecycle GC pause totals913.656/867.049/1136.405ms, maxima79.153/68.240/74.665ms. GC totals are **not W2-only**. These observations do not identify CPU saturation, a GC cause, database bottleneck or resource exhaustion. Keep exact availability/scope in [reviewer evidence](../Evidence/g6-review-20261209/offline-review.json).

## Candidate disposition and acceptance checklist

**Technical recommendation: NO_ADDITIONAL_CODE_FIX_REQUIRED.** Findings and unknown causes are documented; this recommendation awaits Huy disposition and is not Huy acceptance. AMD replacement and the C4 interpretation already exist; conflicts/Run3/I/O retain limitations. This is not NO_INCIDENTS or NO_INCIDENT_CLOSURE. Deep deadlock/Run3 causes remain unconfirmed rather than fabricated.

- [x] Smoke and all four known attempts accounted for with hash/CRC/checksum identity.
- [x] Incidents separated from expected conflicts, observations and process blockers.
- [x] Confirmed root cause separated from unknown cause; owner/impact/disposition explicit.
- [x] No frozen code/harness/threshold/raw archive change; no mandatory new runtime verification identified.
- [x] Nine actual Hoàng APPROVE decisions recorded on 2026-12-09; see [decision record](../Evidence/g6-review-20261209/human-approvals.json).
- [ ] Huy reconciles G6-03 formal workflow; approval publication does not change tracker automatically.
- [ ] Huy accepts dispositions/retained limitations or requests scoped investigation.
- [ ] Primary deliverable publication/review under Git workflow.

Handoff: [review packet](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md), [integration handoff](../FINAL_REVIEW_AND_INTEGRATION_HANDOFF.md), [candidate correctness evaluation](02_CORRECTNESS_EVALUATION.md). Procedure and all prior snapshots are preserved below.


## Actual approval checkpoint — 2026-12-09

Nguyễn Văn Huy Hoàng explicitly approved all nine prerequisite scopes at S19/S20/S21; [decision record](../Evidence/g6-review-20261209/human-approvals.json) contains full SHAs, exact task titles/criteria, retained findings and the actual recording date. No reapproval is requested for these unchanged scopes, and no GitHub APPROVED event is invented. This package publishes the approvals; actual remote verification is recorded in the PR receipt. The owner tracker/integration is not changed here. Status: **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**; Huy primary acceptance remains pending. PR22 is now merged into main; PR21 remains draft with an ancestry-only head update and identical reviewed tree.


## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.

<details>
<summary>Historical snapshots preserved verbatim</summary>

> **Preparation reconciliation 2026-12-06T16:44:59.450801+00:00:** Integrated source2e1d54b now has actual [G5 evidence](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md):275 full-suite/45 eligible C1/C2/C4/NOWAIT/query/Arch/D gates; [G5-02 review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) recommend approval, human decisions pending. Earlier C/D-unmerged/B-R01-runtime/OD01-pending wording below is historical. G6 execution/evaluation remains BLOCKED: Huy actual G5-07 freeze SHA/JAR, AFTER comparator/smoke/run archives, final minimum decision/aggregate or shortfall not supplied. Available G5 evidence is an input map, not completed G6-08/12 or a benchmark substitute. No incident/no-incident/final evaluation created here.

# Quy trình phát hiện và bảo quản sự cố benchmark

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Hoàng hỗ trợ xử lý sự cố và review các official run do Huy thực hiện

**Phạm vi / Task IDs:** Không tạo bản ghi sự cố hoặc kết luận không có sự cố giả định · G6-08; review G6-01…07/09…13.

**Nguồn tham chiếu chính:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Sổ theo dõi thực hiện](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay kết quả nghiệm thu chính thức.

## Điều kiện bắt đầu, trách nhiệm và hiện trạng

Huy phụ trách freeze, bundle, comparator, smoke, official Kaggle AFTER và tổng hợp kết quả. Hoàng hỗ trợ xử lý sự cố và review tính đúng đắn; Hoàng không tiếp quản việc chạy benchmark. Điều kiện bắt đầu G6-08 là G6-03; tại thời điểm ghi nhận chưa có official smoke hoặc bản ghi sự cố AFTER, nên quy trình ở trạng thái `READY`, sự cố thực tế ở trạng thái `PENDING`. Không kết luận không có sự cố trước khi hoàn tất khoảng thời gian chạy.

## Phát hiện, phân loại và bảo quản

Ghi lại run ID/task, giai đoạn lỗi, thời gian UTC/người vận hành, source/JAR/build/harness/các khóa thực tế, giá trị kỳ vọng và thực tế, log đã loại bỏ thông tin nhạy cảm/manifest/raw ZIP/SHA-256, reset/cleanup/integrity. Bảo quản bundle gốc và lần chạy lỗi trước mọi thao tác khôi phục. Không in token, khóa, mật khẩu hoặc thông tin đăng nhập DB.

| Điều kiện | Phân loại / hệ quả |
|---|---|
| Bất biến W3/HTTP 500 hoặc ngưỡng bảo vệ hiệu năng không đạt dù protocol hợp lệ | Tiêu chí ứng dụng `FAIL`; không tự động phân loại run là `INVALID`; ghi nhận phát hiện, regression và ảnh hưởng đến freeze cho owner |
| Thiếu phase/duration/raw/reset/telemetry bắt buộc/cleanup/integrity | Ứng viên `INVALID` với quy tắc và evidence cụ thể; không điều chỉnh comparator để hợp thức hóa |
| CPU group/config/toolchain/SHA/JAR không khớp | `INCOMPATIBLE` / không tương thích; lưu riêng, không gộp vào aggregate |
| Sự cố Docker/session/network/pull limit/port | Sự cố hạ tầng; Huy chẩn đoán và khôi phục bằng session mới, giữ lại lần chạy cũ |
| Thiếu overlap, fixture không hợp lệ hoặc lỗi harness | Tiền đề của harness không hợp lệ hoặc chưa thể kết luận; owner sửa và kiểm thử lại đúng phạm vi, kèm provenance |

## Lệnh chẩn đoán chính xác (cho đầu vào được cho phép sau này)

```bash
git rev-parse HEAD
git status --short
sha256sum APPROVED_APPLICATION.jar
python3 benchmarks/phase2/kaggle/compare_manifests.py BEFORE_MANIFEST.json ACTUAL_AFTER_MANIFEST.json
```

Các tên file trong lệnh là đầu vào thực tế cần được cung cấp, chưa phải evidence hiện có. Kiểm tra output server đã loại thông tin nhạy cảm, DB digest, lock, thread, GC và tài nguyên theo từng phase trong run package do owner cung cấp; giai đoạn viết tài liệu này không kết nối DB của người dùng, reset hay chạy workload. Trước hết chỉ đọc provenance; các thao tác khôi phục, truy vấn hoặc triển khai thực tế cần được cho phép theo quy trình.

## Báo cáo sự cố, khôi phục và kiểm thử lại

Gắn mỗi phát hiện về source với owner phương thức A/B/C/D và các tiêu chí bị ảnh hưởng. Sửa ứng dụng sau freeze phải qua review, patch đúng phạm vi, SHA/JAR mới, regression bắt buộc, freeze lại và chạy lại nhóm AFTER cùng treatment; không gộp lần chạy cũ và mới. Thay đổi harness/config/protocol cần review về tính tương thích và yêu cầu tạo lại baseline; không thay đổi khóa âm thầm. Với sự cố chỉ thuộc hạ tầng, Huy dùng session mới, attempt ID riêng và phân loại theo kết quả thực tế. Kiểm thử lại phạm vi bị ảnh hưởng trước, sau đó chạy các gate bắt buộc; không bỏ qua gate hoặc sửa raw evidence.

Kết luận sự cố phải có nguyên nhân gốc, ảnh hưởng, owner/reviewer, lỗi và hash đã bảo quản, kết quả khôi phục/kiểm thử lại thực tế, giới hạn và ảnh hưởng đến freeze/minimum gate. Nếu không có sự cố, chỉ lập bản ghi kết luận sau khi các run thực tế hoàn tất, kèm tham chiếu run và khoảng thời gian review. CP7 và [bảng theo dõi ADR](03_ADR_ACCEPTANCE_MATRIX.md) quy định điều kiện minimum `PASS`/`NOT_MET` và nghĩa vụ báo cáo ngay cả khi các run thất bại.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>

</details>
