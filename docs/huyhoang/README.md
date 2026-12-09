# Authorized G7 publication package — 2026-12-09T11:10:47.913685+00:00

This session explicitly authorizes publication of the existing **21-path** G7 package. The publication branch is `docs/hoang-g7-architecture-demo`, stacked on PR23 branch `docs/hoang-g6-evaluation` at `14e5d0f4ff26f0e657c86269613faea078e08faa`; PR23 is still OPEN and unaccepted. No Huy-owned changes or duplicate benchmark archives are included. Actual commit, PR, reviewer request, remote integrity and CI status are recorded in the PR description/transport receipt after verification, without a self-referential receipt commit.

**G7-01/G7-02/G7-08 remain REVIEW_READY, pending Huy acceptance.** Publication does not make them official DONE. G6-08/G6-12 remain PUBLISHED_PENDING_WORKFLOW_RECONCILIATION; G6-11 remains PREPARED_TECHNICAL_REVIEW_GATE_PENDING because G6-10 is not formally closed. G6-13 and downstream final G7 tasks remain externally gated. Rehearsal remains NOT_RUN. Nine actual predecessor approvals are not requested again or extended to new tasks.

The following preparation snapshot describes the package before this authorization. Its earlier “local/unpublished/authorization needed” statements are historical; successful transport is established only by the actual receipt. No application test, benchmark, rehearsal, source/test/harness change or official tracker edit is part of publication.

<details>
<summary>Pre-publication preparation snapshot — preserved verbatim</summary>

# Current Hoàng G7 handoff — 09/12/2026

**G7-01, G7-02 and G7-08: REVIEW_READY as local documentation deliverables**, not official DONE or accepted final G7 work. Their actual direct gates are open: four G4 merges for G7-01/G7-08, G5-07 for G7-02. G7-02 adds six frozen-source diagrams and all 20 exact approved ADR acceptance paragraphs in the RTM. G7-08 is a demo/Q&A runbook; actual rehearsal remains NOT_RUN and belongs to gated G7-10.

Remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`; local main `3db2a574525613d8b4a2a9e37427e84c219e52d2`. PR21 is OPEN/DRAFT at `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa` (same whole tree as approved S21); PR23 is OPEN at `14e5d0f4ff26f0e657c86269613faea078e08faa`, without Huy review. No source or benchmark evidence changed. G6-08/G6-12 remain **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**, with Huy acceptance pending. Nine prior approvals are not extended to G6-11.

G6-11 has a bounded prepared numerical review of 19 operation rows, with one retained P3 rounding note and no material numerical finding. Status **PREPARED_TECHNICAL_REVIEW_GATE_PENDING**; actual Hoàng decision is required after G6-10 reconciliation. G6-13 has no final owner publication and remains BLOCKED_EXTERNAL. G7-03/05/09/13 and remaining G7 reviewer responsibilities retain their exact external gates; quality/audit/emergency documents contain preparation only.

[Architecture report](G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md), [diagrams](G7/02_ARCHITECTURE_DIAGRAMS.md), [RTM](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md), [demo](G7/05_DEMO_SCRIPT.md), [Q&A](G7/06_DEFENSE_QA.md), [remaining reviews](Reviews/G6-11_G6-13_REVIEW_READINESS.md), [validation](Evidence/g7-execution-20261209/validation.json).

This local increment is not yet published. No official tracker or application changed. See the current completion matrix for all 69 responsibility rows.

<details>
<summary>Prior status snapshot — preserved verbatim</summary>

<!-- G6-CURRENT-20261209 -->
## G6 current checkpoint — 09/12/2026

This section supersedes older current-state prose below for G6 only. G5-01…07/M4 are DONE in the official tracker. G6 evidence is available; the remaining blocker is owner workflow reconciliation, not missing benchmark archives. No global ownership audit or task-count rewrite is performed.

| Scope | Current status | Required next action |
|---|---|---|
| Hoàng prerequisite review: G6-01/02/03/04/05/06/07/09/10 | HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION; RECOMMEND_APPROVAL | Nine actual Hoàng APPROVE decisions recorded; owner workflow reconciliation remains |
| Hoàng primary G6-08 | PUBLISHED_PENDING_WORKFLOW_RECONCILIATION | Open G6-03 gate; Huy reviews incident disposition |
| Hoàng primary G6-12 | PUBLISHED_PENDING_WORKFLOW_RECONCILIATION | Open G6-10 gate; Huy reviews 20-criterion evaluation |
| Official task status / publication | Unchanged by this package | Huy coordinates accepted statuses and stacked integration; no fabricated approval/DONE |

[Prerequisite review](Reviews/G6_PREREQUISITE_TECHNICAL_REVIEW.md) · [Incident candidate](G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) · [Correctness candidate](G6/02_CORRECTNESS_EVALUATION.md) · [20-criterion matrix](G6/03_ADR_ACCEPTANCE_MATRIX.md) · [Reviewer evidence](Evidence/g6-review-20261209/offline-review.json).

Three Intel official AFTER runs and one AMD incompatible attempt are preserved at immutable PR21 head `7f8571106825d72d71e02e975380afe538b12362`. Local main remains `3db2a57`; remote main is `b24b03c` after PR22 integrated the PR20 runs. PR21 remains draft. Frozen application remains `780193d` / JAR `75cb655…`; these identities are not publication heads. No code, test, harness, workload, frozen artifact or official tracker changed. No new runtime campaign. G7 is not finalized.


## Actual approval checkpoint — 2026-12-09

Nguyễn Văn Huy Hoàng explicitly approved all nine prerequisite scopes at S19/S20/S21; [decision record](Evidence/g6-review-20261209/human-approvals.json) contains full SHAs, exact task titles/criteria, retained findings and the actual recording date. No reapproval is requested for these unchanged scopes, and no GitHub APPROVED event is invented. This package publishes the approvals; actual remote verification is recorded in the PR receipt. The owner tracker/integration is not changed here. Status: **PUBLISHED_PENDING_WORKFLOW_RECONCILIATION**; Huy primary acceptance remains pending. PR22 is now merged into main; PR21 remains draft with an ancestry-only head update and identical reviewed tree.


## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.

<details>
<summary>Historical snapshots preserved verbatim</summary>

> **Independent completion 2026-12-06T16:47:30.897085+00:00:** [G5-02 technical review](Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 technical review](Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) complete, both RECOMMEND_APPROVAL / TECHNICAL_REVIEW_COMPLETE_PENDING_HUMAN_DECISION. G7-01/08 permitted pre-drafts complete; final G6/frozen source/rehearsal pending. Existing G5-01/03/06 remain technically complete/local-only, evidence unchanged. Current69 classes A36/C5/D2/F26; official36 unchanged, technical deliverables41, immediate independent next actions0. [Current matrix](FINAL_TASK_COMPLETION_MATRIX.md), [publication/handoff](G5/07_REVIEWER_HANDOFF.md). No tracker/ADR/source change, new application test, human approval or Git publication. Earlier remaining-independent-work statements below are historical.

> **Current G5 execution 2026-12-06T08:29:30.110918+00:00:** [Actual package g5-20261206T082051Z-6df3d9](Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md), tested `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`. G5-01 **275/275 PASS**, G5-03 **45/45 eligible C1 PASS** with C2/C4/NOWAIT/required DB checks, G5-06 **NO_FIX_NEEDED (tested scope)**; all **REVIEW_READY**, Huy decision pending. Environment blocker resolved through copied JDK21 + authorized elevated Docker, without system security changes. Earlier G5 NOT_RUN/NO_GO/candidate-only statements below are historical. Remaining: Huy-owned G5-02/04/05 evidence, human review and G5-07; no tracker update/freeze/AFTER or source change. [RTM26](Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json).

> **G5 documentation update 06/12/2026:** Remote main2e1d54b đã tích hợp A+B+C+D (PR9/10); các current-state claims cũ bên dưới là historical đối với G5. Dùng [G5 master](G5/00_MASTER_EXECUTION_PLAN.md), [readiness](G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md), [reviewer packet](G5/07_REVIEWER_HANDOFF.md), [execution prompts](G5/08_EXECUTION_PROMPTS.md). Official G5 chưa được chạy trong phiên này; active environment NO_GO.

# ByteMe Phase2 — tài liệu và điểm tiếp tục của Hoàng

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Điểm vào thống nhất, trạng thái đúng source và bàn giao bước còn lại

**Phạm vi / Task IDs:** Documentation finalization; không acceptance · 30 primary +39 reviewer tasks.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Trạng thái hiện hành và mức độ kết luận

| Workstream | Actual implementation / integration | Verification áp dụng | Official boundary |
|---|---|---|---|
| G3 | ADR-001…004 ACCEPTED, plans APPROVED; publication PR4/db39c50 | Decision và publication record | G3-01…04 DONE; không suy implementation accepted |
| G4-A | Actual source f81378c, merge c63ece3 vào main trước B; branch tên chuẩn A vẫn b10fbe6 | Historical A164/164;45 attempts/45 eligible/45 PASS trên A patch;13/13 archived source hashes match f81378c | A09 DONE theo one-time PR6 decision; A01 …08 TODO, OD01/proof-scope disposition chưa rõ riêng |
| G4-B | ce68896 repository pagination wrapper; 3398fb1 →PR7merge 553e9fc; main chứa A+B | SOURCE_FIX_VERIFIED — RUNTIME_RETEST_PENDING độc lập trên current head; owner narrative ghi 135/175, raw exact-head 175 chưa có trong artifacts đã kiểm | B07 / B08 DONE; B09 IN_PROGRESS dù merge đã có; cần actual PR7 review/CI record, không tự đổi tracker |
| G4-C | Remote245eed6 contains C0e8f9d0 after A+B | Existing CI193PASS, human Hoàng technical approval received post-merge | Official tracker unchanged; actual decision recorded; CP3 local gate opened |
| G4-D | Local candidate on245eed6 + final D patch; original dirtyD preserved | Final275/275 PASS; D82/Arch7/Auth8/A61/NOWAIT4/B8 | D07 REVIEW_READY; Huy review/authorized publication and merge pending; no official G5 |
| G5 | Pre-integration campaign đã có; official A+B+C+D chưa có | Old45 rounds không thay official integrated campaign | G5 tasks TODO, không freeze |
| G6/G7 | Runbooks/reports/RTM chuẩn bị được từ evidence hiện có | No frozen AFTER group/minimum gate, no rehearsal/receipt | Final evidence/approval/package/submission PENDING |

Observation Git dùng live `git ls-remote --heads origin`, không fetch: live main 553e9fc, B 3398fb1, C 8d4dc39. Cached B eaf2597 là STALE. Không giả định unpublished changes của Huy. Ancestry f81378c → c63ece3 → ce68896 → 553e9fc đã kiểm; C 8d4dc39 không ancestor main. Không unresolved index conflict được quan sát.

## Điều hướng và cách tiếp tục

1. [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md): một nơi tổng hợp69 tasks, official tracker status riêng với local/integrated/acceptance.
2. [Readiness](05_IMPLEMENTATION_READINESS_GATE.md) và [critical path](03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md): predecessor theo canonical tracker, không tự mở task bằng historical PASS.
3. [Remaining execution playbook](07_CODING_EXECUTION_PLAYBOOK.md):8 checkpoints có input, commands, stop conditions và execution prompts; chưa thực thi.
4. [Reviewer/integration handoff](FINAL_REVIEW_AND_INTEGRATION_HANDOFF.md): Huy review source/patch/evidence nào, việc nào Hoàng/Huy/cả hai.
5. [Evidence index](Evidence/EVIDENCE_INDEX.md): source/patch/checksum/UTC/result/limitations; raw manifests giữ nguyên.
6. [Documentation completion và validation](FINAL_DOCUMENTATION_COMPLETION_REPORT.md): audit inventory,69 task coverage, links/Mermaid/source-drift/scope results và final verdict.
7. [Context report](../../G4D_IMPLEMENTATION_CONTEXT_REPORT.md): khảo sát bổ sung, không thay canonical requirements/approval. [G4-D shared Auth runbook](G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md) là hướng dẫn thực thi D05 / D06 ưu tiên.

**Việc tiếp theo:** Hoàng có thể bàn giao static B review và D patch/evidence ngay. Huy cần tích hợp C lên A+B, cấp C05 / C06 new-head proof/actual review và C07 merge. Sau base đó, Hoàng tích hợp đúng D-owned Auth setup, chạy D/C+impacted A/B cùng source, Huy review D, authorized merge D cuối, rồi official G5→freeze→G6→G7. Phiên documentation này không authorise code/Git/runtime checkpoint.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Bộ tài liệu thực thi Phase2 — Nguyễn Văn Huy Hoàng

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Implementation 01/12/2026:** A-01 và D-01 đã có test code và runtime BEFORE evidence; cả hai **REVIEW_READY**, chưa ACCEPTED. Xem [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) để tiếp tục. A workspace là `feature/g4-a-pessimistic-locking`; D nằm ở worktree riêng `/home/hoang/ByteMe-phase2-worktrees/g4-d`. Không có production change, commit hoặc merge. Các snapshot hardening bên dưới được giữ như lịch sử.

Bổ sung duy nhất một tài liệu điều phối: `IMPLEMENTATION_EXECUTION_LOG.md`, ghi cả 69 task, kết quả thật, reviewer handoff và resume. Raw evidence mới nằm trong `Evidence/implementation-20261201T080424Z/`; không thay evidence cũ.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Khảo sát30/11/2026 (Asia/Ho_Chi_Minh), branch `main`, SHA `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Hardening01/12: audit/update docs, preflight compile/tests và isolated capability checks; generated artifacts trong ignored `target/`, tài liệu/evidence trong `docs/huyhoang/`.
> Không sửa production/test/schema/POM/CI/official docs; có chạy baseline/snapshot tests cô lập; không official benchmark, commit/push/PR/merge/rebase/checkout hoặc đổi tracker/roadmap/ADRs.

## Cách sử dụng

Bắt đầu với [master plan](00_MASTER_EXECUTION_PLAN.md), [ownership](01_TASK_OWNERSHIP_MATRIX.md), [gap analysis](02_CURRENT_STATE_AND_GAP_ANALYSIS.md), [dependencies](03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md), [risk/blockers](04_RISK_AND_BLOCKER_REGISTER.md). Sau đó đọc runbook A/D trước application change, review B/C trước integration, G5 trước freeze, G6 trước kết luận, G7 trước demo/nghiệm thu. [Discovery](DISCOVERY_SNAPSHOT.md) định danh source/branch; [evidence index](Evidence/EVIDENCE_INDEX.md) chỉ artifact thật; [RTM](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) nối requirement→task→ADR→design→source→test→evidence→result.

Nguồn chính thức vẫn [TASK_TRACKER](../phase2/TASK_TRACKER.md), [workflow](../phase2/GIT_WORKFLOW.md), [ADRs](../phase2/03_ARCHITECTURE_DECISIONS.md) và approved plans. Bộ này bổ sung phân tích/cách thực thi, không nhân bản hay thay thế decision. Acceptance từng hàng được giữ trong gap cards/RTM để kiểm đủ điều kiện, không đánh dấu task hoàn thành theo số tài liệu.

## Kết quả hardening hiện hành — 01/12/2026

- [Readiness gate](05_IMPLEMENTATION_READINESS_GATE.md): **G4-A-01 và G4-D-01 READY cho test-only**; không mở A-02/A-03 hoặc G5–G7 bằng templates. Hai task B01/C01 có thể review-only với conditions; official ownership/status giữ nguyên.
- Java mặc định17, process baseline dùng task-local Temurin21.0.12.1 từ image sẵn có. Compile/test-compile exit0; **main:90/90 tests pass**, gồm ba MySQL Testcontainers suites. Không cài package hệ thống/đổi global config.
- Snapshot B **26 tests/1 ArchUnit failure**, xác nhận B-R01 PageRequest.of trong OrderService.list; query8/service13 pass. Snapshot C **39/39 selected tests pass**. BEFOREB01(8/3RED) và C01(7/2RED) có raw evidence độc lập, không checkout branch.
- MySQL8.4.13 NOWAIT JDBC capability: vendor3572 khi holder giữ khóa, independent connections/rollback/timeline verified; **không là app G4-A-03 proof**. Budget<1s/holder>3s vẫn NEEDS_APPROVAL của Huy/team.
- 30 primary/39 reviewer/69 task coverage giữ; task-specific acceptance mới vẫn PENDING theo dependency. B/C chưa merge main, A/D chưa production implementation, chưa integrated freeze/official AFTER.
- Deadline merge02/12 là ngày mai so với current01/12; forecast55,5–90h Hoàng + waits không có cơ sở cam kết trong1–2ngày. [OD06](06_OPEN_DECISION_REGISTER.md) yêu cầu điều phối, không tự đổi dates/cắt criteria.

[Actual preflight report](Evidence/PREFLIGHT_EXECUTION_REPORT.md) có commands/timestamps/exits/source/rawXML; [hardening report](DOCUMENTATION_HARDENING_REPORT.md) có19 findings,16 preparation gaps resolved,3 approval/owner/coordination actions còn mở. Documentation coverage không đồng nghĩa implementation acceptance.

## Quy ước trạng thái

| Nhãn nội dung | Ý nghĩa |
|---|---|
|VERIFIED |Có bằng chứng đúng phạm vi phép kiểm đã nêu; ví dụ checksum hoặc ancestry, không tự mở rộng sang runtime |
|OBSERVED |Đọc trực tiếp source/artifact; branch-only luôn ghi ref/SHA |
|PLANNED |Thiết kế/command/test-case/artifact đề xuất chưa implement/execute |
|PENDING |Chờ implementation/evidence/decision; placeholder không là file đã tồn tại |
|BLOCKED |Prerequisite cụ thể chưa đủ, không tự sửa tracker status |
|INCONCLUSIVE |Evidence thiếu/khác protocol, chưa đủ kết luận; không bằng PASS |

Assessment task dùng NOT_STARTED/PARTIALLY_IMPLEMENTED/IMPLEMENTED_UNVERIFIED/VERIFIED/BLOCKED/NEEDS_REVIEW/NOT_APPLICABLE; glossary không có nghĩa mọi trạng thái đều phải có task. NEEDS_REVIEW dùng B/C code đã thấy nhưng chưa xác minh/gates sau integration. Acceptance PASS/FAIL chỉ khi đủ evidence; hiện mọi AFTER criterion PENDING/INCONCLUSIVE.

## Cấu trúc và mục đích từng file

Giữ46 tài liệu ban đầu, chỉ thêm5 tài liệu tổng hợp cho hardening. Hardening có51 Markdown; execution thêm ledger thành52 Markdown. Raw logs/XML/JSON là evidence, không tài liệu để tăng số lượng. Danh mục dưới chỉ điều hướng; readiness và acceptance xem gate/RTM, không suy từ file tồn tại.

| File | Mục đích | Task/phạm vi |
|---|---|---|
| [00_MASTER_EXECUTION_PLAN.md](00_MASTER_EXECUTION_PLAN.md) | Kế hoạch thực thi tổng thể | 30 primary +39 reviewer; critical path |
| [01_TASK_OWNERSHIP_MATRIX.md](01_TASK_OWNERSHIP_MATRIX.md) | Ownership matrix — 30 primary và 39 reviewer | 69 task ownership |
| [02_CURRENT_STATE_AND_GAP_ANALYSIS.md](02_CURRENT_STATE_AND_GAP_ANALYSIS.md) | Current state và gap analysis | 30 primary cards và reviewer gaps |
| [03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md](03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md) | Dependency và critical path | 69 tasks/123 dependencies |
| [04_RISK_AND_BLOCKER_REGISTER.md](04_RISK_AND_BLOCKER_REGISTER.md) | Risk, blocker và discrepancy register | Risks/blockers/discrepancies |
| [05_IMPLEMENTATION_READINESS_GATE.md](05_IMPLEMENTATION_READINESS_GATE.md) | Implementation Readiness Gate — per task | 69 task GO/NO-GO |
| [06_OPEN_DECISION_REGISTER.md](06_OPEN_DECISION_REGISTER.md) | Open Decision Register — hardening01/12/2026 | OD01…08 |
| [07_CODING_EXECUTION_PLAYBOOK.md](07_CODING_EXECUTION_PLAYBOOK.md) | Coding Execution Playbook — prompts sẵn dùng khi gate mở | 8 checkpoints A/D/G5 +G5–G7 contracts |
| [DISCOVERY_SNAPSHOT.md](DISCOVERY_SNAPSHOT.md) | Repository discovery snapshot | Repository/source/test/Git snapshot |
| [DOCUMENTATION_HARDENING_REPORT.md](DOCUMENTATION_HARDENING_REPORT.md) | Documentation Hardening Report | 46-document audit/19 findings |
| [Evidence/EVIDENCE_COLLECTION_GUIDE.md](Evidence/EVIDENCE_COLLECTION_GUIDE.md) | Hướng dẫn thu thập evidence | Reproducible evidence procedure |
| [Evidence/EVIDENCE_GAP_REGISTER.md](Evidence/EVIDENCE_GAP_REGISTER.md) | Evidence gap register | Evidence gaps/closure |
| [Evidence/EVIDENCE_INDEX.md](Evidence/EVIDENCE_INDEX.md) | Evidence index và provenance | Historical/static/preflight/runtime evidence |
| [Evidence/PREFLIGHT_EXECUTION_REPORT.md](Evidence/PREFLIGHT_EXECUTION_REPORT.md) | Preflight execution report — actual results | Actual environment/build/tests/capability |
| [G3/ARCHITECTURE_DECISION_REVIEW.md](G3/ARCHITECTURE_DECISION_REVIEW.md) | G3 — đối chiếu quyết định và publication | G3 |
| [G4-A/01_CONCURRENCY_PROBLEM_ANALYSIS.md](G4-A/01_CONCURRENCY_PROBLEM_ANALYSIS.md) | Phân tích race và invariants | G4-A-01, G4-A-04, G4-A-05, G5-03 |
| [G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md](G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md) | Thiết kế pessimistic locking | G4-A-02, G4-A-03, G4-A-04, G4-A-05 |
| [G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md](G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md) | Lock graph và transaction design | G4-A-04, G4-A-05, G4-A-06 |
| [G4-A/04_IMPLEMENTATION_PLAN.md](G4-A/04_IMPLEMENTATION_PLAN.md) | Kế hoạch triển khai A theo task | G4-A-01, G4-A-02, G4-A-03, G4-A-04, G4-A-05, G4-A-06, G4-A-07, G4-A-08, G4-A-09 |
| [G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md](G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md) | Đặc tả kiểm thử concurrency | G4-A-01, G4-A-03, G4-A-08, G5-03 |
| [G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md](G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md) | MySQL NO_WAIT runtime proof | G4-A-03; prerequisite G4-A-04/G4-A-05 |
| [G4-A/07_CONFLICT_HANDLING_API_CONTRACT.md](G4-A/07_CONFLICT_HANDLING_API_CONTRACT.md) | Conflict handling và API contract | G4-A-07; G4-A-03/G4-A-08 |
| [G4-A/08_REGRESSION_AND_ACCEPTANCE_PLAN.md](G4-A/08_REGRESSION_AND_ACCEPTANCE_PLAN.md) | Regression và acceptance A | G4-A-08; G5-01/G5-03; G6-12 |
| [G4-A/09_PR_REVIEW_CHECKLIST.md](G4-A/09_PR_REVIEW_CHECKLIST.md) | Checklist review và handoff A | G4-A-09; Huy G4-B-07 |
| [G4-D/01_AUTHORIZATION_BASELINE.md](G4-D/01_AUTHORIZATION_BASELINE.md) | Authorization baseline | G4-D-01 |
| [G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md](G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md) | Thiết kế default-deny | G4-D-02, G4-D-04 |
| [G4-D/03_ENDPOINT_ROLE_MATRIX.md](G4-D/03_ENDPOINT_ROLE_MATRIX.md) | Ma trận phân quyền 18 endpoint | G4-D-01, G4-D-03; G5-02 |
| [G4-D/04_IMPLEMENTATION_PLAN.md](G4-D/04_IMPLEMENTATION_PLAN.md) | Kế hoạch triển khai D | G4-D-01, G4-D-02, G4-D-03, G4-D-04, G4-D-05, G4-D-06, G4-D-07 |
| [G4-D/05_SECURITY_TEST_SPECIFICATION.md](G4-D/05_SECURITY_TEST_SPECIFICATION.md) | Đặc tả security tests | G4-D-01, G4-D-03, G4-D-04, G4-D-06 |
| [G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md](G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md) | Auth regression và tích hợp C/D | G4-D-05, G4-D-06, G4-D-07; review G4-C-05/G4-C-06/G4-C-07 |
| [G4-D/07_PR_REVIEW_CHECKLIST.md](G4-D/07_PR_REVIEW_CHECKLIST.md) | PR review D | G4-D-07; G4-D-06 |
| [G5/01_FULL_REGRESSION_PLAN.md](G5/01_FULL_REGRESSION_PLAN.md) | Full regression trên integrated SHA | G5-01; review G5-02/G5-04/G5-05 |
| [G5/02_CONCURRENCY_VERIFICATION_PLAN.md](G5/02_CONCURRENCY_VERIFICATION_PLAN.md) | Concurrency verification tích hợp | G5-03; G4-A-08; G6-12 |
| [G5/03_FIX_AND_RETEST_PROCEDURE.md](G5/03_FIX_AND_RETEST_PROCEDURE.md) | Fix và focused retest | G5-06 |
| [G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md](G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md) | Code Freeze review | Reviewer G5-07; G5-01/G5-03/G5-06 |
| [G6/01_BENCHMARK_INCIDENT_PROCEDURE.md](G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) | Benchmark incident support | G6-08; reviewer G6-01…07/G6-09/G6-10/G6-11/G6-13 |
| [G6/02_CORRECTNESS_EVALUATION.md](G6/02_CORRECTNESS_EVALUATION.md) | Phương pháp đánh giá correctness và comparability | G6-12; G6-08; reviewer G6-10/G6-11/G6-13 |
| [G6/03_ADR_ACCEPTANCE_MATRIX.md](G6/03_ADR_ACCEPTANCE_MATRIX.md) | Bốn ADR — acceptance ledger | G6-12; G7-03/G7-05 |
| [G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md](G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md) | Báo cáo cải tiến kiến trúc | G7-01, G7-03; G6-12 |
| [G7/02_ARCHITECTURE_DIAGRAMS.md](G7/02_ARCHITECTURE_DIAGRAMS.md) | Sơ đồ As-Is và To-Be | G7-02; G7-01/G7-03 |
| [G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) | Requirements Traceability Matrix | G7 |
| [G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md](G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md) | Quality attributes — assessment có giới hạn | G7-05; G6-12 |
| [G7/05_DEMO_SCRIPT.md](G7/05_DEMO_SCRIPT.md) | Kịch bản demo và fallback | G7-08; reviewer G7-10 |
| [G7/06_DEFENSE_QA.md](G7/06_DEFENSE_QA.md) | Câu hỏi vấn đáp và câu trả lời có căn cứ | G7-08; reviewer G7-10 |
| [G7/07_FINAL_ACCEPTANCE_CHECKLIST.md](G7/07_FINAL_ACCEPTANCE_CHECKLIST.md) | Final acceptance và requirements audit | G7-09; reviewer G7-11/G7-12 |
| [G7/08_EMERGENCY_SUBMISSION_PROCEDURE.md](G7/08_EMERGENCY_SUBMISSION_PROCEDURE.md) | Emergency submission support | G7-13; reviewer G7-12 |
| [README.md](README.md) | Bộ tài liệu thực thi Phase2 — Nguyễn Văn Huy Hoàng | Điều hướng toàn bộ tài liệu |
| [Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md](Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) | Cross-phase review checklist | Reviews |
| [Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) | Review G4-B — two-step fetching | Reviews |
| [Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) | Review G4-C — dependency boundaries | Reviews |
| [IMPLEMENTATION_EXECUTION_LOG.md](IMPLEMENTATION_EXECUTION_LOG.md) | Local state, test results, review handoff, resume |69 Task IDs; A01/D01 executed |
| [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | Documentation self-review và validation | Hardening + execution validation |

## Việc tiếp theo

1. Hoàng bắt đầu A-01 và D-01 khi application work được yêu cầu; ưu tiên A-02→A-03 NO_WAIT proof trước A-04/A-05.
2. Huy xử lý B-R01 và cung cấp integrated B/C reports sau rebase, tiếp tục đúng ownership; Hoàng review, không tiếp quản code.
3. A integration/gate/cross-review/merge → B rebase/gate/merge → C rebase/gate/merge → D shared integration/gate/merge.
4. G5 full/concurrency/API/query/security/Docker/fix/freeze → Huy official AFTER → Hoàng bốn-ADR evaluation → G7 finalization/rehearsal/acceptance/package/submission.

Nếu hint0 không đúng MySQL hoặc cần đổi policy/ownership, ghi failure và mở architecture/coordination review; không tự đổi approved architecture. Nếu minimum AFTER thiếu, final report ghi NOT_MET/INCONCLUSIVE và vẫn hoàn thành nghĩa vụ báo cáo/nộp đúng hạn. [Validation report](VALIDATION_REPORT.md) phân biệt documentation coverage với task completion.

</details>

</details>

</details>

</details>
