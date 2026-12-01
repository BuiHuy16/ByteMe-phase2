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
