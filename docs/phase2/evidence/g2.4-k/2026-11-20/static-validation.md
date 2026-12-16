# Xác thực tĩnh

## Xuất xứ

- Đường cơ sở của giao thức/ứng dụng: `510f6415b6af535ceec77213f0b0c7d5082123f7`.
- HEAD repository/bộ công cụ được quan sát trong quá trình thích ứng: `24b3ace314365bc2b727928fae2243c605b4c87c`.
- Baseline là tổ tiên của công cụ HEAD.
- Khác biệt từ đường cơ sở đến công cụ HEAD và cây làm việc qua nguồn ứng dụng, POM, Compose, Dockerfile và các đường dẫn tập lệnh thời gian chạy: thoát `0`.
- Tệp kê khai gói tách biệt `repository_sha` và `application_sha`.

## Kiểm tra trình phân tích cú pháp và đóng gói

| Kiểm tra | Kết quả |
|---|---|
| Chia sẻ `prepare_dataset.py` AST | PASS |
| Chia sẻ W3 AST | PASS |
| Kaggle thời gian chạy/bộ so sánh/bộ tạo AST | PASS |
| Trình phân tích cú pháp PowerShell của trình tạo gói | PASS |
| Khóa cấu hình JSON | PASS |
| Máy tính xách tay JSON | PASS |
| Mỗi ô mã sổ tay AST | PASS |
| Bundle-builder chạy khô | PASS — Tệp 14, lỗi thiếu/băm 0 |
| Kiểm tra đóng thất bại cục bộ trong thời gian chạy | PASS — trạng thái FAIL, lý do rõ ràng không phải Kaggle, bí mật thời gian chạy đã bị xóa |
| Thử nghiệm cặp điều trị so sánh Manifest | PASS — cho phép SHA ứng dụng khác nhau |
| Kiểm tra phần cứng của bộ so sánh Manifest | PASS — mẫu CPU khác bị từ chối |

Gói chạy thử đã sử dụng tệp giả thay cho JAR và chỉ chứng minh logic kê khai/sao chép. Các cuộc gọi Java, MySQL, k6, API backend, tạo và đặt lại tập dữ liệu tiêu chuẩn chưa chạy trên Kaggle.

## Thiết kế tương thích

Trình tạo dùng chung và W3 mặc định ở chế độ `compose` ban đầu. Kaggle chuyển `--db-mode direct` cùng với cài đặt kết nối vòng lặp và tên biến môi trường cho mật khẩu. W1/W2 không thay đổi. Sổ tay mới từ chối thời gian chạy không phải Kaggle, đầu vào không rõ ràng, đường cơ sở/xuất xứ không khớp, tổng kiểm tra gói không khớp, phiên bản công cụ không chính xác hoặc đặt lại không thành công.
