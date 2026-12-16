# Kiểm tra điều kiện môi trường Docker

## Git và chuỗi công cụ

- HEAD `510f6415b6af535ceec77213f0b0c7d5082123f7`, nhánh `main`; nội dung cơ bản thoát ra khác nhau `0`.
- Máy khách/máy chủ Docker `29.9.1`, API `1.56`, ngữ cảnh `desktop-linux`, Linux/amd64.
- Docker Soạn `v5.6.0`.
- Docker VM: CPU 12, bộ nhớ byte 8,171,769,856, lớp phủ tại `/var/lib/docker`.
- Bộ nhớ vật lý của máy chủ: tổng số 16,473,776 KiB; 2,720,852 KiB miễn phí khi chiếu trước.
- Ổ đĩa `D:` trống: 34,908,233,728 byte (~32.51 GiB).

## Kiểm tra trước sự cô lập và quyền sở hữu

- Cổng `13306` và `18080` không có quá trình nghe.
- Không có container, mạng hoặc khối lượng nào mang theo `com.docker.compose.project=byteme-g22` trước khi triển khai.
- Các tài nguyên chia sẻ hiện có đã được kiểm kê và không bị ảnh hưởng.
- Đã giải quyết các ràng buộc: MySQL `127.0.0.1:13306→3306`, backend `127.0.0.1:18080→8080`.
- Tập được đặt tên duy nhất: `byteme-g22_mysql_data`.
- Mạng mặc định duy nhất: `byteme-g22_default`.

## Môi trường và những yêu cầu chính

- Các biến DB bắt buộc được cung cấp thông qua tệp env thời gian chạy bị bỏ qua được tạo; các giá trị không bao giờ được thêm vào bằng chứng.
- Một cặp RSA 3072-bit chuyên dụng đã được tạo trong `.local/g22/keys` bị bỏ qua; số riêng tư/công khai trùng khớp.
- Ghi đè soạn thảo chỉ thay thế backend `/run/auth` bằng liên kết chỉ đọc chuyên dụng.
- Vùng chứa UID/GID `10001` đọc thành công cả hai tệp chính mà không làm lộ nội dung.

## Đánh giá an toàn cho tập lệnh hộp đen

- Mục tiêu HTTP có thể được cấu hình thông qua `BYTEME_BASE_URL`; được đặt thành `http://127.0.0.1:18080`.
- SQL chọn `docker compose exec mysql`; `COMPOSE_PROJECT_NAME=byteme-g22` liên kết nó với dịch vụ MySQL bị cô lập.
- Đồ đạc sử dụng tiền tố `api_test_<hex>` ngẫu nhiên.
- Dọn dẹp chỉ phát hiện ID người dùng/danh mục cho tiền tố đó, xóa các hàng phụ thuộc trong một giao dịch và so sánh số lượng hàng cộng với tổng hàng tồn kho với đường cơ sở của nó.
- Đầu ra là `.local/endpoint-test-results.json`; nó không tồn tại trước khi chạy, được sao chép thành bằng chứng và sau đó bị loại bỏ cùng với các bí mật tạm thời khác.

