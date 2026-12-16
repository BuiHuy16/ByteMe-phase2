# Benchmark tải trên Kaggle

## Thiết lập phiên

Mỗi lần đo chính thức dùng một phiên Kaggle CPU mới, gắn bộ dữ liệu riêng chứa ứng dụng, JAR và các công cụ Java 21.0.13, MySQL 8.4.13, k6 0.55.2. Bộ chạy nạp dữ liệu chuẩn, khởi động tải, đo đọc, đặt lại dữ liệu, đo ghi, đặt lại dữ liệu, chạy ba tình huống tranh chấp rồi làm nguội và đặt lại lần cuối. [Cấu hình cố định](../../../benchmarks/phase2/kaggle/configuration-lock.json) xác định giao thức; [mã chạy](../../../benchmarks/phase2/kaggle/kaggle_runtime.py) tạo manifest, ghi tài nguyên, cơ sở dữ liệu, GC và ZIP có `SHA256SUMS.txt`. Các notebook thực thi được giữ tại [`kaggle/script`](../../../kaggle/script/); mã trong tên file là định danh truy vết artifact.

Trước khi tổng hợp, bộ xác minh kiểm CRC của ZIP, từng checksum, đủ giai đoạn và thời lượng, cấu hình `standard`, mã nguồn và JAR, dữ liệu và trạng thái đặt lại, số liệu giám sát, bước dọn môi trường và dấu hiệu lộ bí mật. [Công cụ đối chiếu](../../../benchmarks/phase2/kaggle/compare_manifests.py) so CPU, hạn mức, bộ nhớ, hệ điều hành, bộ công cụ, lược đồ, cấu hình và tải với [nhóm Intel ban đầu](../evidence/g2.5/2026-11-21/before-baseline-intel.md). Kết quả AMD không ghép với Intel dù ZIP và tải hợp lệ. Mã nguồn và JAR khác nhau giữa ba nhóm theo mục đích so sánh; các điều kiện ngoài ứng dụng phải tương thích.

## Các nhóm và lần chạy ngoài mẫu thống kê

| Nhóm | Phiên trong nhóm Intel | Phần không cộng vào nhóm |
|---|---:|---|
| Hệ thống ban đầu | Ba phiên Intel trong năm lần chạy; [bảng chọn mẫu](../evidence/g2.5/2026-11-21/before-baseline-intel.md) | Hai phiên AMD có bằng chứng hợp lệ nhưng khác CPU với nhóm Intel. |
| Phiên bản cải tiến lần đầu | Ba phiên Intel cùng mã nguồn và JAR; [quyết định chọn mẫu](../evidence/G6-09/MINIMUM_RUN_DECISION.md) | Một lần chạy AMD cùng giao thức không khớp CPU Intel; ZIP và số liệu được giữ riêng. |
| Phiên bản cải tiến cuối cùng | Ba phiên Intel cùng mã nguồn và JAR mới; [báo cáo tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) | Hai smoke test thất bại trên mã ứng viên cũ và một ZIP có trạng thái `HARNESS_FAILURE` do MySQL không khởi động trước khi chạy tải. |

Một lần chạy có phản hồi 409 do xung đột nghiệp vụ hoặc có độ trễ cao vẫn được giữ nếu giao thức chính thức, tính toàn vẹn dữ liệu và điều kiện so sánh đều đạt. Ví dụ, phiên Intel thứ ba của phiên bản cải tiến lần đầu có 11 phản hồi `cart_add` 409 và p95/p99 thanh toán vượt ngưỡng riêng phiên nhưng vẫn là `VALID`; [báo cáo phiên](../evidence/G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md) ghi rõ kết quả. Ngược lại, độ trễ tốt ở phiên AMD không được dùng để làm giảm trung vị của nhóm Intel. [Bảng từng phiên](10-run-results.md) thể hiện cả hai trường hợp.

Mỗi nhóm có ba phiên hợp lệ, đạt cỡ mẫu tối thiểu đã định nhưng chưa đạt mục tiêu năm phiên. Kaggle không cung cấp một số số liệu I/O của tiến trình; các trường này được ghi là thiếu, không thay bằng 0. Thống kê truy vấn MySQL, CPU/RSS và GC giúp giải thích xu hướng nhưng không thay thế dấu vết SQL theo từng yêu cầu. ZIP và [báo cáo tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) xác định kết quả cuối; hồ sơ lập trước khi chạy phản ánh thời điểm biên soạn của chúng.
