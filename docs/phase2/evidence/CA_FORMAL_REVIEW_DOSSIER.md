# Hồ sơ nghiệm thu kỹ thuật và formal review G3-CA → G6-CA, Code Freeze v2

**Đối soát kỹ thuật ngày 13/12/2026 (Asia/Saigon). Người review/nghiệm thu formal: Nguyễn Văn Huy Hoàng. Kết quả kỹ thuật G3-CA…G6-CA và ứng viên Code Freeze v2: hoàn tất; formal approval: chưa có.** Chủ dự án đã [cho phép chuyển tiếp kỹ thuật](G6_TECHNICAL_CONTINUATION_DECISION.md) trước formal review. [PR #26](https://github.com/BuiHuy16/ByteMe-phase2/pull/26) đã merge vào `main` tại `21f9f97e89230754a18574f09f0b38dbf38b5990`, nhưng không có GitHub review `APPROVED` được ghi cho PR. [Tracker](../TASK_TRACKER.md) giữ cả bốn task `IN_REVIEW`; hành động merge không thay quyết định nghiệm thu theo từng task. Hồ sơ này dẫn tới evidence gốc; không chạy lại benchmark, không thay raw ZIP, không tạo quyết định thay Hoàng.

## Quyết định cần review theo thứ tự phụ thuộc

| Gate | Bằng chứng đã có và kết quả kỹ thuật | Hoàng cần xác nhận | Trạng thái formal |
|---|---|---|---|
| **G3-CA — thiết kế** | [Thiết kế bổ sung ADR-001](../implementation/G3-CA_CART_CONCURRENCY.md) phân định BEFORE/frozen, diagnostic 12/12 lost 2xx trên frozen v1, lock Cart/User, first-cart, invariant, HTTP contract, ≥45 overlap/scenario, refreeze và benchmark riêng. Bổ sung `READ COMMITTED` chỉ cho `addToCart` sau trace gap-lock. | Phạm vi và lock order, diễn giải diagnostic khác protocol, contract 409/404/400, ngưỡng overlap; chấp thuận thiết kế bản bổ sung. | Technical PASS; `IN_REVIEW`, **approval Hoàng chưa có**. |
| **G4-CA — triển khai** | [Technical review](G4-CA/TECHNICAL_REVIEW.md): 225/225 vòng năm scenario ban đầu và 45/45 vòng khác user sau sửa, 270/270 overlap; 104/104 impacted test, 0 lost 2xx/vi phạm invariant/5xx trong các gate; [trace gap-lock](G4-CA/GAP_LOCK_INNODB_DEADLOCK_TRACE.txt) và hai smoke FAIL cũ giữ nguyên. Source final `574910d8f1f11c6100c225fd4fa6961e831b81e2`. | Soát thay đổi Cart/User lock và isolation, tính hợp lệ barrier/SQL/DB final state, HTTP rollback, trace ứng viên cũ và phạm vi kết luận deadlock. | Technical PASS; `IN_REVIEW`, **approval Hoàng chưa có**. |
| **G5-CA — regression và refreeze** | [Báo cáo trên `574910d`](G5-CA/574910d8f1f11c6100c225fd4fa6961e831b81e2/TECHNICAL_REPORT.md), [manifest ứng viên](G5-CA/574910d8f1f11c6100c225fd4fa6961e831b81e2/CODE_FREEZE_CANDIDATE_MANIFEST.json): 281/281 full regression, 16/16 Docker/API/OpenAPI smoke, teardown PASS; JAR SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, 66.985.963 bytes. | Đối chiếu SHA source/JAR, regression/smoke và giới hạn JAR Docker build khác bytes; ra quyết định riêng về nghiệm thu G5-CA **và Code Freeze v2**. | Candidate technical PASS; G5-CA `IN_REVIEW`, **Code Freeze v2 chưa được phê duyệt**. |
| **G6-CA — AFTER v2** | [Bundle/static](G6-CA/PREPARATION_REPORT.md), [smoke trên `574910d`](G6-CA/SMOKE_RUNTIME_REPORT_574910d.md), [Run 01](G6-CA/OFFICIAL_RUN1_VALIDATION_REPORT.md), [Run 02](G6-CA/OFFICIAL_RUN2_VALIDATION_REPORT.md), [Run 03](G6-CA/OFFICIAL_RUN3_VALIDATION_REPORT.md), [aggregate/evaluation MD](G6-CA/AGGREGATION_EVALUATION_REPORT.md) và [JSON](G6-CA/AGGREGATION_EVALUATION.json). Ba Intel official `VALID`, cùng source/JAR, comparator BEFORE và nội bộ khớp; minimum gate riêng `PASS`. Checkout median p95/p99 `49,025/74,411 ms` dưới guard `52,591/76,844 ms`; C1/C2/C4 0/45 raw violation mỗi scenario, 0 W2 HTTP 5xx. | Xác nhận tính toàn vẹn/provenance, không trộn treatment, thống kê theo run, giữ hạn chế C1 và giới hạn ba run; quyết định formal G6-CA sau freeze v2. | Technical PASS; `IN_REVIEW`, **approval Hoàng chưa có**. |

**Định danh treatment:** Code Freeze v1 đã nghiệm thu theo [G5-07](G5-07/ACCEPTANCE_REVIEW.md) là source `780193d86361833453c771c74174de83f9b55c0b`, JAR `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. [Hồ sơ kỹ thuật Code Freeze v2](G5-CA/CODE_FREEZE_V2_TECHNICAL_RECORD.md) khóa ứng viên source `574910d8f1f11c6100c225fd4fa6961e831b81e2`, JAR `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, [bundle manifest](G6-CA/BUNDLE_RECORD.json) `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`. Source/JAR ứng viên `778395f`/`da00132…` bị thay thế do gap-lock regression; [báo cáo ứng viên cũ](G5-CA/TECHNICAL_REPORT.md), hai ZIP smoke FAIL và ZIP `HARNESS_FAILURE` trong `G6-CA` được bảo toàn, không tính là official `VALID`.

## Điểm cần giữ khi ra quyết định

- G3-CA diagnostic 12/12 áp dụng cho frozen v1 và **không có BEFORE tương đương**. G4-CA test overlap là chứng cứ có mục tiêu, khác official W3 client barrier; không dùng hai protocol để tính tỷ lệ cải thiện.
- AFTER v2 `cart_add` W2 ghi 0/0/0 HTTP 409 và 0 MySQL 1213 quan sát trong ba run, so với v1 8/5/11. Đây là quan sát trong mẫu, không chứng minh loại bỏ mọi deadlock. W2 `Queries/request` tăng khoảng 8,5 lên 9,5 và p99 `cart_add` v2 cao hơn BEFORE; giữ trade-off trong quyết định.
- C1 official BEFORE cũng 0/45; `PASS` official v2 chỉ là quan sát không regression trong protocol đó. I/O thiếu giữ `null`; không suy diễn nguyên nhân của mọi chênh lệch latency/lock wait.
- [Tracker](../TASK_TRACKER.md) cho phép chuyển tiếp kỹ thuật chuỗi CA theo quyết định chủ dự án, nhưng formal review, nghiệm thu freeze và cập nhật `DONE` vẫn cần quyết định riêng và Git workflow. Code Freeze v2 không sửa hồi tố M4/freeze v1 hay G6-09/AFTER v1.

## Biểu mẫu quyết định còn trống cho reviewer

| Quyết định | Phạm vi cần ghi khi Hoàng review | Hiện trạng |
|---|---|---|
| G3-CA | SHA/evidence đã review, `APPROVE` hoặc yêu cầu sửa, giới hạn giữ lại | Chưa có quyết định |
| G4-CA | SHA source final, lock/HTTP/test evidence, `APPROVE` hoặc yêu cầu sửa | Chưa có quyết định |
| G5-CA và Code Freeze v2 | Source SHA, JAR SHA-256/size, manifest, kết quả regression/smoke, phạm vi freeze và ngoại lệ nếu có | Chưa có quyết định |
| G6-CA | Ba ZIP/validation, minimum gate riêng, aggregate/evaluation, giới hạn và `APPROVE` hoặc yêu cầu sửa | Chưa có quyết định |

Sau khi có quyết định thật, đối soát đúng SHA và evidence, công bố bản ghi approval, cập nhật tracker theo [Git workflow](../GIT_WORKFLOW.md). Hồ sơ này không phải chữ ký hoặc approval của Hoàng.
