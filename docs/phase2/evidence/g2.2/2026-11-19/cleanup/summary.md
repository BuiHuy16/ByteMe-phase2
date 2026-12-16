# Tóm tắt dọn dẹp

- Quyền sở hữu đã được nhãn dự án Compose xác minh trước khi xóa.
- Đã loại bỏ: container `byteme-g22-backend-1`, `byteme-g22-mysql-1`; mạng `byteme-g22_default`; khối lượng `byteme-g22_mysql_data`.
- Đầu ra `docker compose ... down -v --remove-orphans`: `0`.
- Kiểm tra sau: Vùng chứa dự án 0, mạng dự án 0, khối lượng dự án 0, trình nghe 0 trên các cổng 13306/18080.
- Các container dùng chung vẫn đang chạy: `aws-cloud-mailpit-1`, `busbooking-backend`, `busbooking-db`, `learncloud-db`.
- Được giữ lại có chủ ý: hình ảnh cục bộ bất biến `byteme-g22-backend:latest` / `sha256:374e18…` dưới dạng tạo phẩm bản dựng G2.2.
- Đã xóa sau khi sao chép bằng chứng: đã tạo khóa RSA, env bí mật thời gian chạy, bỏ qua ghi đè/trình tạo Compose và `.local/endpoint-test-results.json`.

Cả hai kích thước dọn dẹp đều đạt: dọn dẹp thiết bị cố định hộp đen và dọn dẹp dự án Docker. `cleanupVerified=true`.

