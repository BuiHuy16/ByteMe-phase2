# G6-13 — Báo cáo đánh giá và chỉ mục evidence G6

**Công bố kỹ thuật ngày 13/12/2026 (Asia/Saigon); formal review còn chờ.** Chủ dự án [cho phép chuyển tiếp theo diện kỹ thuật](../G6_TECHNICAL_CONTINUATION_DECISION.md) để hoàn thành G6-13 trước khi Hoàng review G6-11. [Tracker](../../TASK_TRACKER.md) vẫn giữ G6-11 và G6-13 `IN_REVIEW`: G6-12 đã `DONE`, còn approval đúng task của Hoàng cho G6-11/13 chưa có. Báo cáo này là deliverable kỹ thuật G6-13, không thay quyết định nghiệm thu cuối M5. Tiêu chí hạn 08/12 đã trễ; không ghi hoàn thành đúng hạn.

## Phạm vi và kết luận đánh giá kỹ thuật

Nhóm đánh giá G6 hiện hữu là treatment AFTER v1: source `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. [Quyết định G6-09](../G6-09/MINIMUM_RUN_DECISION.md) xác nhận minimum-run gate **`PASS`** với 3/3 official Intel run `VALID`, cùng SHA và comparator khớp ba Intel BEFORE. Attempt AMD `INCOMPATIBLE` được lưu nhưng không tính vào nhóm. `PASS` ở đây là gate số lượng/khả năng so sánh, không tự động là approval cho G6-11, G6-13 hoặc M5.

[Aggregate G6-10](../G6-10/AFTER_AGGREGATE.md) và [JSON](../G6-10/AFTER_AGGREGATE.json) giữ mỗi run là một đơn vị thống kê, percentile tính trong run rồi tóm tắt giữa ba run; telemetry thiếu giữ là thiếu. [Báo cáo G6-11](../G6-11/BEFORE_AFTER_EVALUATION.md) đã đạt kỹ thuật: W1 `order_list` median p95/p99 giảm 24,23%/23,62%; W2 checkout median p95/p99 tăng 6,08%/8,23% nhưng dưới guard +10%; W3 C4 raw violation từ 37/45 BEFORE xuống 0/45 AFTER theo cùng protocol. Đây vẫn là **kết luận kỹ thuật chờ formal review G6-11**, chưa phải nghiệm thu G6-11.

| Kết quả chính AFTER v1 so với Intel BEFORE | Quan sát và mức kết luận |
|---|---|
| W1 `order_list` p95/p99 median giữa run | Giảm 24,23%/23,62%; đạt điều kiện cải thiện response time của ADR-002 trong nhóm official. |
| W2 checkout p95/p99 median giữa run | Tăng 6,08%/8,23%; vẫn dưới guard +10% theo median nhóm. Run 3 riêng lẻ vượt guard, nên không coi guard là SLO của mọi session. |
| W2 `cart_add` 409/deadlock | 8/5/11 lần theo ba run AFTER v1; là finding còn lại, không loại run hoặc suy diễn tính ổn định đã được cải thiện. |
| W3 C4 raw invariant violation | 37/45 BEFORE → 0/45 AFTER theo cùng official protocol; C4 sau quy tắc outcome/DB cũng 0/45 AFTER. |
| W3 C1 | 0/45 ở cả BEFORE và AFTER official; chỉ kết luận không thấy regression trong protocol này. |

**Kết luận kỹ thuật của gói G6 hiện hữu:** minimum-run gate `PASS`, aggregate và đánh giá định lượng/correctness đã có; W1 `order_list` và C4 có cải thiện quan sát được, còn W2 latency, 409/deadlock và biến động giữa run là đánh đổi/giới hạn phải công bố. Gói kỹ thuật này không đóng formal G6-11, G6-13 hoặc M5.

[G6-12](../../../huyhoang/G6/02_CORRECTNESS_EVALUATION.md) và [ma trận 20 tiêu chí ADR](../../../huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md) được tracker ghi `DONE` trong phạm vi AFTER v1. G6-12 đánh giá tính đúng đắn, truy vấn/phân trang, ranh giới phụ thuộc và phân quyền; không dùng bản tóm tắt này để thay kết quả chi tiết hoặc nới ngưỡng ADR. [G6-08](../../../huyhoang/G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) ghi disposition sự cố, nhưng chưa xác định lock cycle của các 409 AFTER v1.

Các giới hạn phải đi cùng kết luận: ba run mỗi treatment; Run 3 Intel AFTER v1 có checkout p95/p99 `68,685/99,404 ms` vượt guard **riêng run** dù median nhóm qua guard; W2 `cart_add` có 8/5/11 HTTP 409/deadlock; C1 official BEFORE đã 0/45 nên không thể định lượng mức cải thiện C1 từ diagnostic khác protocol; I/O không khả dụng không được coi là 0. Không quy nguyên nhân chính xác cho biến động Run 3 hoặc các deadlock chưa có trace. Chi tiết và biến động nằm trong G6-10/G6-11, không chép lại bảng metric tại đây.

Treatment AFTER v2 `574910d8f1f11c6100c225fd4fa6961e831b81e2` thuộc [chuỗi CA và hồ sơ review riêng](../CA_FORMAL_REVIEW_DOSSIER.md). [G6-CA aggregate/evaluation](../G6-CA/AGGREGATION_EVALUATION_REPORT.md) có minimum gate kỹ thuật `PASS` 3/3 Intel; Code Freeze v2 và bốn task CA chưa có formal approval. Không gộp v1/v2, không thay quyết định G6-09 hoặc dùng v2 để đóng G6-13 của chuỗi hiện hữu.

## Chỉ mục evidence công bố cùng báo cáo

| Mục | Evidence hiện hành | Tình trạng dùng trong G6-13 |
|---|---|---|
| Frozen treatment v1 và bundle | [Freeze đã nghiệm thu G5-07](../G5-07/ACCEPTANCE_REVIEW.md), [bundle G6-01](../G6-01/README.md), [compatibility G6-02](../G6-02/COMPATIBILITY_REPORT.md), [smoke G6-03](../G6-03/RUNTIME_ACCEPTANCE_REVIEW.md) | G6-01…03 `DONE`; giữ đúng SHA/checksum và giới hạn nguồn |
| Official AFTER v1 | [Run 1](../G6-04/RUN1_VALIDATION_REPORT.md), [Run 2](../G6-05/RUN2_VALIDATION_REPORT.md), [Run 3 Intel](../G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md), [attempt AMD](../G6-06/RUN3_VALIDATION_REPORT.md), [đối soát trước buffer](../G6-07/PRE_BUFFER_VALIDATION_REPORT.md) | Ba Intel `VALID`; AMD `INCOMPATIBLE`, không vào mẫu |
| Minimum và aggregate | [G6-09](../G6-09/MINIMUM_RUN_DECISION.md), [G6-10 MD](../G6-10/AFTER_AGGREGATE.md), [G6-10 JSON](../G6-10/AFTER_AGGREGATE.json) | Gate `PASS` 3/3; aggregate v1 đã `DONE` |
| Đánh giá và incident | [G6-11](../G6-11/BEFORE_AFTER_EVALUATION.md), [G6-12](../../../huyhoang/G6/02_CORRECTNESS_EVALUATION.md), [ADR matrix](../../../huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md), [G6-08](../../../huyhoang/G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) | G6-11 `IN_REVIEW`; G6-12/G6-08 `DONE`; giữ nguyên finding |
| Lịch sử approval có phạm vi | [Record quyết định Hoàng](../../../huyhoang/Evidence/g6-review-20261209/human-approvals.json), [tracker hiện hành](../../TASK_TRACKER.md) | Record bao phủ G6-01…07/09/10 theo SHA ghi trong đó, **không** bao phủ G6-11/13 |

## Đối soát kỹ thuật và formal acceptance

- [x] G6-09 có minimum-run gate `PASS` cho AFTER v1; G6-01…10 và G6-12 được tracker ghi `DONE` (G6-08 là task hỗ trợ sự cố đã `DONE`).
- [x] [Hồ sơ đối soát kỹ thuật G6-11](../G6-11/TECHNICAL_ACCEPTANCE_RECORD.md), báo cáo định lượng và đánh giá ADR G6-12 đã có; báo cáo G6-13 này công bố chỉ mục evidence, giới hạn và phạm vi treatment.
- [x] Chủ dự án cho phép tiếp tục kỹ thuật dù G6-11 còn `IN_REVIEW`; M5 có [hồ sơ kỹ thuật riêng](../M5_TECHNICAL_ACCEPTANCE_RECORD.md), không coi đây là formal acceptance.
- [ ] Hoàng review và có quyết định approval rõ **cho G6-11** trên phạm vi evidence hiện hành; đối soát/ghi nhận theo Git workflow rồi mới chuyển G6-11 `DONE`.
- [ ] Hoàng review/approve G6-13 trên báo cáo và chỉ mục này sau khi đối soát G6-11; tuân thủ merge/review của Git workflow trước khi xét `DONE`.
- [x] Ghi nhận rõ tiêu chí **“báo cáo hoàn thành đúng hạn”** của G6-13 không đạt: hạn 08/12/2026, công bố kỹ thuật 13/12/2026. [Quyết định chuyển tiếp](../G6_TECHNICAL_CONTINUATION_DECISION.md) không sửa hạn hoặc xóa sự trễ.
- [ ] Sau formal review và disposition tiêu chí trễ hạn, ghi quyết định nghiệm thu M5. Minimum-run `PASS` và M5 acceptance là hai quyết định khác nhau.

**Còn chờ:** approval/closure G6-11 và G6-13, review/merge PR theo Git workflow và disposition tiêu chí trễ hạn cho formal M5. Formal review chuỗi CA/Code Freeze v2 là hồ sơ độc lập, không phải dependency của M5 hiện hữu.
