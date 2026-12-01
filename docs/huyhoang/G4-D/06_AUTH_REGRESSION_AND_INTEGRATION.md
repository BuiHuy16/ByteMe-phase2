# Auth regression và tích hợp C/D

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-05, G4-D-06, G4-D-07; review G4-C-05/G4-C-06/G4-C-07. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Shared test contract

C owner duplicate/persistence/concurrent-insert methods, repository fixture, ArchUnit. D owner OtherModuleController/scope-check/test-only setup. Hiện C code trên cached remote branch, chưa main và không có independent raw report review trong khảo sát30/11; không mở D-05 chỉ từ prose “C-05 pass” nếu prerequisite chưa được công nhận theo workflow.

## Integration procedure PLANNED

1. Huy cung cấp C-05 deliverable/evidence và scoped diff; Hoàng review riêng persistence behavior, cause chain và no-store/ACCOUNT_CONFLICT, giữ D blocks.
2. Sau C-05 có thể chuẩn bị D-owned patch. Với `strictJsonIsLimitedToAuthButErrorBodyIsShared`, giữ assertions200 echo và generic500 từ controller trong **context test-only được phép riêng**, hoặc tách test-only setup phục vụ mục đích JSON/error nhưng không sửa production matcher. Không đơn giản đổi toàn bộ expected200/500 thành403.
3. Nếu thêm chain test-only cho `/scope-check/**`, scope import chỉ JSON/Auth regression context; tuyệt đối không import vào FailClosedAuthorizationTest. Synthetic unlisted probe phải khác path, không nằm trong test-only permit matcher. Cùng suite boundary vẫn dùng production policy thuần.
4. Sau C merge, rebase D trên integrated A+B+C theo workflow, resolve tối thiểu imports/setup D sở hữu; không overwrite C persistence fixture/assertions. Nếu cần sửa C block, chuyển finding cho Huy/cross-owner review, không tự tiếp quản.
5. Rerun D matrix/boundary, existing FoodCart/Order web, Auth web/integration và C repository/service/architecture gates hiện có ở integrated branch. So sánh diff không làm yếu boundary hoặc prior locks/query plan.

## Acceptance record — PENDING

C-05/C-06 evidence ref, integrated A+B+C SHA, D head/base, diff blocks, context isolation proof, report paths/counts/failures/skips, reviewer decision, merge SHA. Mỗi ref phải là artifact đã tồn tại; placeholder không là evidence. Nếu policy drift cần wildcard production exception, dừng review ADR-004, không mở allow-list.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — C evidence và integration boundary

PF17 snapshot C tại8d4dc396650f660e146fa557a70c9606e6368292 đã independently chạy39 tests pass, gồm ArchUnit7 và Auth MySQL8; đây là branch-snapshot verification, không C integrated A+B merge hoặc reviewer sign-off. Raw XML/log xem [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Vì main tracker C-05/C-06 cònTODO, D-05/D-06 không tự mở gate chỉ từ run này.

Shared-file matrix ở [cross-phase review](../Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) ghi method owner và gates sau integration. Test-only setup cần được Huy review đúng C/D-owned blocks, scope isolated. Recovery khi conflict: giữ cả diffs và failing reports, nhờ owner resolve method; không whole-file overwrite, không drop tests/imports để xanh, không tự rebase/merge ở đợt hardening này.
