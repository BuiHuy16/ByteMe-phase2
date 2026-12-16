# Đường cơ sở và môi trường G2.3

- Thư mục bằng chứng tuân theo ngày chạy `2026-11-19` UTC được yêu cầu; thực thi là 2026-11-20 ở Asia/Saigon.
- Git HEAD/nhánh: `510f6415b6af535ceec77213f0b0c7d5082123f7`, `main`.
- Lệnh khác biệt thực thi trước và sau khi chạy: `git diff --exit-code 510f6415b6af535ceec77213f0b0c7d5082123f7 -- src pom.xml compose.yaml Dockerfile .dockerignore .env.example scripts`; thoát `0`.
- Cây làm việc trước khi chạy chỉ chứa cây `docs/phase2/` đã được bỏ theo dõi. Vật liệu bộ công cụ chạy thử/thời gian chạy được đặt trong `.local/g2.3/` bị bỏ qua.
- Soạn dự án: `byteme-g23`; các cổng chỉ quay vòng `127.0.0.1:13307` (MySQL) và `127.0.0.1:18081` (backend).
- Tài nguyên chuyên dụng: `byteme-g23_mysql_data`, `byteme-g23_default`, `byteme-g23-mysql-1`, `byteme-g23-backend-1`.
- Docker Engine/client `29.9.1`, API `1.56`, Soạn `v5.6.0`, ngữ cảnh `desktop-linux`, Linux/amd64, 12 Docker CPU, RAM 7.611 GiB Docker.
- Chuyến bay trước của máy chủ đã báo cáo tổng RAM 16,473,776 KiB và RAM trống 2,888,076 KiB. Việc sử dụng tài nguyên Docker ngay trước khi thử nghiệm là khoảng 470.3 MiB cho MySQL và 458.5 MiB cho backend. Không xảy ra lỗi OOM/đĩa.
- Hình ảnh backend: `byteme-g23-backend@sha256:8bd11bf3ae9e5f7daeaf0c600c79639eae57cff13f5a719b930890fbe3b164af`, 583,684,096 byte.
- Hình ảnh MySQL: `mysql@sha256:a81d043930e51745522bd5c430961cf8286f0a23f0a9a2a6e0108f7ea71b0902`; thời gian chạy MySQL `8.4.13`.
- JVM: Temurin OpenJDK `21.0.13+9-LTS`; Khởi động Spring `3.5.16`; Ngủ đông `6.6.53.Final` từ nhật ký khởi động.
- Cơ sở dữ liệu: `REPEATABLE-READ`, autocommit `1`, InnoDB khóa chờ `50s`, kết nối tối đa `151`.
- Hikari sử dụng các giá trị mặc định cơ bản cộng với `SET time_zone = '+00:00'`; nhật ký khởi động không hiển thị ghi đè kích thước nhóm rõ ràng.
- Cơ sở dữ liệu bắt đầu với bảy bảng lược đồ và không có hàng nghiệp vụ nào; `seed.sql` gốc chưa được thay đổi hoặc tải. Mỗi vòng đồng thời sử dụng các thiết bị cố định và dọn dẹp có mục tiêu riêng biệt.
- Mật khẩu DB thời gian chạy và cặp khóa RSA-3072 mới chỉ tồn tại trong `.local/g2.3/` bị bỏ qua; không có nội dung bí mật hoặc quan trọng nào được bảo tồn ở đây.

Cấu phần phần mềm Compose đã giải quyết đã bị loại bỏ. Sáu vùng chứa không phải G2.3 được quan sát trước khi chạy thuộc về các dự án khác và không bị dừng, khởi động lại hoặc xóa.
