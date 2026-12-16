# Kết quả từng lần chạy chính thức

Bảng ghi **từng phiên Intel được đưa vào thống kê**, sau đó liệt kê các lần chạy chính thức ngoài mẫu và lý do. p95/p99 là phân vị **trong từng phiên** (ms), chưa phải trung vị nhóm. Cột `409` đếm phản hồi của `cart_add` trong tải ghi; cột “vi phạm tồn kho” ghi số vòng có trạng thái cuối sai trên 15 vòng quản trị viên/thanh toán. Mỗi dòng dẫn tới báo cáo hoặc ZIP gốc; [dữ liệu tổng hợp JSON](../evidence/G6-CA/AGGREGATION_EVALUATION.json) giữ mã phiên, SHA-256 đầy đủ của ZIP và các chỉ số đo.

| Cấu hình ứng dụng | Phiên Intel | Danh sách đơn p95 / p99 (ms) | Thanh toán p95 / p99 (ms) | `cart_add` 409 | Vi phạm tồn kho | Bằng chứng |
|---|---:|---:|---:|---:|---:|---|
| Hệ thống ban đầu | 1 | 25,028 / 35,182 | 41,996 / 60,579 | 10 | 12/15 | [ZIP](../evidence/g2.5/2026-11-21/g25-before-20261121T103301Z-evidence.zip), [xác minh phiên](../evidence/g2.5/2026-11-21/run-02/acceptance.md) |
| Hệ thống ban đầu | 2 | 28,398 / 33,971 | 51,516 / 73,407 | 15 | 12/15 | [ZIP](../evidence/g2.5/2026-11-21/g25-before-20261121T145826Z-evidence.zip), [xác minh phiên](../evidence/g2.5/2026-11-21/run-04/acceptance.md) |
| Hệ thống ban đầu | 3 | 27,032 / 32,126 | 47,810 / 69,858 | 4 | 13/15 | [ZIP](../evidence/g2.5/2026-11-21/g25-before-20261121T151926Z-evidence.zip), [xác minh phiên](../evidence/g2.5/2026-11-21/run-05/acceptance.md) |
| Phiên bản cải tiến lần đầu | 1 | 20,482 / 25,608 | 50,716 / 71,740 | 8 | 0/15 | [Báo cáo](../evidence/G6-04/RUN1_VALIDATION_REPORT.md), [ZIP](../evidence/G6-04/g604-after-run1-20261208T145307Z-evidence.zip) |
| Phiên bản cải tiến lần đầu | 2 | 20,004 / 25,949 | 50,297 / 75,608 | 5 | 0/15 | [Báo cáo](../evidence/G6-05/RUN2_VALIDATION_REPORT.md), [ZIP](../evidence/G6-05/g605-after-run2-20261208T155303Z-evidence.zip) |
| Phiên bản cải tiến lần đầu | 3 | 21,019 / 31,325 | **68,685 / 99,404** | 11 | 0/15 | [Báo cáo](../evidence/G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md), [ZIP](../evidence/G6-06/g606-after-run3-20261208T164511Z-evidence.zip) |
| Phiên bản cải tiến cuối cùng | 1 | 24,264 / 32,882 | 51,301 / 75,163 | 0 | 0/15 | [Báo cáo](../evidence/G6-CA/OFFICIAL_RUN1_VALIDATION_REPORT.md), [ZIP](../evidence/G6-CA/g6ca-r1-20261210T040200Z-575ccb74bd524062a098564e49db942b-evidence.zip) |
| Phiên bản cải tiến cuối cùng | 2 | 18,431 / 25,277 | 41,533 / 59,967 | 0 | 0/15 | [Báo cáo](../evidence/G6-CA/OFFICIAL_RUN2_VALIDATION_REPORT.md), [ZIP](../evidence/G6-CA/g6ca-r2-20261210T042749Z-ce23567764d040d69d829e7f4b684393-evidence.zip) |
| Phiên bản cải tiến cuối cùng | 3 | 18,973 / 25,563 | 49,025 / 74,411 | 0 | 0/15 | [Báo cáo](../evidence/G6-CA/OFFICIAL_RUN3_VALIDATION_REPORT.md), [ZIP](../evidence/G6-CA/g6ca-r3-20261210T045315Z-128c2420ee0b4853ae2a1282a1b3b856-evidence.zip) |

Hệ thống ban đầu có một vòng lỗi máy chủ khi hai thao tác thanh toán cùng dùng một giỏ trong tổng số 45 vòng; hai phiên bản cải tiến không ghi nhận lỗi này. Cả ba nhóm đều có 0/45 vi phạm khi hai thao tác thanh toán cùng món theo giao thức chính thức. Phản hồi 409 trong tải ghi là kết quả của ứng dụng và vẫn được tính theo đúng giao thức. [Bảng tổng hợp](11-before-after-evaluation.md) ghi trung vị và khoảng dao động của cả ba phiên, thay vì chỉ lấy phiên có kết quả tốt nhất.

## Các lần chạy chính thức ngoài mẫu Intel

| Lần chạy | Kết quả và lý do không ghép với nhóm Intel | Bằng chứng |
|---|---|---|
| Hệ thống ban đầu, phiên AMD thứ nhất | Phiên hợp lệ trên AMD EPYC 7B12, có 16 yêu cầu HTTP thất bại ở tải ghi và 8/15 vòng quản trị viên/thanh toán vi phạm. CPU khác Intel nên không ghép mẫu. | [Xác minh phiên](../evidence/g2.5/2026-11-21/run-01/acceptance.md), [ZIP](../evidence/g2.5/2026-11-21/g25-before-20261121T081712Z-evidence.zip) |
| Hệ thống ban đầu, phiên AMD thứ hai | Phiên hợp lệ, so sánh được với phiên AMD thứ nhất; có 15 phản hồi từ chối nghiệp vụ ở tải ghi và 9/15 vòng quản trị viên/thanh toán vi phạm. Nhóm AMD chỉ có hai phiên, dưới mức tối thiểu ba phiên. | [Xác minh phiên](../evidence/g2.5/2026-11-21/run-03/acceptance.md), [ZIP](../evidence/g2.5/2026-11-21/g25-before-20261121T144102Z-evidence.zip) |
| Phiên bản cải tiến lần đầu, lần chạy AMD | ZIP và giao thức hợp lệ nhưng bộ đối chiếu báo khác `hardware.cpu_model`; có 16 phản hồi `cart_add` 409, p95/p99 thanh toán 39,588/56,852 ms. Trong 2/15 vòng có nhãn vi phạm gốc, đối chiếu phản hồi và cơ sở dữ liệu cuối xác định 0/15 vi phạm thực. Không so độ trễ AMD với Intel. | [Phân loại](../evidence/G6-06/RUN3_VALIDATION_REPORT.md), [ZIP](../evidence/G6-06/g606-after-run3-20261208T162726Z-evidence.zip) |
| Phiên bản cải tiến cuối cùng, lần chạy chính thức đầu tiên | ZIP đạt CRC và 14 checksum nhưng MySQL không khởi động; bộ chạy ghi `HARNESS_FAILURE`, chưa nạp dữ liệu hoặc tạo tải chính thức. Nhóm thực hiện một phiên mới và giữ nguyên ZIP lỗi. | [Phân tích](../evidence/G6-CA/RUN1_HARNESS_FAILURE_ANALYSIS.md), [ZIP](../evidence/G6-CA/g6ca-after-v2-run1-20261210T034951Z-725579ffe7194119836039a1656bdb3f-evidence.zip) |

Hai smoke test thất bại trên mã nguồn và JAR ứng viên cũ có [bằng chứng riêng](08-smoke-testing.md), **không phải** lần chạy chính thức trong bảng này. Các phiên AMD và lỗi khởi động được giữ để kiểm tra việc chọn mẫu. Mã băm đầy đủ và điều kiện so sánh của từng phiên nằm trong [manifest và bản tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION.json).
