# Triển khai ứng dụng

Ứng dụng Java 21 dùng Spring Boot, MySQL 8.4 và khóa RSA cho JWT. [Cấu hình Compose](../../../compose.yaml) chạy `mysql` và `backend`, chỉ mở cổng trên `127.0.0.1`; backend chờ MySQL healthy. Schema được nạp từ `src/main/resources/db/schema.sql` khi volume mới được tạo. Seed mẫu là bước riêng, không tự chạy theo mỗi lần khởi động.

## Môi trường phát triển bằng Docker

1. Cài Java 21, Docker Compose và Python 3; bước sinh khóa cần thư viện `cryptography==50.0.2` như [README gốc](../../../README.md#3-cài-đặt-và-khởi-chạy).
2. Tạo khóa bằng `scripts/generate-keys.py`, rồi chuẩn bị bản sao chỉ đọc cho container bằng `scripts/prepare-docker-keys.py`. Không đưa private key vào Git hoặc evidence ZIP.
3. Chạy `docker compose up --build -d`. Kiểm `docker compose ps` và `http://localhost:8080/actuator/health`. OpenAPI ở `http://localhost:8080/openapi.yaml`, giao diện ở `/swagger-ui/index.html`.
4. Nếu cần dữ liệu mẫu, nạp `src/main/resources/db/seed.sql` bằng lệnh trong README gốc. Không nạp seed vào cơ sở dữ liệu của benchmark; harness có fixture và checksum riêng.

Biến cấu hình Compose gồm `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD`, `DB_ROOT_PASSWORD`, `DB_PORT`, `SERVER_PORT`. Giá trị mặc định trong [compose.yaml](../../../compose.yaml) chỉ phục vụ local. Backend lấy `DB_URL`, tài khoản DB và hai đường dẫn khóa `AUTH_JWT_PRIVATE_KEY_FILE`/`AUTH_JWT_PUBLIC_KEY_FILE`; file khóa được mount chỉ đọc từ `.local/docker-keys`. Với môi trường khác, cấp secret ngoài repository và đối chiếu biến môi trường trước khi mở cổng công khai.

Chạy JVM trên host cũng được mô tả trong [README gốc](../../../README.md); khi đó `DB_URL` trỏ về MySQL local. [Hồ sơ smoke Docker](../evidence/G5-05/SUMMARY.md) ghi build, health, API/OpenAPI và dọn môi trường trên một Compose project cô lập. Kết quả đó thuộc mã nguồn và JAR đã ghi trong record; triển khai mới cần kiểm lại theo môi trường thực tế.
