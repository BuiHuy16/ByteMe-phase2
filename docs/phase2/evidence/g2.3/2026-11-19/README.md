# Bằng chứng ByteMe G2.3

Cửa sổ chạy: 2026-11-19 UTC / 2026-11-20 Asia/Saigon. Đường cơ sở: `510f6415b6af535ceec77213f0b0c7d5082123f7`.

## Bản đồ hiện vật

- `environment/`: siêu dữ liệu Compose, thời gian chạy/hình ảnh/JVM/MySQL đã đã loại bỏ thông tin nhạy cảm, mô tả cơ sở/môi trường và ảnh chụp nhanh tài nguyên.
- `build/`: kết quả soạn thảo thô, dấu thời gian, mã thoát và định danh image backend.
- `startup/`: soạn thảo khởi động, trạng thái, dấu thời gian và trạng thái vùng chứa thô.
- `concurrency/`: JSON thô cho tất cả các vòng 75, đầu ra tổng hợp, nhật ký backend và phân loại được xem xét.
- `query/`: số lượng SQL nhật ký chung thô, SQL chuẩn hóa, GIẢI THÍCH/GIẢI THÍCH các kế hoạch PHÂN TÍCH, đo tỷ lệ và tóm tắt được xem xét.
- `harness/`: bản sao có thể tái tạo của các bộ công cụ chạy thử Python đã thực thi và ghi đè Compose không bí mật. Thay đổi biên tập duy nhất là mật khẩu tác nhân tạm thời được cung cấp thông qua `G23_ACTOR_PASSWORD` thay vì được nhúng.
- `cleanup/`: kiểm kê quyền sở hữu trước khi dọn dẹp, Compose đầu ra và xác minh sau khi dọn dẹp.
- `SHA256SUMS.txt`: Bản kê khai SHA-256 cho tất cả các tạo phẩm bằng chứng ngoại trừ bản thân bản kê khai.

## An toàn và khả năng tái tạo

Không có mật khẩu, mã thông báo truy cập, tiêu đề ủy quyền, nội dung khóa riêng tư/chung hoặc tệp env thời gian chạy được lưu trữ. Kết quả HTTP thô chỉ giữ lại trạng thái phản hồi và thu gọn các trường phản hồi không bí mật. Nguồn ứng dụng ban đầu, các thử nghiệm, lược đồ, hạt giống, cấu hình và tập lệnh Maven/Docker/Compose không được sửa đổi. Không có tải thử G2.4/G2.5 nào được chạy.
