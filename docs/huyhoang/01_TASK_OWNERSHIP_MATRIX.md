# Ownership matrix —69 tasks canonical

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Đối chiếu chính xác owner/reviewer/deliverable/acceptance

**Phạm vi / Task IDs:** 30 primary Hoàng,39 reviewer Hoàng · G3–G7.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Kết quả đối chiếu

Tracker có69 unique tasks,30 primary Hoàng và39 reviewer Hoàng; reviewer mỗi task là người còn lại. Nội dung acceptance trong bảng là trích nguyên văn, không sửa cho khớp implementation. Các cột official là snapshot read-only, không cập nhật official tracker.

| Task | Vai trò Hoàng | Primary owner | Reviewer | Deliverable | Original acceptance criteria | Dependencies | Official status |
|---|---|---|---|---|---|---|---|
| G3-01 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Decision record cho 4 ADR | Quyết định dự án ghi rõ bốn phương án được chấp thuận, cơ sở và ngày quyết định; không tạo review cá nhân giả | — | DONE |
| G3-02 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Approved plans/check list | Bốn plan `APPROVED`; không còn chi tiết implementation mơ hồ ảnh hưởng G4; owner/reviewer và C/D shared-test contract rõ | — | DONE |
| G3-03 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Recorded coordination decision | Quyết định ngày 28/11/2026 giữ nguyên owners/reviewers, method ownership, acceptance và merge order A→B→C→D | G3-01, G3-02 | DONE |
| G3-04 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Published approved G3 documentation commit | Bản approved được merge/publish; links/files đúng; merge hoặc commit SHA mới được ghi | G3-03 | DONE |
| G4-A-01 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Failing targeted test suite | Tests tái hiện/bao phủ invariant, dùng barrier/latch và final DB assertions | G3-04 | TODO |
| G4-A-02 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Repository lock implementation | `PESSIMISTIC_WRITE`, Food IDs ascending, no unrelated repository change | G4-A-01 | TODO |
| G4-A-03 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Runtime test evidence | Contender không chờ DB default; conflict không thành 500; nếu fail thì ADR review | G4-A-02 | TODO |
| G4-A-04 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Cart checkout lock path | Same-cart overlap có tối đa một commit; empty-cart semantics giữ nguyên | G4-A-02, G4-A-03 | TODO |
| G4-A-05 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Food mutation implementation | Không partial mutation; missing/inactive/insufficient codes giữ nguyên | G4-A-02, G4-A-03 | TODO |
| G4-A-06 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | End-to-end service implementation | Lock graph đúng; sequential behavior/snapshot/rollback không đổi | G4-A-04, G4-A-05 | TODO |
| G4-A-07 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Error mapping + contract diff | Expected contention không 5xx; success schema không đổi; không lộ DB message | G4-A-06 | TODO |
| G4-A-08 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Test reports + reviewed result | C1/C2/C4/rollback pass; NO_WAIT proof pass; không unresolved P0 | G4-A-03, G4-A-06, G4-A-07 | TODO |
| G4-A-09 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Merged G4-A PR | Reviewer approves; CI/local required gates pass; merge SHA recorded | G4-A-08, G4-B-07 | DONE |
| G4-B-01 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Failing query-count test suite | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | G3-04 | TODO |
| G4-B-02 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Repository page-ID method | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | G4-B-01 | TODO |
| G4-B-03 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Fetch-with-items method | Zero-item Order còn tồn tại; không lazy item query/order | G4-B-02 | TODO |
| G4-B-04 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Updated `OrderService.list` | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | G4-B-02, G4-B-03 | TODO |
| G4-B-05 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Unit/MySQL contract tests | Không duplicate/missing; item/root order, total, fields và scopes đúng | G4-B-04 | TODO |
| G4-B-06 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Query-count report | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | G4-B-04, G4-B-05 | TODO |
| G4-B-07 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | G4-A PR review | B locking findings resolved; approval recorded without editing A-owned methods | G4-A-08 | DONE |
| G4-B-08 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Rebasing/integration evidence | A locks preserved; A+B targeted/impacted regression pass; no scope drift | G4-B-06, G4-A-09 | DONE |
| G4-B-09 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Merged G4-B PR | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | G4-B-08 | IN_PROGRESS |
| G4-C-01 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Failing architecture-test evidence | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | G3-04 | TODO |
| G4-C-02 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Repository exception types | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | G4-C-01 | TODO |
| G4-C-03 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Clean repository adapter | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | G4-C-02 | TODO |
| G4-C-04 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Service exception mapping | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | G4-C-03 | TODO |
| G4-C-05 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Auth regression evidence | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | G4-C-04 | TODO |
| G4-C-06 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Architecture/Auth gate report | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | G4-C-01, G4-C-05 | TODO |
| G4-C-07 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Merged G4-C PR | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | G4-C-06, G4-B-09 | TODO |
| G4-D-01 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | BEFORE evidence + failing security tests | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy | G3-04 | TODO |
| G4-D-02 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Fail-closed production policy | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production | G4-D-01 | TODO |
| G4-D-03 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Authorization matrix tests | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn | G4-D-01, G4-D-02 | TODO |
| G4-D-04 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Boundary/error regression evidence | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list | G4-D-02 | TODO |
| G4-D-05 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Conflict-free Auth test integration | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi | G4-D-04, G4-C-05 | TODO |
| G4-D-06 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Authorization + impacted-gate report | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | TODO |
| G4-D-07 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Merged G4-D PR | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved | G4-D-06, G4-C-07 | TODO |
| G5-01 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Full regression evidence | Expected tests, architecture gates và authorization boundary gates pass; failures classified; no rerun-until-green | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G5-02 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Black-box result + role-matrix evidence + cleanup | 18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G5-03 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Concurrency report + raw C1 round evidence | C1 đủ ≥45 overlapping rounds và 0 oversell/lost update; 0 targeted 5xx; rollback/final DB states đúng; evidence được lưu | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G5-04 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Data-access verification report | Captured SELECT ≤4; contract/page assertions pass | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G5-05 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Docker/contract evidence | Deploy/smoke/cleanup pass; explicit public/protected routes hoạt động; no config/secret drift | G5-01, G5-02 | TODO |
| G5-06 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Rolling fix/retest log hoặc no-fix-needed record | Không chờ toàn bộ G5 mới sửa; mỗi fix có reproducer/retest; không unresolved P0 trước freeze | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G5-07 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Code Freeze manifest/SHA | All G5 gates including C architecture/Auth và D role-matrix/fail-closed pass; full SHA/JAR checksum recorded; M4 approved | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | TODO |
| G6-01 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | AFTER bundle + provenance | Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | G5-07 | TODO |
| G6-02 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Compatibility report | All allowed fields match BEFORE group; only approved application treatment differs | G6-01 | TODO |
| G6-03 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Smoke evidence | W1/W2/W3 harness, resets, telemetry, cleanup and secret scan pass | G6-02 | TODO |
| G6-04 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Run-1 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | G6-03 | TODO |
| G6-05 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Run-2 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | G6-03 | TODO |
| G6-06 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Run-3 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | G6-03 | TODO |
| G6-07 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Pre-buffer validity/gap report | Mọi run được classified; `<3` valid được phép và phải tạo explicit rerun requirement cho 08/12/2026 | G6-04, G6-05, G6-06 | TODO |
| G6-08 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Incident log/resolution patches if approved | Root cause/effect documented; code change triggers re-freeze/rerun rule | G6-03 | TODO |
| G6-09 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Additional evidence + final minimum-group decision | `PASS` iff ≥3 valid Intel runs same SHA; nếu thiếu ghi `NOT_MET`; no AMD/SHA mixing; failures retained | G6-07 | TODO |
| G6-10 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | AFTER aggregate MD/JSON hoặc limited-evidence summary | Samples không pooled; provenance/missing telemetry đúng; artifact nêu rõ `PASS` hay `NOT_MET` | G6-09 | TODO |
| G6-11 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Evaluation tables/charts hoặc limited evaluation | Same locks/group; criteria chính xác; minimum status và mức độ kết luận được phân biệt rõ | G6-10 | TODO |
| G6-12 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Four-ADR acceptance assessment | Mỗi criterion pass/fail/inconclusive có evidence; D gồm 18/18 matrix và unlisted-route denial; no threshold rewrite | G6-10, G5-01, G5-02 | TODO |
| G6-13 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | G6 evaluation report/evidence index | Report hoàn thành đúng hạn trong cả hai trường hợp; không biến `NOT_MET` thành minimum-gate PASS | G6-11, G6-12 | TODO |
| G7-01 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Architecture report draft and final evidence-backed report | Draft may precede Code Freeze/G6 results with placeholders; final report matches four merged ADRs and incorporates architecture/security gates plus complete G6 evidence/limitations | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G7-02 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Traceability draft | No fabricated result; all links target known/future evidence slots | G5-07 | TODO |
| G7-03 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Final architecture/correctness report | ADR-001…004 outcomes and trade-offs match evidence; no unapproved acceptance claim | G7-01, G7-02, G6-12 | TODO |
| G7-04 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Final experimental report/charts | Metrics reproducible, labels/units/group/variance correct; no cherry-pick | G6-13 | TODO |
| G7-05 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Quality attribute assessment | Pass/fail/inconclusive cho cả bốn cải tiến traceable to acceptance/evidence | G7-03, G7-04 | TODO |
| G7-06 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Final README/docs | No stale status/broken links; approved architecture represented accurately | G7-05 | TODO |
| G7-07 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Reproduction/deployment guide | Another reviewer can follow inputs/locks/steps; secrets excluded | G6-13 | TODO |
| G7-08 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Draft and final demo/Q&A runbook | Final runbook covers concurrency, query, dependency-boundary and fail-closed evidence, trade-offs, limitations and fallback | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | TODO |
| G7-09 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Signed final acceptance check list | All required items pass or limitation explicitly accepted; no secret/untracked deliverable | G7-06, G7-07, G7-08 | TODO |
| G7-10 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Rehearsal record + corrected artifacts | Demo succeeds or fallback works; answers trace evidence; links/numbers rechecked | G7-09 | TODO |
| G7-11 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Final submission package/checksums | Package complete, opens cleanly, SHA/checksums recorded, secret scan pass | G7-09, G7-10 | TODO |
| G7-12 | REVIEWER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Submission receipt/link | Correct package submitted on time; receipt verified by both | G7-11 | TODO |
| G7-13 | PRIMARY | Nguyễn Văn Huy Hoàng | Bùi Công Huy | Emergency log or no-incident closure | Submission continuity protected; any action documented and reviewed | G7-11 | TODO |

## Method-level ownership không đổi

A: Order mutation methods và locking Cart/Food/Order; B: OrderService.list/ assemblePageContent, repository FILTER/page IDs/fetch/count/list tests. C: Auth repository exceptions/adapter/service mapping, persistence/race/fixture tests và ArchitectureTest. D: protectedApi terminal fallback, FailClosedAuthorizationTest, OtherModuleController /scope-check/test-only setup. Shared imports/setup chỉ tối thiểu và cross-owner review khi vượt method ownership. Không sửa source trong phiên docs.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Ownership matrix — 30 primary và 39 reviewer

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: 69 task G3–G7.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Nguồn và cách dùng

Trích đủ 69 hàng từ [tracker tại snapshot](../phase2/TASK_TRACKER.md), không suy từ ownership summary. Primary có 30, reviewer có 39, không trùng hai vai trò trên cùng task. Ghi trạng thái assessment độc lập với tracker; xem [gap cards](02_CURRENT_STATE_AND_GAP_ANALYSIS.md). Dependencies dưới đây được giữ nguyên từng hàng.

## Primary Owner — Nguyễn Văn Huy Hoàng

| Task ID | Tên | Reviewer / owner đối ứng | Tracker | Assessment | Dependencies | Hạn | Hướng dẫn |
|---|---|---|---|---|---|---|---|
| G3-02 | Review implementation plans | Bùi Công Huy | DONE | VERIFIED | — | 2026-11-24 | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |
| G3-04 | Publish approved G3 docs | Bùi Công Huy | DONE | VERIFIED | G3-03 | 2026-11-24 | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |
| G4-A-01 | Targeted concurrency test skeleton | Bùi Công Huy | TODO | NOT_STARTED | G3-04 | 2026-11-25 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-02 | Repository locking methods | Bùi Công Huy | TODO | BLOCKED | G4-A-01 | 2026-11-26 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-03 | Verify NO_WAIT on MySQL | Bùi Công Huy | TODO | BLOCKED | G4-A-02 | 2026-11-27 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-04 | Locked cart snapshot | Bùi Công Huy | TODO | BLOCKED | G4-A-02, G4-A-03 | 2026-11-28 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-05 | Batch stock reserve/release | Bùi Công Huy | TODO | BLOCKED | G4-A-02, G4-A-03 | 2026-11-29 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-06 | Integrate mutation transactions | Bùi Công Huy | TODO | BLOCKED | G4-A-04, G4-A-05 | 2026-11-30 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-07 | Conflict handling and API docs | Bùi Công Huy | TODO | PARTIALLY_IMPLEMENTED | G4-A-06 | 2026-12-01 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-08 | Targeted and regression gate | Bùi Công Huy | TODO | BLOCKED | G4-A-03, G4-A-06, G4-A-07 | 2026-12-01 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-A-09 | PR review and merge | Bùi Công Huy | TODO | BLOCKED | G4-A-08, G4-B-07 | 2026-12-02 | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |
| G4-D-01 | Authorization baseline and failing boundary tests | Bùi Công Huy | TODO | NOT_STARTED | G3-04 | 2026-11-26 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-02 | Implement default-deny fallback | Bùi Công Huy | TODO | BLOCKED | G4-D-01 | 2026-11-27 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-03 | Complete 18-endpoint role matrix | Bùi Công Huy | TODO | BLOCKED | G4-D-01, G4-D-02 | 2026-11-29 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-04 | Synthetic unlisted-route and error contract | Bùi Công Huy | TODO | BLOCKED | G4-D-02 | 2026-11-30 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-05 | Integrate shared Auth test ownership | Bùi Công Huy | TODO | BLOCKED | G4-D-04, G4-C-05 | 2026-12-01 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-06 | Targeted and combined authorization gate | Bùi Công Huy | TODO | BLOCKED | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | 2026-12-02 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G4-D-07 | Rebase, PR review and merge | Bùi Công Huy | TODO | BLOCKED | G4-D-06, G4-C-07 | 2026-12-02 | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |
| G5-01 | Combined full regression | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-03 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G5-03 | Concurrency invariant verification | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-03 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G5-06 | Fix and focused retest | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-04 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G6-08 | Benchmark incident support | Bùi Công Huy | TODO | BLOCKED | G6-03 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-12 | Correctness and ADR evaluation | Bùi Công Huy | TODO | BLOCKED | G6-10, G5-01, G5-02 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G7-01 | Pre-draft architecture improvement report | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-02 | Prepare ADR/diagram/evidence traceability | Bùi Công Huy | TODO | BLOCKED | G5-07 | 2026-12-07 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-03 | Finalize architecture report | Bùi Công Huy | TODO | BLOCKED | G7-01, G7-02, G6-12 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-05 | Quality attribute conclusions | Bùi Công Huy | TODO | BLOCKED | G7-03, G7-04 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-08 | Prepare demo and Q&A | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-09 | Final acceptance and requirements audit | Bùi Công Huy | TODO | BLOCKED | G7-06, G7-07, G7-08 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-13 | Emergency submission support | Bùi Công Huy | TODO | BLOCKED | G7-11 | 2026-12-09 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

## Reviewer — Nguyễn Văn Huy Hoàng; Primary Owner — Bùi Công Huy

| Task ID | Tên | Reviewer / owner đối ứng | Tracker | Assessment | Dependencies | Hạn | Hướng dẫn |
|---|---|---|---|---|---|---|---|
| G3-01 | Review ADR-001/002/003/004 | Bùi Công Huy | DONE | VERIFIED | — | 2026-11-23 | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |
| G3-03 | Approve coordination contract | Bùi Công Huy | DONE | VERIFIED | G3-01, G3-02 | 2026-11-24 | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |
| G4-B-01 | Query-count and pagination test skeleton | Bùi Công Huy | TODO | NEEDS_REVIEW | G3-04 | 2026-11-26 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-02 | Page-ID query | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-B-01 | 2026-11-27 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-03 | Bulk fetch Orders and items | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-B-02 | 2026-11-28 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-04 | Deterministic assembly | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-B-02, G4-B-03 | 2026-11-29 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-05 | Pagination and contract tests | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-B-04 | 2026-11-30 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-06 | Query-count acceptance | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-B-04, G4-B-05 | 2026-12-01 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-07 | Cross-review G4-A | Bùi Công Huy | TODO | BLOCKED | G4-A-08 | 2026-12-02 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-08 | Rebase and integration tests | Bùi Công Huy | TODO | BLOCKED | G4-B-06, G4-A-09 | 2026-12-02 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-B-09 | PR review and merge | Bùi Công Huy | TODO | BLOCKED | G4-B-08 | 2026-12-02 | [Runbook](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |
| G4-C-01 | Architecture baseline and failing rules | Bùi Công Huy | TODO | NEEDS_REVIEW | G3-04 | 2026-11-26 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-02 | Repository exception contract | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-C-01 | 2026-11-26 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-03 | Remove adapter reverse dependency | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-C-02 | 2026-11-27 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-04 | Map repository failures in services | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-C-03 | 2026-11-28 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-05 | Auth regression and API behavior | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-C-04 | 2026-11-30 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-06 | Architecture and combined gate | Bùi Công Huy | TODO | NEEDS_REVIEW | G4-C-01, G4-C-05 | 2026-12-01 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G4-C-07 | Rebase, PR review and merge | Bùi Công Huy | TODO | BLOCKED | G4-C-06, G4-B-09 | 2026-12-02 | [Runbook](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |
| G5-02 | Black-box API and authorization verification | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-03 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G5-04 | Query/pagination verification | Bùi Công Huy | TODO | BLOCKED | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | 2026-12-03 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G5-05 | Docker and contract verification | Bùi Công Huy | TODO | BLOCKED | G5-01, G5-02 | 2026-12-04 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G5-07 | Acceptance review and Code Freeze | Bùi Công Huy | TODO | BLOCKED | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | 2026-12-04 | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |
| G6-01 | Build AFTER bundle | Bùi Công Huy | TODO | BLOCKED | G5-07 | 2026-12-04 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-02 | Verify locks and comparability | Bùi Công Huy | TODO | BLOCKED | G6-01 | 2026-12-04 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-03 | AFTER smoke test | Bùi Công Huy | TODO | BLOCKED | G6-02 | 2026-12-04 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-04 | Official AFTER run attempt 1 | Bùi Công Huy | TODO | BLOCKED | G6-03 | 2026-12-05 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-05 | Official AFTER run attempt 2 | Bùi Công Huy | TODO | BLOCKED | G6-03 | 2026-12-06 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-06 | Official AFTER run attempt 3 | Bùi Công Huy | TODO | BLOCKED | G6-03 | 2026-12-07 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-07 | Pre-buffer run validation | Bùi Công Huy | TODO | BLOCKED | G6-04, G6-05, G6-06 | 2026-12-07 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-09 | Buffer reruns and final minimum decision | Bùi Công Huy | TODO | BLOCKED | G6-07 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-10 | Aggregate or document evidence shortfall | Bùi Công Huy | TODO | BLOCKED | G6-09 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-11 | Quantitative BEFORE/AFTER evaluation | Bùi Công Huy | TODO | BLOCKED | G6-10 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G6-13 | Publish evaluation evidence | Bùi Công Huy | TODO | BLOCKED | G6-11, G6-12 | 2026-12-08 | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |
| G7-04 | Finalize experiment report and charts | Bùi Công Huy | TODO | BLOCKED | G6-13 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-06 | Finalize README and architecture docs | Bùi Công Huy | TODO | BLOCKED | G7-05 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-07 | Reproduction and deployment guide | Bùi Công Huy | TODO | BLOCKED | G6-13 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-10 | Demo/Q&A rehearsal and corrections | Bùi Công Huy | TODO | BLOCKED | G7-09 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-11 | Build final release/submission package | Bùi Công Huy | TODO | BLOCKED | G7-09, G7-10 | 2026-12-08 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |
| G7-12 | Official submission | Bùi Công Huy | TODO | BLOCKED | G7-11 | 2026-12-09 | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

## Ranh giới thao tác

Hoàng A: mutation `OrderService.create/cancel/confirm/updateStatus/moveTo`, Order locking lookup, Cart/Food locks và tests liên quan. Hoàng D: terminal fallback `SecurityConfiguration.protectedApi`, test file mới và D-owned `OtherModuleController`/scope-check trong Auth integration.

Huy B: `OrderService.list`, FILTER/page-ID/fetch/count của OrderRepository, list/query tests. Huy C: adapter exceptions, RegisterService/LoginService mapping, ArchUnit và persistence-related Auth tests/fixtures. Reviewer yêu cầu sửa qua finding/owner; không trực tiếp tiếp quản method thuộc Huy.

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Hardening01/12 — ownership recheck và readiness

Tracker vẫn69rows/30 primary/39 reviewer. Không thayofficial statushoặcowner theo branchcode/testresults. [Currentreadinessmatrix](05_IMPLEMENTATION_READINESS_GATE.md) đánhgiá riêng từngTaskID;[sharedfilematrix](Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) táchmethods/import/setup/order/regressiongate. A/DprimaryvàG5–G7 tasks làHoàng;B/Ccoding/fixB-R01 vàofficialbenchmark vẫnHuy. Hoàng có thểreview B 01/C01 rawBEFOREsnapshotread-only,không coi đó permissionimplementB/C hoặcreviewer sign-offgiả.

</details>
