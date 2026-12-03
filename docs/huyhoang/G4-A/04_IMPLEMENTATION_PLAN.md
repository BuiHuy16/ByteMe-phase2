# G4-A plan và implementation record

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Giữ originalplan và map actualdeliverables

**Phạm vi / Task IDs:** Approved plan unchanged; original document retained below · A01 …09.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current implementation và evidence boundary

A đã vào main qua f81378c → c63ece3 trước B; branch tên chuẩn `feature/g4-a-pessimistic-locking` vẫn b10fbe6 không phải actual implementation head. [A08-full-regression.json](../Evidence/deferred-20261201T103453Z/A08-full-regression.json) ghi 164/164 PASS trên base b10fbe6 +patch SHA f4385276 …;13/13 archived source hashes khớp f81378c. Main hiện A+B khác3 shared files do B, nên old A PASS không là new integrated proof. A09 DONE theo canonical PR6one-time decisionbasis; A01 …08 TODO, OD01/ A03 scope chưa có disposition riêng rõ ràng. Không cần implement lại A; cần review/reconciliation/official integrated verification.
| Task | Planned change (canonical) | Actual source | Verification | Deviation/scope note | Official | Remaining work | Approval |
|---|---|---|---|---|---|---|---|
| G4-A-01 | Tạo C1/C2/C4, rollback và lock-contention tests trước implementation | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-02 | Thêm Cart/Food/Order pessimistic locking queries theo lock order | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-03 | Chứng minh `lock.timeout=0` fail-fast và maps typed exception | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A03 -measurement-correction.json + -cases | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Huy disposition OD01 elapsed budget/ A03 proof scope; no threshold self-approval |
| G4-A-04 | Khóa Cart trước đọc items và giữ lock tới checkout commit/rollback | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-05 | Lock distinct Food IDs ASC, validate-all-before-mutate, batch reserve/release | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-06 | Cập nhật checkout, admin update/delete và Order transitions/cancel | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-07 | Chuẩn hóa 409 `CONCURRENT_UPDATE`, no-store/no retry; cập nhật spec nếu thiếu | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-08 | Chạy targeted unit/web/MySQL suites và regression liên quan | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | A-only patch f4385276 … matches 13/13 files f81378c; main 3 shared files changed byB | TODO | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Bùi Công Huy review actual deliverable; không tự approve |
| G4-A-09 | Mở PR, xử lý review, merge A trước B | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/phase2/TASK_TRACKER.md Integration record A +docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md | Canonical DONE viaPR6one-time decisionbasis; notGitHubapproval | DONE | Giữ A09 DONE record; A01 …08/M2reconciliation remains owner/reviewer work | Bùi Công Huy review actual deliverable; không tự approve |

## Deviation và remaining record

ActualAimplementation được publish chung f81378c thay vì taskcommits trên branch A chuẩn; PR6workflow/docs/evidence findings đã được project one-time exception record, không giảGitHubapproval. A09 DONE không tự reconcileA01…08/M2. Technical patch scope không đổiADR; timer0ns observer defect và stale unit assertion được sửa test harness, cả failed/corrected runs giữ nguyên. Original personalplan ở lịch sử; canonical [planA](../../phase2/implementation/G4-A_CONCURRENCY.md) không sửa trong phiên này.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Kế hoạch triển khai A theo task

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Executed test-first A-01:** 8 tests:5 PASS/3 Expected RED,0 errors/skips; local REVIEW_READY, reviewer Huy PENDING. Production untouched, successors remain blocked. Source/commands/raw artifacts/rollback/review checklist/resume tại [execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Các method/signature PLANNED của successors vẫn chưa tồn tại; không đổi chúng thành existing implementation.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-01, G4-A-02, G4-A-03, G4-A-04, G4-A-05, G4-A-06, G4-A-07, G4-A-08, G4-A-09. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Entry và branch

M1 đã đóng bằng publication G3 trong main. Đây là hướng dẫn application change cho đợt được yêu cầu riêng; khảo sát30/11 chỉ documentation. Branch theo [workflow](../../phase2/GIT_WORKFLOW.md): `feature/g4-a-pessimistic-locking`. Không tạo branch/task riêng, commit/push chỉ khi được yêu cầu.

| Task | Thay đổi cần thực hiện | Test/evidence tối thiểu | Exit / checkpoint |
|---|---|---|---|
| G4-A-01 | PLANNED `src/test/java/org/example/OrderConcurrencyIntegrationTest.java` | C1/C2/C4, rollback, holder/contender skeleton; failures trên baseline đúng nguyên nhân | Barrier/latch + final DB assertions; Huy kiểm test design |
| G4-A-02 | CartRepository/FoodRepository/OrderRepository thêm locking methods trong design | Integration query shape/ASC/optional/no-wait hint | PESSIMISTIC_WRITE, Food ASC, không sửa B list |
| G4-A-03 | Không thêm code trước khi proof hint có hiệu lực | [NO_WAIT proof](06_MYSQL_NO_WAIT_VERIFICATION.md), typed exception + HTTP409 | Reviewer duyệt budget; fail thì ADR review |
| G4-A-04 | CartService checkout snapshot chuyển locking read, create dùng snapshot mới | Same-cart overlap và absent/empty semantics | Cart lock trước items, giữ đến transaction end |
| G4-A-05 | FoodService batch reserve/release, admin locking read | All-before-mutate, missing/inactive/insufficient, inactive release | Không partial managed mutation trước validate |
| G4-A-06 | OrderService create/cancel/confirm/updateStatus/moveTo | Snapshot/order/state/timestamps + rollback + concurrent transitions | Lock graph đúng, behavior tuần tự giữ nguyên |
| G4-A-07 | Verify GlobalErrors.lockConflict và OpenAPI gaps theo path thực tế | Real exception mapping, 409 code/no-store/no DB leak/no retry | Chỉ mở rộng typed set nếu proof yêu cầu |
| G4-A-08 | [Gates](08_REGRESSION_AND_ACCEPTANCE_PLAN.md) | Unit/web/MySQL + regression; báo fail/error/skip | C1/C2/C4/rollback/NO_WAIT pass, zero unresolved P0 |
| G4-A-09 | Prepare diff/PR khi có yêu cầu publishing | Huy B-07 cross-review, CI/local gates, approval và merge SHA thật | Merge A trước B |

## Shared files và fixtures

A chỉ mutation methods của OrderService và OrderServiceTest, OrderRepository lock-by-ID. Không format toàn file; giữ signatures/list code của B. Ưu tiên new concurrency file, không mở rộng OrderIntegrationTest ngoài scope plan. Không sửa DTO/entity/schema; không benchmark source/config/BEFORE artifacts. Test fixtures phải tạo food/customer/cart trong DB test cô lập, IDs được đọc từ insert, không phá seed của suite khác.

## Definition of Done

Từng hàng phải thỏa acceptance đầy đủ trong [gap cards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md), đúng dependencies và provenance. A-08 chưa chứng minh official performance acceptance; G5/G6 vẫn bắt buộc. Không DONE A-09 vì chỉ mở PR. Open issue: team phải chốt elapsed budget trong NO_WAIT test; annotation không đủ mở A-04/A-05.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — executable checkpoint và GO/NO-GO

[Coding playbook](../07_CODING_EXECUTION_PLAYBOOK.md) là prompt/checkpoint thực thi, [readiness matrix](../05_IMPLEMENTATION_READINESS_GATE.md) quyết định task mở gate; metadata owner/reviewer/status/dependency và acceptance gốc giữ ở [task cards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md). Không tự mở A-02/A-03 theo số trang tài liệu hoặc chỉ local file tồn tại.

Mỗi checkpoint: đọc source method thật→thay đúng owned file→compile tests→targeted tests→archive raw evidence→review prerequisite exit. A-01 chỉ thêm test file/helpers test-only; A-02 chỉ repository lock methods theo signatures; A-03 chỉ verification/errors mapping nếu actual evidence yêu cầu, không orchestration trước gate; A-04/A-05 là hai task độc lập cùng predecessor A-02/A-03, không tự coi một task DONE theo task kia. A-06 integration sau cả hai, A-07 API/error sau A-06; A-08 full required gate; A-09 cross-review/merge theo workflow khi được yêu cầu.

Implementation rollback/recovery: chưa commit thì giữ patch/evidence và restore chỉ own intended edits theo reviewer decision, không git reset/checkout rộng; transactions rollback tự nhiên cho runtime failure, test DB disposable. Nếu cần architecture/API/ownership khác approved contract, NO-GO và chuyển decision owner, không “fix” bằng đổi acceptance.

</details>
