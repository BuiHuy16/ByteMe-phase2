# G6-09 — Quyết định cuối về số run Intel AFTER tối thiểu

**Quyết định ngày 09/12/2026: minimum-run gate `PASS`.** Có đúng ba official Intel AFTER run được phân loại `VALID`, cùng frozen application SHA `780193d86361833453c771c74174de83f9b55c0b` và JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. Mức yêu cầu trong [TASK_TRACKER.md](../../TASK_TRACKER.md) là **≥3 Intel run hợp lệ cùng SHA**. Không trộn attempt AMD hoặc SHA khác vào nhóm.

## Nhóm run dùng để chốt gate

| Run được chọn | ZIP SHA-256 | Phân loại và đối chiếu |
| --- | --- | --- |
| [G6-04 Run 1](../G6-04/RUN1_VALIDATION_REPORT.md), [ZIP](../G6-04/g604-after-run1-20261208T145307Z-evidence.zip) | `d2312d0ece85cf1fd445499aa9770ac283e373105bcbc4be82bed92a46ad56ef` | Intel `VALID`; official/integrity đạt; comparator G2.5 khớp Intel BEFORE. |
| [G6-05 Run 2](../G6-05/RUN2_VALIDATION_REPORT.md), [ZIP](../G6-05/g605-after-run2-20261208T155303Z-evidence.zip) | `66fe926471708707257988d63f4e0982391b0e15d9fc2b20357381f4cfb9bbf6` | Intel `VALID`; official/integrity đạt; comparator G2.5 khớp Intel BEFORE. |
| [G6-06 Run 3 Intel](../G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md), [ZIP](../G6-06/g606-after-run3-20261208T164511Z-evidence.zip) | `14a9a50805553bbe614274dfca2e7ec8a847287a92f8f959b84a0669ed3eaf7d` | Intel `VALID`; official/integrity đạt; comparator G2.5 khớp Intel BEFORE. |

[Báo cáo G6-07](../G6-07/PRE_BUFFER_VALIDATION_REPORT.md) đã kiểm tra lại hash, checksum entry, frozen treatment, profile `standard`, dataset và comparator repository G2.5 với cả ba Intel BEFORE manifest: mọi run trong bảng đều `comparable=true`, `mismatches=[]`. Các run có run ID và ZIP riêng. Bằng chứng hiện có đủ **3/3 run**; số run Intel còn thiếu để đạt minimum là **0**.

[Attempt G6-06 AMD](../G6-06/RUN3_VALIDATION_REPORT.md), [ZIP gốc](../G6-06/g606-after-run3-20261208T162726Z-evidence.zip) SHA-256 `aa48289baf6a5d54ccd055ac6d408573f0cfd463b23aa66a2007bd962447dcb1` giữ nguyên phân loại `INCOMPATIBLE`: CPU `AMD EPYC 7B12` khác Intel BEFORE. Attempt này được bảo quản, không tính vào 3 run và không đưa vào aggregate Intel.

## Quyết định chạy bù và stretch run

- **Không cần chạy bù** để đạt minimum gate vì đã có ba run Intel `VALID` cùng frozen SHA.
- Huy quyết định **không chạy thêm stretch run 4–5**. Đây là quyết định dừng ở mức mẫu tối thiểu, không thay đổi ngưỡng ≥3 hoặc phân loại của các attempt đã có.
- Giữ nguyên các finding trong ba run: W2 có 8/5/11 HTTP 409 tại `POST /api/cart/items`; checkout p95/p99 của Run 3 Intel vượt ngưỡng theo dõi G4-A. Các finding này là kết quả đo phải đi vào đánh giá sau, không bị xóa để đạt gate. W3 Intel C1/C2/C4 đều 0/45 raw violation và 0 server-error; C4 sau quy tắc bổ sung cũng 0/45. Gate ở đây chỉ chốt **số lượng run hợp lệ**, không thay thế đánh giá hiệu năng/tính đúng đắn hoặc kết luận M5.

**Kết quả acceptance G6-09: `PASS` cho minimum-run gate.** G6-09 có decision record và evidence liên kết; trạng thái task trong tracker vẫn `IN_PROGRESS` đến khi công bố/review theo Git workflow. Không ghi approval của Hoàng. G6-10/11 và các đánh giá tiếp theo chưa được triển khai trong quyết định này.
