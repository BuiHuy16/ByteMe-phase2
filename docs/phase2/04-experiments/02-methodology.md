# Phương pháp thực nghiệm

## Mục tiêu và cấp bằng chứng

Thực nghiệm kiểm cả tính đúng đắn lẫn chi phí. Phép chẩn đoán dùng dữ liệu thử nhỏ để tạo thứ tự thực thi xen kẽ hoặc ghi trực tiếp SQL; kết quả giải thích cơ chế nhưng không phải phép đo hiệu năng. Smoke test dùng cấu hình ngắn để kiểm khả năng triển khai, tính toàn vẹn bundle, đặt lại dữ liệu, thu số liệu, dọn môi trường và phát hiện bí mật bị lộ; phân vị từ vài yêu cầu không dùng làm mốc so sánh. Benchmark chính thức dùng cấu hình chuẩn, mỗi lần chạy có cơ sở dữ liệu và phiên Kaggle mới; chỉ các lần chạy hợp lệ, cùng mã nguồn trong nhóm và đủ điều kiện đối chiếu mới được tổng hợp. Xem [cấu hình giao thức](../../../benchmarks/phase2/kaggle/configuration-lock.json), [bộ dữ liệu](../../../benchmarks/phase2/profiles.json) và [hướng dẫn bộ chạy](../../../benchmarks/phase2/kaggle/README.md).

| Thành phần | Cấu hình chuẩn và điều kiện đo |
|---|---|
| Bộ dữ liệu | 10 danh mục, 5.000 món phục vụ tải đọc, 500 đơn của một khách hàng (2 mục mỗi đơn), 20 tài khoản dành cho tải ghi với món riêng và một món dùng chung cho thử nghiệm tranh chấp. Dữ liệu nạp và đặt lại được kiểm bằng mã băm nội dung. Cấu hình smoke có 3 danh mục, 60 món, 20 đơn và 2 tài khoản dành cho tải ghi. |
| Đọc | 60 giây làm nóng, 180 giây đo. Liệt kê món, tìm món và liệt kê đơn lần lượt ở 10/5/5 yêu cầu mỗi giây. Danh sách đơn dùng trang đầu, cỡ trang 20. |
| Ghi | 10 người dùng ảo thực hiện thêm hoặc sửa giỏ, thanh toán và hủy đơn. Ghi tốc độ yêu cầu, độ trễ p50/p95/p99, lỗi HTTP và phản hồi từ chối nghiệp vụ theo từng thao tác. |
| Cạnh tranh | Ba tình huống: cùng món, cùng giỏ, quản trị viên gán tồn kho cùng checkout; 15 vòng/tình huống/phiên chính thức, 2 vòng ở smoke. Đối chiếu phản hồi HTTP với trạng thái cuối của đơn, giỏ và tồn kho. |
| Hạ tầng | Kaggle CPU Intel Xeon 2,20 GHz, quota 4 core; Ubuntu 24.04; Java 21.0.13, MySQL 8.4.13, k6 0.55.2; heap 512–768 MiB, Hikari 10, Tomcat tối đa 200, InnoDB buffer pool 512 MiB. Manifest lưu kernel/image/cgroup, checksum toolchain. |
| Đo bổ trợ | CPU/RSS backend, MySQL, driver; GC/JVM; status và Performance Schema digest MySQL; lỗi, reset và dọn môi trường. I/O không khả dụng được giữ `null`, không đổi thành 0. |

Trong pha ghi, mỗi người dùng ảo lặp chuỗi thêm món → sửa số lượng → thanh toán → hủy đơn. Bộ chạy dừng vòng hiện tại khi một bước trước bước hủy không đạt kết quả mong đợi hoặc không tìm được dữ liệu cần cho bước tiếp theo. Vì vậy, số yêu cầu ở các bước sau phụ thuộc số vòng đi qua được các bước trước. Pha ghi giữ số người dùng ảo, còn pha đọc giữ tốc độ phát yêu cầu theo từng thao tác. RPS của pha ghi là kết quả quan sát, không phải tốc độ được ấn định. [Mã tải ghi](../../../benchmarks/phase2/workloads/w2_write.js).

Toàn phiên có 30 giây làm nguội sau pha tranh chấp. Phạm vi tải thử có các giới hạn sau.

- Tải đọc dùng từ khóa tìm kiếm cố định và một khách hàng liệt kê trang đầu, với 500 đơn và hai mục mỗi đơn. Kết quả chưa bao phủ trang sâu, đơn có nhiều mục, hàng đợi của nhân viên hay các mức tốc độ khác. [Mã tải đọc](../../../benchmarks/phase2/workloads/w1_read.js).
- Tải ghi sử dụng 10 người dùng ảo, mỗi người dùng một món riêng và lặp luồng thanh toán rồi hủy đơn. Các thao tác thường ít tranh chấp tồn kho với nhau, chưa mô phỏng nhiều khách cùng đặt món phổ biến. [Mã chuẩn bị dữ liệu](../../../benchmarks/phase2/prepare_dataset.py).
- Pha đọc, ghi và tranh chấp chạy riêng. Các vòng tranh chấp chủ động ghép hai yêu cầu trên cùng dữ liệu để kiểm tính nhất quán. Tỷ lệ từ chối trong các vòng này chỉ mô tả tình huống đã tạo, còn tải hỗn hợp đọc/ghi của nhà hàng và thông lượng cực đại chưa được đo. [Mã tải tranh chấp](../../../benchmarks/phase2/workloads/w3_contention.py).

## Khóa so sánh và phân loại

[Nhóm Intel ban đầu](../evidence/g2.5/2026-11-21/before-baseline-intel.md) chọn ba phiên cùng CPU; hai phiên AMD được giữ riêng. [Công cụ đối chiếu](../../../benchmarks/phase2/kaggle/compare_manifests.py) kiểm phần cứng, hệ điều hành, Java/MySQL/k6, cấu hình, tải, lược đồ và dữ liệu. Mã nguồn và JAR khác nhau giữa các phiên bản ứng dụng nhưng phải giống nhau **trong** mỗi nhóm. ZIP nguyên vẹn trên CPU khác không tương thích với nhóm Intel; ZIP dừng trước khi chạy tải không cung cấp mẫu hiệu năng. Cấu hình `smoke` có checksum dữ liệu khác `standard`, nên CPU giống nhau cũng chưa đủ để ghép kết quả.

Mỗi nhóm cần ít nhất ba phiên Intel chính thức có trạng thái `VALID`. Phân vị được tính từ các yêu cầu **trong từng phiên**, sau đó lấy trung vị và khoảng nhỏ nhất–lớn nhất của ba giá trị; không tính phân vị trên toàn bộ yêu cầu gộp. Tốc độ yêu cầu cũng được tóm tắt theo phiên. Có thể cộng số vòng kiểm bất biến khi cùng giao thức; kết quả chẩn đoán khác giao thức được báo riêng. Chênh lệch phần trăm tính trên trung vị nhóm; nếu giá trị trước bằng 0 thì ghi “không xác định”, không suy mức cải thiện 100% từ 0/0. [Dữ liệu tổng hợp JSON](../evidence/G6-CA/AGGREGATION_EVALUATION.json) giữ giá trị từng phiên và khoảng dao động.

## Tiêu chí và giới hạn

[Quyết định kiến trúc đã duyệt](../architecture-decisions.md) định ngưỡng: không có vi phạm quản trị viên/thanh toán hay lỗi máy chủ trong 45 vòng chính thức; checkout trung vị p95 ≤52,591 ms, p99 ≤76,844 ms (cao nhất +10% so với trước); danh sách đơn có tối đa 4 câu SELECT được ghi trên mỗi yêu cầu trong kiểm thử có mục tiêu, giữ hợp đồng API/quyền, và trung vị độ trễ chính thức không vượt ngưỡng +5%. Một nhóm đạt ngưỡng không có nghĩa mọi phiên hay mọi môi trường đều đạt. Ba phiên mỗi cấu hình là cỡ mẫu tối thiểu, không phải khoảng tin cậy cho tải sản xuất; tốc độ ghi thay đổi giữa phiên, client barrier không chứng minh giao dịch giao nhau tại DB và digest top-N không gán chính xác mọi query cho endpoint.
