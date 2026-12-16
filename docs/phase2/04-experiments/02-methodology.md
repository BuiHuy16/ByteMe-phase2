# Phương pháp thực nghiệm

## Mục tiêu và cấp bằng chứng

Thực nghiệm kiểm cả tính đúng đắn lẫn chi phí. Phép chẩn đoán dùng dữ liệu thử nhỏ để tạo thứ tự thực thi xen kẽ hoặc ghi trực tiếp SQL; kết quả giải thích cơ chế nhưng không phải phép đo hiệu năng. Smoke test dùng cấu hình ngắn để kiểm khả năng triển khai, tính toàn vẹn bundle, đặt lại dữ liệu, thu số liệu, dọn môi trường và phát hiện bí mật bị lộ; phân vị từ vài yêu cầu không dùng làm mốc so sánh. Benchmark chính thức dùng cấu hình chuẩn, mỗi lần chạy có cơ sở dữ liệu và phiên Kaggle mới; chỉ các lần chạy hợp lệ, cùng mã nguồn trong nhóm và đủ điều kiện đối chiếu mới được tổng hợp. Xem [cấu hình giao thức](../../../benchmarks/phase2/kaggle/configuration-lock.json), [bộ dữ liệu](../../../benchmarks/phase2/profiles.json) và [hướng dẫn bộ chạy](../../../benchmarks/phase2/kaggle/README.md).

| Thành phần | Profile chuẩn / điều kiện |
|---|---|
| Dataset | 10 category, 5.000 food, 500 order đọc (2 item/order), 20 actor ghi; seed/reset có logical checksum. Profile smoke chỉ 3 category, 60 food, 20 order, 2 actor ghi. |
| Đọc | 60 giây warm-up, 180 giây đo, 30 giây cooldown; food list/search/order list lần lượt 10/5/5 RPS; danh sách đơn size 20. |
| Ghi | 10 virtual users chạy thêm/sửa giỏ, checkout và hủy; ghi request/giây, latency p50/p95/p99, lỗi HTTP và business rejection theo thao tác. |
| Cạnh tranh | Ba tình huống: cùng món, cùng giỏ, quản trị viên gán tồn kho cùng checkout; 15 vòng/tình huống/phiên chính thức, 2 vòng ở smoke. Đọc cả HTTP outcome lẫn order/cart/stock cuối. |
| Hạ tầng | Kaggle CPU Intel Xeon 2,20 GHz, quota 4 core; Ubuntu 24.04; Java 21.0.13, MySQL 8.4.13, k6 0.55.2; heap 512–768 MiB, Hikari 10, Tomcat tối đa 200, InnoDB buffer pool 512 MiB. Manifest lưu kernel/image/cgroup, checksum toolchain. |
| Đo bổ trợ | CPU/RSS backend, MySQL, driver; GC/JVM; status và Performance Schema digest MySQL; lỗi, reset và dọn môi trường. I/O không khả dụng được giữ `null`, không đổi thành 0. |

## Khóa so sánh và phân loại

[Nhóm Intel ban đầu](../evidence/g2.5/2026-11-21/before-baseline-intel.md) chọn ba phiên cùng CPU; hai phiên AMD được giữ riêng. [Công cụ đối chiếu](../../../benchmarks/phase2/kaggle/compare_manifests.py) kiểm phần cứng, hệ điều hành, Java/MySQL/k6, cấu hình, tải, lược đồ và dữ liệu. Mã nguồn và JAR khác nhau giữa các phiên bản ứng dụng nhưng phải giống nhau **trong** mỗi nhóm. ZIP nguyên vẹn trên CPU khác không tương thích với nhóm Intel; ZIP dừng trước khi chạy tải không cung cấp mẫu hiệu năng. Cấu hình `smoke` có checksum dữ liệu khác `standard`, nên CPU giống nhau cũng chưa đủ để ghép kết quả.

Mỗi nhóm cần ít nhất ba phiên Intel chính thức có trạng thái `VALID`. Phân vị được tính từ các yêu cầu **trong từng phiên**, sau đó lấy trung vị và khoảng nhỏ nhất–lớn nhất của ba giá trị; không tính phân vị trên toàn bộ yêu cầu gộp. Tốc độ yêu cầu cũng được tóm tắt theo phiên. Có thể cộng số vòng kiểm bất biến khi cùng giao thức; kết quả chẩn đoán khác giao thức được báo riêng. Chênh lệch phần trăm tính trên trung vị nhóm; nếu giá trị trước bằng 0 thì ghi “không xác định”, không suy mức cải thiện 100% từ 0/0. [Dữ liệu tổng hợp JSON](../evidence/G6-CA/AGGREGATION_EVALUATION.json) giữ giá trị từng phiên và khoảng dao động.

## Tiêu chí và giới hạn

[Quyết định kiến trúc đã duyệt](../architecture-decisions.md) định ngưỡng: không có vi phạm quản trị viên/thanh toán hay lỗi máy chủ trong 45 vòng chính thức; checkout trung vị p95 ≤52,591 ms, p99 ≤76,844 ms (cao nhất +10% so với trước); danh sách đơn ≤4 captured SELECT/request trong test có mục tiêu, giữ hợp đồng API/quyền, và trung vị độ trễ chính thức không vượt ngưỡng +5%. Một nhóm đạt ngưỡng không có nghĩa mọi phiên hay mọi môi trường đều đạt. Ba phiên mỗi cấu hình là cỡ mẫu tối thiểu, không phải khoảng tin cậy cho tải sản xuất; tốc độ ghi thay đổi giữa phiên, client barrier không chứng minh giao dịch giao nhau tại DB và digest top-N không gán chính xác mọi query cho endpoint.
