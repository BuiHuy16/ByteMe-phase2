# Ready-to-use G5 execution prompts

Prepared06/12/2026. **Not executed in this documentation session.** Copy one prompt into a separately authorized execution session. Paths are relative to repository root. Every prompt preserves official tracker/ADRs/ownership and existing dirty worktrees. No automatic commit/push/merge/rebase/approval/freeze.

## Prompt A — Execute G5-01

```text
Thực hiện G5-01 trong /home/hoang/ByteMe-phase2, Hoàng owner/Huy reviewer.
Đọc AGENTS.md, official TASK_TRACKER/GIT_WORKFLOW/approved ADRs từ remote main
thực tế; đọc docs/huyhoang/G5/00_MASTER_EXECUTION_PLAN.md,01_FULL_REGRESSION_PLAN.md,
04_CODE_FREEZE_REVIEW_CHECKLIST.md,05_EVIDENCE_COLLECTION_SPECIFICATION.md và
06_TEST_INVENTORY_AND_TRACEABILITY.md. Không dùng local main553e9fc làm current.
Revalidate remote main (snapshot trước là2e1d54b), bốn merge/acceptance prerequisites,
CI/reviewer records, branch/source/main/test/config identity và existing worktrees.
Bảo toàn mọi local change. Dùng fresh isolated clean checkout của integrated source;
không pull/checkout/reset/clean/stash/merge/rebase existing worktrees. Nếu cần tạo
isolated clone/network/Docker access, dùng approval cơ chế môi trường khi bắt buộc.
Reconcile Huy test/huy-g5 run package nếu được cung cấp; không suy branch tồn tại
là acceptance. Preflight Java21/wrapper/dependencies/Docker/disposable MySQL8.4,
isolation/ports/resources/test keys; không shared/production DB. Thiếu prerequisite
thì BLOCKED, ghi evidence và dừng dependent execution, không nới acceptance.
Tạo unique evidence run và source/protocol metadata trước khi chạy. Chạy full
Maven verify đúng01, không selector/skip/profile bỏ sót; không benchmark. Lưu argv,
UTC/exit/log/XML/dumps/all raw JSON/SQL/DB; full suite đã có45 repetitions C1.
Reconcile inventory từ actual source và XML; current static21 classes/140 methods/
275 invocations chỉ là prediction, không hardcode khi source đổi. Giữ mọi failure,
classify infra/harness/application/provenance, không rerun-until-green. Verified
blocker mở G5-06 ngay theo ownership. Seal manifest, cập nhật execution ledger
trong docs/huyhoang bằng actual evidence, không tự sửa official tracker. Đưa verdict
G5-01 PASS recommendation/FAILED/BLOCKED/INCONCLUSIVE và Huy reviewer handoff.
Không tự approve/freeze hoặc thực hiện Git publication.
```

## Prompt B — Execute G5-03

```text
Thực hiện G5-03, Hoàng owner/Huy reviewer. Đọc AGENTS.md/official authority và
G5/00_MASTER_EXECUTION_PLAN.md,02_CONCURRENCY_VERIFICATION_PLAN.md,
04_CODE_FREEZE_REVIEW_CHECKLIST.md,05_EVIDENCE_COLLECTION_SPECIFICATION.md,
06_TEST_INVENTORY_AND_TRACEABILITY.md. Xác minh actual clean integrated source,
test/config/protocol identity, bốn merge và environment preflight như G5-01.
G5-03 phụ thuộc bốn merge, không tự thêm tracker dependency G5-01; theo recommended
order, đọc actual G5-01 nếu có và ưu tiên audit evidence cùng run trước khi chạy lại.
Đọc actual OrderConcurrencyIntegrationTest/RepositoryNowaitIntegrationTest, approved
C1/C2/C4 fixtures/semantics và latest OD01/OD02 decisions. Dùng real MySQL8.4,
production service transactions, test-only existing observer/latches/SQL timeline,
independent transaction-bound connection IDs, committed fixtures, bounded cleanup.
Không production hooks/mock locking/sleep-only overlap/isolation/retry change.
Predeclare C1 campaign IDs/attempt mapping. Kiểm >=45 eligible overlapping C1,
C2/C4/state/cancel/reversed multi-Food/batch validation/rollback/admin-lock/NOWAIT.
Audit từng round: holder lock + contender contested SQL/rollback trước holder
commit, distinct connections, exact HTTP and fresh DB assertions. Raw legacy G4/
provisional labels giữ nguyên; sidecar dẫn source và approved budget/staged scope.
Nếu full verify có đủ45 proof thì reuse exact run; chỉ focused campaign mới khi
có evidence gap hoặc source/harness change được ghi lý do; unique run IDs.
Không cộng historical pre-integration45 hoặc mixed source. Giữ mọi business failure
trong denominator, không replacement/rerun-until-green. Thiếu proof là INCONCLUSIVE;
infra/harness là riêng, không đổi thành business PASS. Unexpected5xx/oversell/lost
update/duplicate/double mutation fail campaign và mở G5-06 ngay. Thu per-round schema,
SQL/cause/DB/timers, all-attempt ledger và checksum manifest; unavailable fields
NOT_AVAILABLE kèm ảnh hưởng, không tạo dữ liệu giả. Cập nhật docs execution ledger/
RTM bằng actual evidence, đưa G5-03 recommendation và reviewer packet. Không tự
approve/freeze/Git publication hoặc chạy benchmark.
```

## Prompt C — Execute G5-06

```text
Thực hiện G5-06 rolling fix/focused retest cho Hoàng, Huy reviewer. Đọc AGENTS.md,
official tracker/Git workflow/ADRs và G5/00_MASTER_EXECUTION_PLAN.md,
03_FIX_AND_RETEST_PROCEDURE.md,04_CODE_FREEZE_REVIEW_CHECKLIST.md,
05_EVIDENCE_COLLECTION_SPECIFICATION.md,06_TEST_INVENTORY_AND_TRACEABILITY.md.
Xác minh bốn merge prerequisites và đọc actual G5-01/G5-03 cùng mọi finding G5-02/
04/05 được Huy cung cấp. Không suy template/historical275/45 là execution evidence.
Detect→preserve→reproduce→RCA→owner→scoped fix→focused retest→impacted/full regression
khi cần→human review→closure. Bắt đầu blocker verified ngay khi phát hiện, không chờ
hết G5. Mỗi defect ghi đủ field03: source/test/patch, UTC, command, expected/actual,
raw evidence, severity/ADR/invariant, owner, diff, BEFORE/AFTER/regression/review.
Chỉ sửa A/D-owned methods/tests thuộc Hoàng; B/C chuyển Huy reproduction/affected
source/raw package, không tiếp quản. Cross-owner change cần agreement. Giữ mọi
working tree và raw failure; không sửa ADR/criteria/expected outcomes/ArchUnit hay
security matcher để xanh. Không tự đổi schema/isolation/dependency/CI. Tạo fix trong
isolated workstream context theo workflow; không commit/push/merge nếu chưa yêu cầu.
Fix ảnh hưởng campaign phải có new fixed-source >=45 eligible proof, không pool.
Nếu actual tested scope không có blocker, reconcile actual G5-01/G5-03/defect ledger
và Huy-owned outstanding gates rồi mới đề nghị NO_FIX_NEEDED với exact source/scope/
refs. Chưa execution giữ PENDING_EXECUTION; repaired defects không đổi thành no-fix.
Seal evidence, cập nhật docs ledger/RTM, đưa closure recommendation/PENDING_REVIEW
và blockers. Không tự approve, mark official DONE, freeze hoặc benchmark.
```

## Master continuation prompt

```text
Tiếp tục từ bộ tài liệu docs/huyhoang/G5/, thực hiện G5-01 → audit/execute G5-03 →
G5-06 closure khi prerequisites đạt. Đây là authorization cho actual verification
và owner-scoped fixes, không phải approval/commit/push/merge/freeze/benchmark.
Đọc00…08, AGENTS và latest official tracker/requirements/ADRs/GIT_WORKFLOW; actual
remote main quan trọng hơn stale local docs. Revalidate four-ADR integration và
source/test/config identity, preserve tất cả dirty worktrees. Lập fresh isolated
clean execution checkout, select verified Java21, authorized Docker/disposable
MySQL8.4 và preflight. Current docs NO_GO là môi trường17/Docker denied/source
preflight, không phải G4 chưa merge; không lặp G4 đã accepted. Nếu runtime/access
hoặc required source/proof thiếu, ghi blocker chính xác, dùng approval tool khi
môi trường yêu cầu, không bypass và không chạy dependent work.
Chạy Prompt A; full suite có @RepeatedTest45 nên audit và reuse cùng-source raw
C1 evidence qua Prompt B nếu đủ. Không chạy45 lần nữa chỉ để cộng evidence. Nếu
bất kỳ gate phát hiện verified blocker, kích hoạt Prompt C ngay theo owner,
preserve BEFORE/failure, scoped fix và required retest trên source mới rồi tiếp tục
khi gate đủ; source cohorts/campaigns giữ riêng. B/C handoff Huy và dừng phần phụ
thuộc, tiếp tục documentation/evidence work độc lập. Không rerun-until-green.
Kết thúc khi ba task có actual evidence-backed result/recommendation hoặc blocker
thật cần external input; ghi inventory/RTM/round/defect/environment/source/manifest
và reviewer packet. Huy-owned G5-02/04/05/07 vẫn cần evidence và actual review;
không tự approve/freeze hoặc sửa official acceptance/tracker. Mọi NO_FIX_NEEDED
chỉ sau actual G5 evidence và defect reconciliation, không từ template.
```
