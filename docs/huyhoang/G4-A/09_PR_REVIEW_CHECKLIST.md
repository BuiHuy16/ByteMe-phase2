# A reviewer package và reconciliation

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Huy có exact source/diff/tests/decisions/commands

**Phạm vi / Task IDs:** A already merged; check list not new approval · A09; review B07; A01 …08.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current implementation và evidence boundary

A đã vào main qua f81378c → c63ece3 trước B; branch tên chuẩn `feature/g4-a-pessimistic-locking` vẫn b10fbe6 không phải actual implementation head. [A08-full-regression.json](../Evidence/deferred-20261201T103453Z/A08-full-regression.json) ghi 164/164 PASS trên base b10fbe6 +patch SHA f4385276 …;13/13 archived source hashes khớp f81378c. Main hiện A+B khác3 shared files do B, nên old A PASS không là new integrated proof. A09 DONE theo canonical PR6one-time decisionbasis; A01 …08 TODO, OD01/ A03 scope chưa có disposition riêng rõ ràng. Không cần implement lại A; cần review/reconciliation/official integrated verification.

## Source/test/evidence packet

- Actual A commit f81378c and merge c63ece3; read `git show --stat f81378c` and `git diff b10fbe6 f81378c -- src/main src/test` without checking out. Complete A patch [A08-full-regression.patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch) includes new tests; archived 13 source hashes match published A13 /13.
- Review Cart/Food/Orderrepositoryannotations/hint0, CartService.getItemsForCheckoutLocked, FoodService.reserveStocks / releaseStocks /admin paths, OrderService create/cancel/ updateStatus / moveTo; noBlistmethodsclaimedA-owned.
- Tests RepositoryNowaitIntegrationTest, OrderConcurrencyIntegrationTest, FoodBatchStockTest, OrderMutationBatchTest, impacted FoodService / OrderService /Web/Integration; [A08-full-regression-surefire](../Evidence/deferred-20261201T103453Z/A08-full-regression-surefire) and45roundcampaignactualstates.
- Decisions OD01numericbudget/ A03 scope pending explicit disposition; actualPR6one-time exception iscanonicaldecisionbasis for A09 DONE, notGitHubapproval. PR6recordreview=[] and technical review no clear correctness defect muststayaccurate.

## Huy review check list (pending unless existing record says otherwise)

- [ ] Lock graph Cart/Order→Food AS C, no Food→Cart/Order path, outer transactions/proxies/default isolation correct.
- [ ] Batch validate-all-before-mutate/overflow/inactive release and item ordering preserved.
- [ ] SQLNOWAIT/typed cause/marker rollback/real HTTP 409/no-store/no autoretry evidence applicable.
- [ ] Original failures/invalid measurement retained and corrected reason clear; eligiblecampaignexact45/disjointconnections/actualoverlap/final DB.
- [ ] Scope/source/test hashes an dB preservation verified; A09 DONE record notunrelatedapprovalwaiver.
- [ ] ActualOD01/ A03 decision recorded; A01 …08/M2officialreconciliation by authorized owner/workflow, notthisdocument.

Reproduction commands in [CP5/CP6](../07_CODING_EXECUTION_PLAYBOOK.md); don'trerunoldbaselineorredoAproduction. Current main shared 3 files need new combined proof after C/D. Source/executableidentity remains separatefromdoccommitSHA.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Checklist review và handoff A

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-09; Huy G4-B-07. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Review package cần chuẩn bị

Task summary, base/head full SHA, scoped diff, required gates/results, raw evidence links, known failures/limitations, reviewer và merge prerequisites. Đợt docs không tạo PR, commit, push hoặc approval.

- [ ] A-08 technical acceptance và B-07 cross-review có evidence thật; Huy review lock graph, conflict semantics và shared ownership.
- [ ] Cart lock trước items; Order lock trước transition; Food IDs distinct ASC trên mọi writer; no inverse path.
- [ ] Hint0 trên từng locking query có MySQL proof, không chỉ annotation.
- [ ] Same-cart≤1 commit, admin no lost update, cancel no double release; all-before-mutate và rollback được chứng minh.
- [ ] Transactions REQUIRED/DEFAULT, không retry/external IO, snapshots/order và existing business codes giữ nguyên.
- [ ] Chỉ A-owned mutation methods/tests; OrderService.list và B queries không bị sửa; không whole-file formatting.
- [ ] OpenAPI chỉ sửa conflict gaps có thật, no-store/no vendor leak; success schema không đổi.
- [ ] Required unit/web/MySQL/regression results gắn cùng SHA; failure/skip không bị che.
- [ ] Không schema/index/version/benchmark locks/BEFORE changes.
- [ ] Approval thật, CI/local required gates đủ, merge A trước B, merge SHA ghi lại theo workflow khi được yêu cầu.

## Handoff cho B

Cung cấp integrated A SHA, locking methods/signatures, shared-import/test setup changes và targeted A command/evidence. B owner rebase và preserve A. Hoàng review B sau rebase; merge acceptance không đồng nghĩa official W2 performance đã pass. Reviewer decision hiện PENDING.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — readiness và evidence mới

Main source không đổi so với snapshot30/11; [preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) ghi baseline thực tế, không là AFTER acceptance. G4-A-01 có harness blueprint không production hook; classification Expected RED / Unexpected PASS / harness / infrastructure / missing overlap nằm trong [test spec](05_CONCURRENCY_TEST_SPECIFICATION.md). Không ép tests fail hoặc dùng compile failure làm race evidence.

GO/NO-GO theo [per-task gate](../05_IMPLEMENTATION_READINESS_GATE.md), approval pending ở [decision register](../06_OPEN_DECISION_REGISTER.md). Reviewer cần test-only isolation, exact transaction timeline, approved no-wait budget, actual outer rollback, source/Surefire provenance; không đồng nhất baseline90 pass với correctness sau implementation.


## Concrete PR/commit proposal — chưa publish

**PR title:** Serialize checkout and stock mutations with MySQL NOWAIT locks.

**Proposed body:** Concurrent checkout and admin stock updates could oversell or lose stock changes; same-cart contention could return500. This change locks the cart snapshot, locks distinct Food IDs ascending, validates the complete reservation/release batch before mutation, and serializes Order transitions in the existing outer transaction. Typed conflicts preserve409 CONCURRENT_UPDATE/no-store without automatic retry; success DTOs and ownership rules remain unchanged.

Validation:164/164 full A tests pass,including45eligible actual-overlap C1 rounds,C2/C4,rollback,real Cart/Food/admin/Order conflict routes,reversedmulti-food carts and concurrentcancellation. Actual repository NOWAIT SQL/typed3572 translation and rollback verified;elapsed/proof-scope acceptance remains provisional pendingHuy. See current executionledger for exact baseSHA,uncommittedpatch hashes and rawartifacts. This is local A evidence,not integrated/frozen/performance acceptance; B07cross-review and official A-first merge remainpending.

**Planned commit slices** (proposals only; reviewer determines clean boundaries before any commit):

- `test(concurrency): add transactional overlap harness [G4-A-01]`
- `feat(concurrency): add no-wait repository locks [G4-A-02]`
- `test(concurrency): prove repository NOWAIT and rollback [G4-A-03]`
- `feat(concurrency): lock checkout cart snapshots [G4-A-04]`
- `feat(concurrency): reserve and release stock in batches [G4-A-05]`
- `feat(concurrency): serialize order mutations [G4-A-06]`
- `docs(api): describe no-wait conflict semantics [G4-A-07]`
- `test(concurrency): verify invariants and full regression [G4-A-08]`

Do not stage the whole currentworktree into one claimedtaskcommit: current untrackedconcurrencyfile combines test-first/finalassertions; use preserved BEFOREpatches and reviewed scopedpatches to choose coherent slices. No commitSHA/PRnumber/approval exists yet.

</details>
