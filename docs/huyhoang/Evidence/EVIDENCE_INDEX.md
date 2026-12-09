# Authorized G7 publication package — 2026-12-09T11:10:47.913685+00:00

This session explicitly authorizes publication of the existing **21-path** G7 package. The publication branch is `docs/hoang-g7-architecture-demo`, stacked on PR23 branch `docs/hoang-g6-evaluation` at `14e5d0f4ff26f0e657c86269613faea078e08faa`; PR23 is still OPEN and unaccepted. No Huy-owned changes or duplicate benchmark archives are included. Actual commit, PR, reviewer request, remote integrity and CI status are recorded in the PR description/transport receipt after verification, without a self-referential receipt commit.

**G7-01/G7-02/G7-08 remain REVIEW_READY, pending Huy acceptance.** Publication does not make them official DONE. G6-08/G6-12 remain PUBLISHED_PENDING_WORKFLOW_RECONCILIATION; G6-11 remains PREPARED_TECHNICAL_REVIEW_GATE_PENDING because G6-10 is not formally closed. G6-13 and downstream final G7 tasks remain externally gated. Rehearsal remains NOT_RUN. Nine actual predecessor approvals are not requested again or extended to new tasks.

The following preparation snapshot describes the package before this authorization. Its earlier “local/unpublished/authorization needed” statements are historical; successful transport is established only by the actual receipt. No application test, benchmark, rehearsal, source/test/harness change or official tracker edit is part of publication.

<details>
<summary>Pre-publication preparation snapshot — preserved verbatim</summary>

# Current G7 evidence increment — 2026-12-09T11:03:41.149293+00:00

New evidence is confined to [g7-execution-20261209](g7-execution-20261209/validation.json): frozen-source inspection (23 relevant files), prepared G6-11 numerical review (19 operation rows), six-diagram render contact sheet, validation and manifest. [SHA256SUMS](g7-execution-20261209/SHA256SUMS). This is documentation/reviewer evidence, not new application tests or benchmark observations.

Current deliverables: [G7-01](../G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md), [G7-02 diagrams](../G7/02_ARCHITECTURE_DIAGRAMS.md), [20-criterion RTM](../G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md), [G7-08 demo](../G7/05_DEMO_SCRIPT.md) and [Q&A](../G7/06_DEFENSE_QA.md). Local REVIEW_READY does not supply Huy acceptance. [Remaining reviewer checkpoint](../Reviews/G6-11_G6-13_REVIEW_READINESS.md) retains formal gates. All prior sealed G5/G6 raw evidence and published PR23 approval records remain unchanged.

<details>
<summary>Prior status snapshot — preserved verbatim</summary>

<!-- G6-CURRENT-20261209 -->
## G6 reviewer-derived evidence and candidate reports — 09/12/2026

This new section is not part of any earlier sealed manifest. Existing G5/raw archives and historical pending fields are unchanged. Current primary statuses are PUBLISHED_PENDING_WORKFLOW_RECONCILIATION; upstream review is HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION.

| Artifact | Purpose / integrity |
|---|---|
| [Offline review JSON](g6-review-20261209/offline-review.json) | Derivative archive/hash/comparator/statistics/C4/C1/C2/security-case/digest review; not owner aggregate or human approval |
| [Offline verifier](g6-review-20261209/verify_evidence.py) | Reads supplied archived PR21 evidence; no application/test/benchmark execution; output path explicit |
| [New package checksums](g6-review-20261209/SHA256SUMS) | Covers only new reviewer evidence/script/approval record; does not extend sealed G5 inventories |
| [Prerequisite review](../Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md) | Exact-head decisions requested for nine reviewer tasks; existing smoke review reused |
| [Incident candidate](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) | Four attempts plus smoke, six classified findings, known/unknown RCA, proposed no-fix disposition |
| [Correctness candidate](../G6/02_CORRECTNESS_EVALUATION.md) | Scope/identities, comparability, four ADRs, quantitative and concrete B5 DB attribution |
| [20-criterion candidate matrix](../G6/03_ADR_ACCEPTANCE_MATRIX.md) | Exact official G3.2 paragraphs, evidence/result/source/limitation, conditional candidate PASS |

Official AFTER archives and aggregate remain at [immutable PR21 source](https://github.com/BuiHuy16/ByteMe-phase2/tree/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/evidence). No large archive is duplicated here. BEFORE is the existing locked Intel baseline. Frozen source `780193d` / JAR `75cb655…` remains distinct from benchmark repository `72a8add` and reviewed publication `7f85711`.

Reproduce in a temporary output location: `PYTHONDONTWRITEBYTECODE=1 python3 docs/huyhoang/Evidence/g6-review-20261209/verify_evidence.py --after-root /path/to/published-PR21-source --output /tmp/g6-review.json`. Read the script's portability note: temporary CRLF comparator and POSIX baseline paths are used only to reproduce archived Windows validator assumptions.


[Actual nine human approvals](g6-review-20261209/human-approvals.json) is the only addition to the original 15-path package. It records the real reviewer, current decision date, exact official titles/criteria, scoped SHAs, retained findings and distinct publication/reconciliation states. Final publication inventory: **16 paths**. Actual remote receipt is recorded outside Git to avoid self-referential commits.


## Actual approval checkpoint — 2026-12-09

Nguyễn Văn Huy Hoàng explicitly approved all nine prerequisite scopes at S19/S20/S21; [decision record](g6-review-20261209/human-approvals.json) contains full SHAs, exact task titles/criteria, retained findings and the actual recording date. No reapproval is requested for these unchanged scopes, and no GitHub APPROVED event is invented. This package publishes the approvals; actual remote verification is recorded in the PR receipt. The owner tracker/integration is not changed here. Status: **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**; Huy primary acceptance remains pending. PR22 is now merged into main; PR21 remains draft with an ancestry-only head update and identical reviewed tree.


## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.

<details>
<summary>Historical snapshots preserved verbatim</summary>

> **Current publication verified — 2026-12-08T05:46:55.308742+00:00:** [PR #15](https://github.com/BuiHuy16/ByteMe-phase2/pull/15) from `docs/hoang-g5-finalization`, exact prepared51-path payload commit `11413c539015755c2127ec88af34f9540829d31f`. Fresh GitHub clone verified **51/51 raw blob bytes**, all manifests final17/review19/G5 337/CP2 23/CP45 404/owner05 9 unchanged. G5-05 actual Hoàng **APPROVE08/12/2026** published; G5-06 final **NO_FIX_NEEDED / REVIEW_READY** published, actual Huy acceptance pending. Requested GitHub review from `BuiHuy16`; no separate handoff message sent, no merge or tracker edit. Current **A40/B2/C0/D2/F25=69**, primary A20/B1/D2/F7=30, reviewer A20/B1/F18=39; official40, technical42,29 formal open, pending publication0. B05 awaits official reconciliation, B06 awaits Huy acceptance/reconciliation. No new G5-07/G6/G7 gate opened; no new independent technical task available. Freeze and G6-10 remain unavailable; pre-drafts/tests/benchmark not repeated. Original sealed inventories/manifests below describe their original snapshots; new status text stays within the same51 authorized paths.

> **Current final post-G5-05 result — 08/12/2026 (2026-12-07T19:35:16.983345+00:00):** Nguyễn Văn Huy Hoàng explicitly **APPROVE**d G5-05 for PR14 head67698f5/owner4571318/merge `2363c38aac01cd872966d2a620250c34b6aa75c3`; findings and all CRLF/cached-build/owner-JAR/freeze-attestation limits retained. [Actual decision](../Evidence/g506-final-20261207T193326Z/g505-human-approval.json). Owner deliverable already published/merged plus actual approval opens technical final G5-06; no extra tracker-DONE prerequisite was invented. Official tracker remains05 IN_PROGRESS/06 TODO, publication/reconciliation pending. **G5-06 final NO_FIX_NEEDED / REVIEW_READY**, now covering all applicable G5-01…05 and CI, zero unresolved G5-06 remediation targets; Huy acceptance pending. [Final disposition](../Evidence/g506-final-20261207T193326Z/g506-final-disposition.json), [consolidated findings](../Evidence/g506-final-20261207T193326Z/consolidated-defect-register.json), [applicability](../Evidence/g506-final-20261207T193326Z/evidence-applicability.json). No source/test/config fix or new test/build/runtime/benchmark execution. **A40/C2/D2/F25=69** (primary A20/C1/D2/F7=30; reviewer A20/C1/F18=39), official40, technical42 (21/21);29 formally open. Current G5-07 **NOT_FREEZE_READY**: final06 Huy acceptance, publication/official reconciliation, selected source/JAR binding remain. Earlier pending05/final06-gated summaries below are historical.

> **Current G5-05 review checkpoint — 08/12/2026 (2026-12-07T19:27:06.173691+00:00):** local/remote main `2363c38aac01cd872966d2a620250c34b6aa75c3`, PR14 head67698f5/base4571318 merged; CI synthetic249e3f1 has the same tree as the actual merge. G5-01/02/03/04 are now officially **DONE** in the latest tracker. [G5-05 technical review](../Reviews/G5-05_DOCKER_CONTRACT_TECHNICAL_REVIEW.md): **RECOMMEND_APPROVAL / HUMAN_DECISION_PENDING**,9/9 hashes,16/16 focused smoke; existing CI275/0/0/0. P2 CRLF/provenance limitations retained; no application tests/build/runtime rerun. **Final G5-06 BLOCKED_PENDING_G5_05_ACCEPTANCE**; historical NO_FIX_NEEDED is preliminary scope, not final closure. [Current readiness/evidence](../Evidence/g505-review-20261207T192348Z/freeze-readiness.json). Counts:30 primary/39 reviewer; official40 (20/20), current technically complete41 (primary20/reviewer21), **A40/C1/D2/F26=69**,29 formally open. Historical preliminary G5-06 is excluded from current final technical count. No official tracker edit, human approval, Git publication, freeze or AFTER execution here. Earlier summaries below are historical.

> **Current verified publication — 2026-12-07T13:29:09.045897+00:00:** [PR #11](https://github.com/BuiHuy16/ByteMe-phase2/pull/11), payload commit `c75371012edc51282ef03512fb2184808457b497`; remote413/413 blob bytes and sealed G5 337/CP2 23/CP45 404/preparation28/v2 7/decision5 manifests verified. Final receipt extends scope to417 paths (406+11). G5-02/04 human **APPROVE** by Nguyễn Văn Huy Hoàng on07/12/2026, exact scope/findings preserved. Publication **PUBLISHED**, integration/official acceptance pending. Current responsibility classes **A36/B5/C0/D2/F26=69**; primary A18/B3/D2/F7=30, reviewer A18/B2/F19=39. Official36, technical41, human review/disposition obligations20;33 formally unfinished. No independent technical task remains currently permitted. [Publication receipt](../Evidence/closure-20261207-publication-receipt/publication-receipt.md). Older snapshots below retain historical states. Huy G5-01/03/06 acceptance, G5-05/07 and freeze/AFTER/G6/G7 remain external; do not repeat completed reviews/tests.

> **Current closure checkpoint — 2026-12-07T13:25:29.520679+00:00:** Nguyễn Văn Huy Hoàng explicitly **APPROVE**d G5-02 and G5-04 on reviewed head `5579c9c392f11e09af4f499491f7cf8b8fef289f` with all recorded P2/P3 limitations retained. [Authoritative session decision record](../Evidence/closure-20261207-approvals/human-decisions.json). Explicit authorization now covers exact scoped staging/commit/non-force push/PR on `docs/hoang-verification-handoff`; publication is pending remote verification at this checkpoint. Official tracker remains unchanged. Earlier pending-decision/publication statements below are historical. No tests/reviews/benchmark were rerun. Counts remain 30 primary/39 reviewer, 36 official/41 technical, A36/C5/D2/F26 until publication is verified; two human decisions are now complete. Huy acceptance of G5-01/03/06, G5-05, G5-07/freeze and later G6/G7 gates remain external.

> **Publication risk resolved in preparation:** [Current revision v2](../Evidence/independent-20261206T163633Z-e393f3-publication-v2/publication/file-inventory.json) preserves one raw retrieval response that Git text=auto would normalize; staged-object byte checks are prepared. Original review/preparation28 and G5/CP manifests remain unchanged. No current staging/config/attributes edit or publication performed.

> **Independent completion 2026-12-06T16:47:30.897085+00:00:** [G5-02 technical review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 technical review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) complete, both RECOMMEND_APPROVAL / TECHNICAL_REVIEW_COMPLETE_PENDING_HUMAN_DECISION. G7-01/08 permitted pre-drafts complete; final G6/frozen source/rehearsal pending. Existing G5-01/03/06 remain technically complete/local-only, evidence unchanged. Current69 classes A36/C5/D2/F26; official36 unchanged, technical deliverables41, immediate independent next actions0. [Current matrix](../FINAL_TASK_COMPLETION_MATRIX.md), [publication/handoff](../G5/07_REVIEWER_HANDOFF.md). No tracker/ADR/source change, new application test, human approval or Git publication. Earlier remaining-independent-work statements below are historical.

> **Current G5 execution 2026-12-06T08:29:30.110918+00:00:** [Actual package g5-20261206T082051Z-6df3d9](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md), tested `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`. G5-01 **275/275 PASS**, G5-03 **45/45 eligible C1 PASS** with C2/C4/NOWAIT/required DB checks, G5-06 **NO_FIX_NEEDED (tested scope)**; all **REVIEW_READY**, Huy decision pending. Environment blocker resolved through copied JDK21 + authorized elevated Docker, without system security changes. Earlier G5 NOT_RUN/NO_GO/candidate-only statements below are historical. Remaining: Huy-owned G5-02/04/05 evidence, human review and G5-07; no tracker update/freeze/AFTER or source change. [RTM26](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json).

# Evidence index — reconciledsource/patch/results

**Cập nhật hiện hành:** 2026-12-02T14:07:12.511296+00:00 · local main `553e9fc`; observed remote main `245eed60314e270817459235d09be359ea44c758`.

**Mục đích:** Index actual artifacts with integrity and scope

**Phạm vi / Task IDs:** No raw reports/manifests overwritten · G3–G7;69tasktraceability.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.




## CP3–CP5 — actual execution 2026-12-02T14:58:54.981679+00:00

**CP3 đủ điều kiện local execution; CP4/D05 và CP5/D06 LOCAL_VERIFIED. D07 REVIEW_READY, chờ Bùi Công Huy review và quyền publish/integration.** Hoàng đã trực tiếp chấp thuận technical content của C head `0e8f9d015acd39582e4ac7523132fee6789a3090` / merged main `245eed60314e270817459235d09be359ea44c758` trong cuộc hội thoại này. [Human decision nguyên văn](cp45-20261202T145015Z/human-C-reviewer-decision.json) là post-merge decision, không GitHub approval và không approval thay Huy. C05/C06 source/CI/ownership handoff đã được review và được Hoàng chấp thuận; canonical tracker chưa sửa/publish.

Tested candidate = base **245eed60314e270817459235d09be359ea44c758 + complete D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**, không có D commit SHA mới. Candidate tại `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`; dirty D branch/worktree b10fbe6 và root main553e9fc giữ nguyên. Chỉ production terminal fallback `.denyAll()`, D-owned Auth @Import/test-only scope setup, và D-owned FailClosedAuthorizationTest thay đổi. C-owned assertions/fixtures giữ byte-equivalent sau khi loại đúng D additions; không sửa A/B/C production hoặc rules.

**Final full Maven verify: 275/275 PASS,0 failures/errors/skips, exit0** trên corrected patch, UTC 2026-12-02T14:55:07.590689+00:00 → 2026-12-02T14:58:28.189436+00:00. D82 = matrix72 + registered unlisted4 + invalid bearer3 + context isolation1 + public health/docs2. Boundary context chỉ có publicAuth/protectedApi, không scopeFixturePolicy; Auth scope echo200/error500/JSON400 PASS. Arch7/Auth8/concurrency61/NOWAIT4/query8 và toàn bộ21 suites PASS; B page1/5/20/50 đều3SELECT/3captured/0collection fetch. Đây là local assembled A+B+C+D candidate, **không merged D, official G5, freeze hoặc benchmark acceptance**.

Evidence: [final run](cp45-20261202T145015Z/attempt-02/run.json), [final patch](cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch), [ownership](cp45-20261202T145015Z/final-ownership-and-results.json), [manifest](cp45-20261202T145015Z/SHA256SUMS). First verify275PASS cũng được giữ nguyên; hai infrastructure invocation fields của first run không measurement-grade do constant. [D-owned correction](cp45-20261202T145015Z/measurement-correction.json) thêm actual counter/reset/assertion; full verify được chạy lại trên patch mới, không che failure hoặc rewrite raw evidence.

Các current-state claims trước block này được supersede theo đúng source/time; historical failures và old164/187/193 proofs giữ nguyên scope. **Next gate:** Huy review exact final patch/raw XML/security cases; authorized publication/safe D source transition/D merge sau approval. CP6 chờ D merge + required official gates; CP7 chờ freeze/JAR/official AFTER inputs; CP8 final acceptance chờ actual G5/G6. Không tự commit/push/merge/rebase hoặc tạo human approvals.

## CP3 — snapshot trước human decision, SUPERSEDED cho acceptance state

**BLOCKED_EXTERNAL — thiếu reviewer approval/accepted C handoff record; không phải C chưa merge.** Local main và cached origin/main giữ `553e9fc35c6509f7980d8749931a00402bbc375b`; live remote main `245eed60314e270817459235d09be359ea44c758` đã merge PR #8 lúc **2026-12-02T13:40:21Z**, C head `0e8f9d015acd39582e4ac7523132fee6789a3090`. Ancestry A `f81378c` → A+B `553e9fc` → C `0e8f9d0` → remote main `245eed6` được kiểm exit 0 trong isolated bare repository. Không fetch/update refs hoặc checkout trong workspace đang dùng.

Hai CI runs **46892404047 / 46893357420** trên đúng C head đều **193/193 PASS**, 0 failures/errors/skips, BUILD SUCCESS (Architecture7/AuthIntegration8/concurrency61/NOWAIT4/query8; size1/5/20/50 đều3 SELECT/3 statements/0 collection fetch). Đây là **CI-observed C-head evidence**, không new local test run, không D-integrated/G5 evidence, không raw XML package hoặc approval. C01…06 source có đủ commits; latest tracker vẫn TODO; C07 IN_REVIEW dù merge đã có. PR8 reviews=[], comments=[], reviewDecision rỗng; không tìm thấy alternative approval trong latest tracked C06/C07 records. Không suy merge/CI thành acceptance.

Latest tracker trên remote main đã ghi **B09 DONE** với project-owner confirmation Hoàng approved PR7; GitHub review metadata được waived riêng cho PR7 theo record đó. Đây là existing decision, không approval do AI tạo và không áp dụng cho C. CP2 26/26 và B-R01 FIX_CONFIRMED_BY_TEST giữ đúng scope cũ.

D worktree vẫn base `b10fbe6`, dirty terminal denyAll + untracked FailClosedAuthorizationTest; detached CD worktree giữ nguyên. D05 patch SHA256 `19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f` đúng provenance, **git apply --check exit0** trên bản sao AuthIntegrationTest từ `245eed6`, **không apply**. C giữ D-owned JSON scope method; sáu A/B shared source/test blobs kiểm tra khớp CP2 source. Đây là static compatibility, chưa D runtime integration.

**Owner actions:** Huy cung cấp/đối soát C05/C06 handoff và actual C reviewer decision (nếu ngoài GitHub, ghi authorized decision basis như policy cho phép), reconcile C07 merge/status qua quy trình chính thức; Hoàng thực hiện review từ exact source/CI và ghi human decision, không để AI tự approve. Sau gate: bảo toàn D changes, dùng đúng `245eed6` hoặc successor đã revalidated; CP4 D05 → CP5 D06/review. Không tự rebase/commit/push/merge. CP6–8 còn chờ D review/merge, official G5, freeze/AFTER và acceptance thật.

Evidence: [source/patch checks](cp3-20261202T140351Z/readiness-source-checks.json), [PR8](cp3-20261202T140351Z/PR8.json), [CI metadata](cp3-20261202T140351Z/CI-46893357420.json), [CI excerpts](cp3-20261202T140351Z/CI-46893357420-test-excerpts.json), [latest tracker snapshot](cp3-20261202T140351Z/observed-source/docs/phase2/TASK_TRACKER.md), [SHA256SUMS](cp3-20261202T140351Z/SHA256SUMS). Các prose/snapshot 8d4dc39/C chưa merge hoặc B09 pending trong phần trước-CP3 dưới đây là **SUPERSEDED**, chỉ còn historical source scope. CP3 không chạy application tests/benchmark, không có source/test/config/schema edits.

## CP2 — runtime verification ngày 02/12/2026

**FIX_CONFIRMED_BY_TEST — TECHNICAL_CLOSURE_RECOMMENDED; official acceptance không thay đổi.** Tested SHA `553e9fc35c6509f7980d8749931a00402bbc375b`, chứa A `f81378c`, merge A `c63ece3`, fix B-R01 `ce68896` và B `3398fb1`. Chạy một lần trong Git-archive isolation, inputs khớp commit, Java 21/Maven Wrapper/MySQL Testcontainers: **26 tests, 0 failures, 0 errors, 0 skipped, exit 0** (ArchitectureTest 5, OrderServiceTest 13, OrderQueryCountIntegrationTest 8). UTC 13:25:29.940709–13:26:25.789124.

Page sizes **1/5/20/50** đều **3 application SELECT / 3 captured statements / 0 collection fetches**. ID-only pagination, bulk fetch không paginate, explicit count, ordering, scope/filter, empty page và zero/multi-item DTO được assertions xác minh. SQL strings không được test in ra; SQL evidence là runtime assertions + source excerpts + raw XML/counts, không phải raw SQL transcript. ArchUnit 5 rules PASS, không suy hai rules bổ sung của C đã chạy. A mutation methods/locking contracts được static-compare và service regression PASS; chưa chạy lại A concurrency/NOWAIT hay full regression.

Commands, timestamps, tool versions, source manifest, XML và kết quả: [run.json](cp2-20261202T132446Z/run.json), [raw console](cp2-20261202T132446Z/maven-console.log), [SQL evidence](cp2-20261202T132446Z/sql-evidence.json), [A/B compatibility](cp2-20261202T132446Z/AB-static-compatibility.json), [SHA256 manifest](cp2-20261202T132446Z/SHA256SUMS). Giữ PR7 review/CI và B09 official reconciliation riêng; C chưa tích hợp, D-05 vẫn chờ prerequisite. Các kết luận pending runtime B-R01 trong historical sections là trạng thái trước CP2.

## Current reconciliation result

New read-only audit [machine-readableartifactinventory](finalization-20261202T105938Z/evidence-reconciliation.json) includes 746 historicalnon-Markdown artifacts: exact path/type/SHA256/source/patch/harness identity when recorded/UTC/tasks/criterion/result/scope/limitations. Nullmetadata means NOT_RECORDED/NOT_IDENTIFIED, not false precision; inspect original run/final provenance/execution record before acceptance. Current source hashes also recorded, not new application execution.

FourhistoricalSHA256SUMS manifests:511+1+77+153=742 entries,0 mismatches;45campaignroundhashes0mismatch. A13 archived hashes match published f81378c 13/13; main 3 shared files( OrderService / OrderRepository / OrderServiceTest )changed by B→ REVERIFICATION_REQUIRED for integrated claims. D2 hashes match dirty D source. This checks identity/integrity, not human approval/runtime on new head.

## Run packages: actual result/identity/date

| Run | Metadata | UTCstart | Base SHA | Complete patch SHA256 | Raw totals | Patch hash check | Classification | Applicability |
|---|---|---|---|---|---|---|---|---|
| A02 - A03 -proof | [runJSON](deferred-20261201T103453Z/A02-A03-proof.json) | 2026-12-01T10:36:05.724514+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | 4119135e5a78b8f0aac28f36d021590ab7d13249a09733fdb78e96314e83e304 | 9 tests/0fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| A03 -measurement-correction | [runJSON](deferred-20261201T103453Z/A03-measurement-correction.json) | 2026-12-01T10:37:36.863725+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | 2cb9ccf355d5955aa03c3481c3393afcd6c413c3f74cffe111dd093c1af2b3cd | 9 tests/0fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| A04 - A07 -targeted | [runJSON](deferred-20261201T103453Z/A04-A07-targeted.json) | 2026-12-01T10:40:28.091576+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | f65720ee6ccb05b1d5e4ce42d4d3a32902213de88ca73aa10b7f511495514e69 | 58 tests/1fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| A05 - A07 -focused-retest | [runJSON](deferred-20261201T103453Z/A05-A07-focused-retest.json) | 2026-12-01T10:42:58.442471+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | 4a8fd28b43d85805c7a11bc30bfe9d927dd07705b3013bfffde820b2c3d0404c | 45 tests/0fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| A08 -full-regression | [runJSON](deferred-20261201T103453Z/A08-full-regression.json) | 2026-12-01T10:44:12.760546+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | f4385276d280994deaea66985771495c31e6ce724eda4b1186faf0642b711ad6 | 164 tests/0fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| D02 - D04 -authorization | [runJSON](deferred-20261201T103453Z/D02-D04-authorization.json) | 2026-12-01T10:36:24.777760+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | b13ed478591705f96f39b1f6c3fd81ee316547f923642c34b3e15217585f2c2a | 111 tests/0fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |
| D05 -CD-compatibility | [runJSON](deferred-20261201T103453Z/D05-CD-compatibility.json) | 2026-12-01T10:38:11.528194+00:00 | 8d4dc396650f660e146fa557a70c9606e6368292 | 468c8588eb6ba805a65217a590a5d3a0c5e5af879920f730d784bef8ca9f33bb | 104 tests/0fail/0 errors/0 skips | PASS | Detachedcompatibility | Exact old source only; integrated REVERIFICATION_REQUIRED |
| D06 -CD-full-regression | [runJSON](deferred-20261201T103453Z/D06-CD-full-regression.json) | 2026-12-01T10:45:01.651771+00:00 | 8d4dc396650f660e146fa557a70c9606e6368292 | 468c8588eb6ba805a65217a590a5d3a0c5e5af879920f730d784bef8ca9f33bb | 187 tests/0fail/0 errors/0 skips | PASS | Detachedcompatibility | Exact old source only; integrated REVERIFICATION_REQUIRED |
| D06 -standalone-full | [runJSON](deferred-20261201T103453Z/D06-standalone-full.json) | 2026-12-01T10:48:21.284828+00:00 | b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c | b13ed478591705f96f39b1f6c3fd81ee316547f923642c34b3e15217585f2c2a | 169 tests/1fail/0 errors/0 skips | PASS | Pre-integration/local snapshot | Exact old source only; integrated REVERIFICATION_REQUIRED |


Each run metadata references sibling `.patch`, `.log`, `-surefire/TEST-<FQCN>.xml`, `-cases/` wherepresent. Raw XML totals/source must match metadata; expectedRED/harness failure not general PASS. Initial A03 zero elapsed run retained as INVALID_MEASUREMENT, corrected measurements from getter run; A unit stale assertion failure retained; D standalone 169/1 FAIL notconcealedbyCD187 PASS.

## Evidence taxonomy / what may be claimed

| Type | Actual examples | Applicable conclusion |
|---|---|---|
| Historical baseline | G1/G2/IntelBEFOREartifacts, PF14baseline90 | Old source baseline only;90 not current test inventory |
| BEFORE reproduction | PF21 B01 / C01; D01 test-first 79/3RED; A01 old read harness | Correct failure premise at old snapshot; no AFTER acceptance |
| Static verification | ce68896 diff/current OrderService /repository, live Git refs/ancestry | B sourcefix/mechanism/code identity, no runtime closure |
| Local runtime | A164/ A03 corrected/D111 | Specific base+dirty patch/harness only |
| Detachedcompatibility | C39 selected/CD104/CD187 | C/D snapshot compatible, notA+B+C+D official |
| Pre-integration | A45 eligiblecampaign/Afull | Correctnessobservation/eligibility on recorded A patch |
| Official integrated | NoA+B+C+D/G5rawartifactavailablehere | PENDING, need actual new source/full gates/review |
| Frozen benchmark | Official BEFORE exists; official AFTER frozen group absent | AFTER performance INCONCLUSIVE, minimum PENDING |
| Human approval/decision | G3 project decision; A09 / B07 / B08 canonicaldecisionbasis | Scope/date-specific records; notinventedGitHubapproval |

## B new head evidence boundary — owner full suite và independent CP2

`docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md` records ce68896 target 135/full 175/Arch5/query 8/3SELECT. Treatas **RECORDED_OWNER_EVIDENCE**, not new independent raw current head PASS. Root`target/surefire-reports`sum 164/ OrderService 10/no query class, stale old A. Raw exact new head 175 package/PR7actualreview/CI not found in inspected relevant sources; CP2 không tái tạo full 175; chỉ thu ba targeted suites. Trạng thái trước CP2 là static-only. Nay CP2 có independent raw 26/26 trên main 553e9fc; B-R01 FIX_CONFIRMED_BY_TEST. Raw full 175 và PR7 review/CI vẫn là separate missing inputs.

## Immutable historical reports / superseded current-state labels

`Evidence/PREFLIGHT_EXECUTION_REPORT.md`, `../VALIDATION_REPORT.md`, `../DOCUMENTATION_HARDENING_REPORT.md` are **historical execution/audit reports** from 30/11–01/12; bytes preserved. Their“current/latest/main”phrases referonlyrecordedsource/time and are SUPERSEDED for 02/12 status. New current documentation validation livesin[completionreport](../FINAL_DOCUMENTATION_COMPLETION_REPORT.md), notoverwrittenoldreports. Historical raw manifests kept unchanged; evidencefilesduplicatehashesareindexednotdeleted.

## Closure / missing inputs

B full regression/PR review record (CP2 targeted raw đã có), CnewA+Bbase+handoff+merge, Dsame-source integration, official G5/freeze/JAR/AFTER/comparability/minimum/rehearsal/package/receipt. [Gapregister](EVIDENCE_GAP_REGISTER.md) assignsowners/closure; [collectionprotocol](EVIDENCE_COLLECTION_GUIDE.md) governsnewruns. No AFTERmetric/approval/receipt wascreated.


CP2 phân loại **LOCAL_RUNTIME_VERIFICATION / A+B_TARGETED**, không official A+B+C+D/G5 hoặc frozen benchmark. Historical finalization manifests giữ nguyên: hashes của năm documentation files sau CP2 khác snapshot finalization là thay đổi có chủ đích, không raw evidence corruption. Các preparation attempts trước successful export không chạy application tests; xem run package.

CP3 package **STATIC_READINESS + OBSERVED_CI + MERGE_RECORD**, không application test execution mới. CI raw XML chưa tải; selected log lines giữ nguyên prefix/timestamps và ghi rõ selection. [Command record](cp3-20261202T140351Z/github-commands.json); remote source snapshots chỉ là evidence copy, không edit canonical docs. CP2/historical manifests giữ nguyên.

## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Evidence index và provenance

## Current deferred-review run `deferred-20261201T103453Z`

[Completion/counts](deferred-20261201T103453Z/completion-final.json),[A full164](deferred-20261201T103453Z/A08-full-regression.json),[D matrix111](deferred-20261201T103453Z/D02-D04-authorization.json),[CD full187](deferred-20261201T103453Z/D06-CD-full-regression.json),[D standalone](deferred-20261201T103453Z/D06-standalone-full.json),[45roundcampaign](deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[D05-only patch](deferred-20261201T103453Z/D05-owned-auth-blocks.patch). Each runJSON identifies exactargv,JDK,UTCstart/end,exit,baseSHA,workingtreepatchSHA256 and reports; sibling `.patch`,`.log`, `-surefire/` and `-cases/` artifacts exist. Sourcebasealone does not identify uncommitted implementation. GeneratedSQL/exceptionchains/HTTPresponses/timelines/DBstates retained percase. Final-provenance +SHA256SUMS identify complete finalpackages.

InitialA03 measured0ns/connection0 was invalid proxyfield observation; [limitation](deferred-20261201T103453Z/A03-initial-measurement-limitation.json) and correctedrun retained. InitialtargetedAunitfailure retained; corrected exactbatch assertion rerun. Dstandalone sharedAuthfailure retained,not hidden by CDsuccess. Do not pool differentSHA/patchscope evidence or use artifactcount as qualitymetric. Allnewresults local/provisional,officialacceptancepending. Old77+153 manifests retained unchanged.


## Current implementation evidence — 01/12/2026

Nguồn hiện hành [execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md); raw run `implementation-20261201T080424Z`. Tất cả result dưới đây là BEFORE/test-first hoặc regression trên independent branches,không AFTER integrated acceptance. Reviewer Huy PENDING. Không sửa/xóa old hardening/official evidence.

| ID / tasks | Actual artifact | Verified result / limits |
|---|---|---|
|E-EX-PROVENANCE /A01,D01 |[provenance](implementation-20261201T080424Z/provenance.json),[commands/times/exits](implementation-20261201T080424Z/execution.json) |Same baseSHA; two independent worktrees; source/patch/harness hashes; host JDK unchanged |
|E-EX-A01-INITIAL /A01 |[initial counts](implementation-20261201T080424Z/A01-01-counts.json),[initial source patch](implementation-20261201T080424Z/A01-source.patch) |Initial3PASS/4fail/1error; repository observer harness defect retained;not C1/C4 proof |
|E-EX-A01 /A01 |[corrected counts](implementation-20261201T080424Z/A01-02-counts.json),[tested patch](implementation-20261201T080424Z/A01-02-source.patch) |5PASS/3ExpectedRED,0error/skip; SQL/actual transaction timelines/fresh DB snapshots in A01-cases. No application NOWAIT proof |
|E-EX-A01-FINAL /A01 |[final counts](implementation-20261201T080424Z/A01-04-assertion-review-counts.json),[final patch](implementation-20261201T080424Z/A01-04-assertion-review-source.patch),[final-state](implementation-20261201T080424Z/final-state.json) |5PASS/3ExpectedRED; self-review strengthens response/order/cart assertions; current653-line harness; no weakened assertions or production changes |
|E-EX-D01 /D01 |[counts](implementation-20261201T080424Z/D01-01-targeted-counts.json),[tested patch](implementation-20261201T080424Z/D01-01-targeted-source.patch) |76PASS/3ExpectedRED,0error/skip; registered probe authenticated200/calls1,anonymous401/calls0 |
|E-EX-REG-A /A01 |[counts](implementation-20261201T080424Z/A01-03-regression-counts.json) |50 existing regression testsPASS; not integrated G5 |
|E-EX-REG-D /D01 |[counts](implementation-20261201T080424Z/D01-02-regression-counts.json) |32 existing regression testsPASS; not integrated G5 |
|E-EX-REVIEW /B01,C01 |[review handoff](implementation-20261201T080424Z/review-handoff.json) |Cached refs rechecked, independently verified old raw evidence reused only at sameSHA; B-R01 stillopen |

Case JSONs preserve all attempts. Each Surefire XML copy strips system properties/redacts sensitive logging; counts/failures/assertions retained. Full original generated reports remain in each worktree target and may be overwritten by later Maven commands; persisted copies above identify each execution. SHA256SUMS manifest in run directory verifies persisted artifacts (excluding itself). Initial A01 recorder mislabeled working_tree text as main; provenance explicitly corrects branch identity with immutable actual patches/baseSHA. See ledger for review limits.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Khảo sát30/11/2026 · `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`. Read-only discovery; không chạy application/test/benchmark.

## Phân loại evidence

Existing historical evidence không đồng nghĩa application AFTER pass. VERIFIED dưới đây chỉ cho phép kiểm tra read-only đã thực hiện (CRC/checksums/XML/ancestry). OBSERVED record là nội dung report có sẵn, không phải test đã chạy lại. Planned evidence slots chưa tạo directory/file hay kết quả giả.

| ID dùng trong bộ docs | Artifact có thật | Mức xác minh / ý nghĩa |
|---|---|---|
|E-G3 |[G3 review](../G3/ARCHITECTURE_DECISION_REVIEW.md) + Git ancestors |VERIFIED decision/publication artifact nội bộ; không live PR approval |
|E-BEFORE-TEST |[G2.1 full suite summary](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md) |Historical baseline90-pass record; XML totals kiểm lại dưới đây |
|E-BEFORE-API |[G2.2 black-box](../../phase2/evidence/g2.2/2026-11-19/black-box/summary.md) |OBSERVED baseline API/Docker record, không integrated G5 |
|E-BEFORE-C |[G2.3 concurrency](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md) + c1/c2/c4 raw JSON cùng thư mục |OBSERVED historical runtime defect/guard; không rerun |
|E-BEFORE-Q |[G2.3 query](../../phase2/evidence/g2.3/2026-11-19/query/summary.md) + q1-order-listing.json |OBSERVED capturedSELECT4/8/23/53, không source inference đơn thuần |
|E-BEFORE-INTEL |[Locked aggregate](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md) / [JSON](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json) |OBSERVED official BEFORE group02/04/05; CRC/hash checked independent dưới đây |
|E-BRANCH-B |Cached B ref + [review](../Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |OBSERVED code/local-gate prose; raw runtime review PENDING |
|E-BRANCH-C |Cached C ref + [review](../Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |OBSERVED code/local-gate prose; raw runtime review PENDING |
|E-A/E-D/E-G5/E-AFTER/E-FINAL |PLANNED slots trong collection guide |PENDING, không có evidence AFTER đầy đủ ở tree khảo sát |

## Read-only verification trong khảo sát30/11

Parse 12 Surefire XML lịch sử: tests=90, failures=0, errors=0, skipped=0. VERIFIED tổng trong artifacts lịch sử, không chạy lại suite, không claim snapshot mới90 pass.

| ZIP hiện có | SHA256 checked | CRC | Nội bộ SHA256SUMS |
|---|---|---|---|
| [g25-before-20261121T081712Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T081712Z-evidence.zip) | `f38404aa04d631a8312a0570cb1a9584288ecbf1f6a0e0c26130125c444ad38d` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T103301Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T103301Z-evidence.zip) | `7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T144102Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T144102Z-evidence.zip) | `ed49c58fe9585661d1187385550db18292d5f1e69363194dec9b043f177fad77` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T145826Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T145826Z-evidence.zip) | `9379e5661e7fd292230f4abec109b8f29b5034fbb0c1e092b8f7e9d0b0a7a51f` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T151926Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T151926Z-evidence.zip) | `c2925ebc19f8d23dd242cdc12d8f2922631739dacf569b23b859ae1c9c0222cf` | OK | 62 checked,0 mismatch |

CRC/hash không tự xác minh benchmark semantic validity hoặc tất cả telemetry/comparator gates. Những kết luận semantic nhóm Intel theo existing locked report; không ghi đã rerun comparator/aggregator trong khảo sát30/11. AMD01/03 vẫn giữ riêng.

## Toàn bộ evidence documentation inventory

Các paths dưới tồn tại; việc liệt kê không cấp status PASS cho mọi nội dung. Early BLOCKED/PENDING và later recovery/remediation cùng được giữ, latest applicable record phải đọc theo ngày/scope/provenance.

| Artifact tài liệu | SHA256 |
|---|---|
| [docs/phase2/evidence/g2.1/2026-11-19/README.md](../../phase2/evidence/g2.1/2026-11-19/README.md) | `728b7a212c1d6d6fa052b4bcb59744db2beffab2ff33faa9ed2a1d8148306247` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/README.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/README.md) | `8ca1df675753d48966f87822baa75f8bc08274d4642f48a45c84ad92429c0c25` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/docker-environment.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/docker-environment.md) | `ae9221b2ffc4abce46f6b112a2fbc2d1d1ecbda604dd3ae750ee1b054eea043e` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md) | `d3f25025ee8bd6c559b2e4aa86e21519b3146b24f51f3aa9b55d1abd7d43f6b3` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/git-provenance.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/git-provenance.md) | `6adbff18a8223e668553bc8fbd05190b53e58251396c89075a73e486f1616b45` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/integration-database/summary.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/integration-database/summary.md) | `ba164caa8078627e243fdd9587ca0f6459da0f7e692eb73251b594428945115c` |
| [docs/phase2/evidence/g2.1/2026-11-19/full-suite/BLOCKED.md](../../phase2/evidence/g2.1/2026-11-19/full-suite/BLOCKED.md) | `5a30bcb1cf4b48d24aacf77e200fcfba4815245a5add47486bbe60da54a1c3d2` |
| [docs/phase2/evidence/g2.1/2026-11-19/integration-database/BLOCKED.md](../../phase2/evidence/g2.1/2026-11-19/integration-database/BLOCKED.md) | `11686d3c92a397627c4c40db23dc437acc206bcbb6a80718fd05faf0a764537d` |
| [docs/phase2/evidence/g2.1/2026-11-19/non-docker/summary.md](../../phase2/evidence/g2.1/2026-11-19/non-docker/summary.md) | `ab734d081f841b5fc8885e32c1299311a75aca94b4728183c4536a5cba409b35` |
| [docs/phase2/evidence/g2.2/2026-11-19/README.md](../../phase2/evidence/g2.2/2026-11-19/README.md) | `1d94b2a04e8e017feeecece462a9eebf76f10a43f8902d5b0f55aabe662f5685` |
| [docs/phase2/evidence/g2.2/2026-11-19/black-box/summary.md](../../phase2/evidence/g2.2/2026-11-19/black-box/summary.md) | `660c2dd1feccd83a82c6f6109ead1e7cb5c59434473fc2b2ff1ec00f2c3bc99f` |
| [docs/phase2/evidence/g2.2/2026-11-19/build/summary.md](../../phase2/evidence/g2.2/2026-11-19/build/summary.md) | `ac9e1189c83a45373ddcb14da22be16cb243828ae555be9805dfd3cf8435a5e2` |
| [docs/phase2/evidence/g2.2/2026-11-19/cleanup/summary.md](../../phase2/evidence/g2.2/2026-11-19/cleanup/summary.md) | `a76045cd1c8d5830f2e793687614dab22530d225f472a9cc5802a2059e9e4cc1` |
| [docs/phase2/evidence/g2.2/2026-11-19/database/summary.md](../../phase2/evidence/g2.2/2026-11-19/database/summary.md) | `01ea7f2bd7526d7bc75d24de0d0b5086334675485440636484d04397eb2fef63` |
| [docs/phase2/evidence/g2.2/2026-11-19/deployment-manifest.md](../../phase2/evidence/g2.2/2026-11-19/deployment-manifest.md) | `52aa64039c22bf5363abd022e62c8f4b892ebaea5b8fdf48a84ba99b3a41ddc8` |
| [docs/phase2/evidence/g2.2/2026-11-19/preflight.md](../../phase2/evidence/g2.2/2026-11-19/preflight.md) | `2ea2dcf99dc2ffdfee3ec2cfbb2d30a55397ac292b5ce147d7591aee3dbc0bdf` |
| [docs/phase2/evidence/g2.2/2026-11-19/provenance.md](../../phase2/evidence/g2.2/2026-11-19/provenance.md) | `b2046a7b4cbea3587699670537392dfdc38e5baf7c2b738ebf81df795e83d701` |
| [docs/phase2/evidence/g2.2/2026-11-19/startup/summary.md](../../phase2/evidence/g2.2/2026-11-19/startup/summary.md) | `3b0a22911c63f79c1f3c4dfb885e170d3e74f7d491d5732bb80b3c38ee8bbc94` |
| [docs/phase2/evidence/g2.3/2026-11-19/README.md](../../phase2/evidence/g2.3/2026-11-19/README.md) | `fe8cf2174e774154990787bc1d627dba848b3d700076c5a96bb2e77efb203f73` |
| [docs/phase2/evidence/g2.3/2026-11-19/cleanup/summary.md](../../phase2/evidence/g2.3/2026-11-19/cleanup/summary.md) | `dc1b6ce16e2d50f3ffe31e9e2d73bd41e0a32c03ddd2172912dbbdd47f2ee2a4` |
| [docs/phase2/evidence/g2.3/2026-11-19/concurrency/summary.md](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md) | `b24cf3fe9aa183baa52d1f2bfe06ce31c6ae6cdb4b5ad5db653fed2a3e7ec709` |
| [docs/phase2/evidence/g2.3/2026-11-19/environment/baseline-and-environment.md](../../phase2/evidence/g2.3/2026-11-19/environment/baseline-and-environment.md) | `3d2841b2e21097198b27c09004d23084bb742c9409d2587ba226ec10bc497901` |
| [docs/phase2/evidence/g2.3/2026-11-19/query/summary.md](../../phase2/evidence/g2.3/2026-11-19/query/summary.md) | `49cd6017e28ffac41e8f17b50ed4301f9bb815c92aeb4d91c40dc0e24a05c27c` |
| [docs/phase2/evidence/g2.4/2026-11-20/README.md](../../phase2/evidence/g2.4/2026-11-20/README.md) | `5b72996117d40ee61996066666efe5538c3bf72c834435d9514987104e099f10` |
| [docs/phase2/evidence/g2.4/2026-11-20/configuration-lock.md](../../phase2/evidence/g2.4/2026-11-20/configuration-lock.md) | `beab1087cca30d1c323cf0d00bdab968fbab44e9d817d1a6bfe65893dad99afb` |
| [docs/phase2/evidence/g2.4/2026-11-20/platform-decision.md](../../phase2/evidence/g2.4/2026-11-20/platform-decision.md) | `88f321d84a1d31cc06d798c688997e05c9c3abb6add1ba653d4c09ed990da2f0` |
| [docs/phase2/evidence/g2.4/2026-11-20/smoke-summary.md](../../phase2/evidence/g2.4/2026-11-20/smoke-summary.md) | `aa4108ed4ad5fcb3d57d67f6d92e1647e302e61e716c4a752a1e26cf2cc43658` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/README.md](../../phase2/evidence/g2.4-k/2026-11-20/README.md) | `605f359858bf4c4e595aa19f7b668ad69d0e97d640bc4781f55a8bd268b007b9` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/remediation/README.md](../../phase2/evidence/g2.4-k/2026-11-20/remediation/README.md) | `264e809291456961d25fede2ccfe39d90859d0df572c5d92d9d9becaa56bab69` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/static-validation.md](../../phase2/evidence/g2.4-k/2026-11-20/static-validation.md) | `06fc73e271fba294a5d0d4f4d9434321e467ef01ef0a1b3881d9a373c6069c51` |
| [docs/phase2/evidence/g2.4-k/2026-11-21/ACCEPTANCE.md](../../phase2/evidence/g2.4-k/2026-11-21/ACCEPTANCE.md) | `b09961f7b39f640280532dea511f3dc28caf792a9bfe51cd82ab0b9ddf596fe7` |
| [docs/phase2/evidence/g2.4-k/2026-11-21/proc-io/README.md](../../phase2/evidence/g2.4-k/2026-11-21/proc-io/README.md) | `49056d307637589c79e128ba80db34ab26bbe801dbf4c6003ef311c045d77b7e` |
| [docs/phase2/evidence/g2.5/2026-11-21/FINAL-RESET-RATE-LIMIT-REMEDIATION.md](../../phase2/evidence/g2.5/2026-11-21/FINAL-RESET-RATE-LIMIT-REMEDIATION.md) | `274c31def7e001582ff41061b292dbaaa988225acb52e4e903269b869369e5e2` |
| [docs/phase2/evidence/g2.5/2026-11-21/G2.5.2-LOCAL-ACCEPTANCE.md](../../phase2/evidence/g2.5/2026-11-21/G2.5.2-LOCAL-ACCEPTANCE.md) | `30d583ec44e443e4e717b776590e7bf214bcc6ab2e6c0361dab235b4f6f421f1` |
| [docs/phase2/evidence/g2.5/2026-11-21/VMRSS-REMEDIATION.md](../../phase2/evidence/g2.5/2026-11-21/VMRSS-REMEDIATION.md) | `86326fe91d291287b69ff59de95b6481648a5a9c60e5e8cd104dcd1d6ebab641` |
| [docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md) | `db60d0f8aee26e4898b70824b7c4ae6e000d84bc25573f509fe2ec999a1e3ac8` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-01/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-01/acceptance.md) | `9c86598785ed98a203aabd2fdb1cf6b0950aa3fc6923218218b75632938618b3` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-02/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-02/acceptance.md) | `834b3615ad805dbd1f95d176361a237dc4434e1a1817a8835c8f9c3ad38a407a` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-03/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-03/acceptance.md) | `43024ed3a9e2a63aa6fcdcf80c22e877875d114cf4dca0bec58fb05a3225daff` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-04/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-04/acceptance.md) | `b5b3789fec961659d2d013a916bc0f9ea26c1a80626efe38b0d644c548c7d221` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-05/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-05/acceptance.md) | `cec8c2085536dfed633e872a77475427ff9ba0900582d17c03e1eba59a010466` |

## Limitation / next action

Chưa verify live GitHub/CI/PR approvals; chưa có A/D runtime, full integrated/freeze hay AFTER official report. Huy cung cấp raw branch/integration reports; Hoàng collect theo guide khi dependencies mở. Evidence index chỉ đường đến artifact, không thay acceptance review.

## Hardening01/12 — evidence mới có thực

Evidence run [executionmetadata](hardening-20261201T061747Z/execution.json),[preflightreport](PREFLIGHT_EXECUTION_REPORT.md). Metadata mỗi recordedstep có EvidenceID/source SHA/cwd/working tree/environment/exact command/start/end/elapsed/exit/artifact/reviewerPENDING. Logs/XML redact credentials;XML bỏproperties nhưnggiữtest/failurestructure. BEFOREhistoricalZIPs không bị overwrite.

| Evidence ID / loại | Task liên quan | Actual result / artifact | Scope và reviewer |
|---|---|---|---|
|PF01…11 / preflightenvironment |A-01,D-01 readiness |Java17default→task-local21available,Wrapper/Docker/resources/portchecks;[ledger](hardening-20261201T061747Z/execution.json) |Khôngglobalinstall/configchange;reviewPENDING |
|PF12/PF13 / build+dependencies |A-01,D-01 preconditions |compile/testcompileexit0;resolved versions;[compile](hardening-20261201T061747Z/PF12-test-compile.log),[deps](hardening-20261201T061747Z/PF13-resolved-dependencies.log) |Khôngpackage/freeze/applicationacceptance |
|PF14 / currentbaseline |A-01,D-01;G5baselineinput |90/90 pass,0 failure/error/skip;[counts](hardening-20261201T061747Z/PF14-test-counts.json),[XMLdir](hardening-20261201T061747Z/PF14-surefire/) |MainexactSHA,no newA/Dimplementation;reviewPENDING |
|PF17-B / branchtests |reviewB-01…06,B-R01 |26 tests/1Archfailure;query8/service13 pass;[counts](hardening-20261201T061747Z/PF17-B-counts.json),[log](hardening-20261201T061747Z/PF17-branch-B.log) |BranchsnapshotEAF,noAintegration;Huy ownerfix/Hoàng review |
|PF17-C / branchtests |reviewC-01…06 |39 selectedtestsallpass;[counts](hardening-20261201T061747Z/PF17-C-counts.json),[log](hardening-20261201T061747Z/PF17-branch-C.log) |Notmain integratedorCmerge/signoff |
|PF21-B01 / expectedRED |reviewB-01 |8 invocations/3 failures;[counts](hardening-20261201T061747Z/PF21-B01-counts.json) |Before5323603,sizes5/20/50RED,denominatorretained |
|PF21-C01 / expectedRED |reviewC-01 |7 tests/2 failures;[counts](hardening-20261201T061747Z/PF21-C01-counts.json) |Beforebe286ed,reverse/cyclegateRED |
|PF19/PF20 / isolatedDBcapability |A-03 feasibility,notacceptance |MySQL8.4.13vendor3572,~125 ms,holder~3.5s,rollback/independentconnections;[result](hardening-20261201T061747Z/PF20-capability-result.json),[source](hardening-20261201T061747Z/CapabilityProbe.java.txt) |NativeJDBC+manualconverter,notapphint/query/HTTP;OD01NEEDS_APPROVAL |
|PF22/PF23 / staticbytecode |A-03 compatibility |MySQLDialect/Springtranslationlocalartifactinspection;[ledger](hardening-20261201T061747Z/execution.json) |Notruntimeapp generatedSQLproof |

ExistingE-BRANCH-B/Cparagraphsngày30/11“rawpending”làhistorical;PF17/PF21 bổ sungrawđộc lập. Integratedpost-mergeevidence/appA03/Dnewgates/G5freeze/officialAFTER vẫnPENDING. ExploratoryPF18logs khôngcaptureexecutiontimestamp,nêuNOT_CAPTURED,khôngtimedproof;PF22/23làrecordedstaticcommands. HashmanifestSHA256SUMS cho rawrun tạo sau validation,khôngbămthamchiếutới filechưa có nhưproof.

</details>

</details>

</details>

</details>
