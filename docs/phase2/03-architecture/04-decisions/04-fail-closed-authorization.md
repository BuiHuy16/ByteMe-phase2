# Phân quyền từ chối theo mặc định

Chuỗi bảo vệ xét các mẫu đường dẫn công khai và theo vai trò, rồi từ chối những yêu cầu không khớp mẫu nào. Quy tắc dự phòng `denyAll` áp dụng ở cuối chuỗi bảo vệ.

Cấu hình cũ đã có quy tắc cho các thao tác công khai và theo vai trò, nhưng quy tắc dự phòng cho người dùng đã xác thực có thể cho qua đường dẫn nằm ngoài mọi mẫu hiện có. [Quyết định kiến trúc](../../architecture-decisions.md) chọn kết thúc chuỗi `protectedApi` bằng `denyAll` và giữ các quy tắc hiện hữu.

[SecurityConfiguration](../../../../src/main/java/org/example/config/SecurityConfiguration.java) có hai chuỗi bảo vệ: một chuỗi cho đúng đường dẫn đăng ký và cấp token, một chuỗi cho các API còn lại. Trong chuỗi thứ hai, yêu cầu được xét theo quy tắc công khai hoặc vai trò cụ thể; đường dẫn không khớp bị chặn trước khi vào controller. Người gọi chưa xác thực hoặc cung cấp thông tin xác thực sai nhận `401`; người đã xác thực nhưng thiếu quyền nhận `403`, theo hợp đồng lỗi và quy tắc không lưu cache hiện có. Không phải mọi đường dẫn `/api/auth/**` đều công khai. [Thiết kế phân quyền](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md) ghi rõ ranh giới này.

Các quy tắc dùng wildcard như `GET /api/foods/**`, `/api/cart/**` và `GET /api/orders/**` tiếp tục áp dụng cho mọi yêu cầu khớp mẫu, kể cả endpoint được thêm sau này. Khi mở rộng API, cần đánh giá quyền kế thừa của matcher và thêm quy tắc nếu phân quyền dự kiến khác với mẫu hiện có.

Điều kiện kiểm gồm ma trận 18 thao tác × bốn loại người gọi và một đường dẫn thử **đã đăng ký** nằm ngoài mọi matcher. Bộ đếm số lần vào controller bằng 0 với các yêu cầu bị chặn, xác nhận việc từ chối xảy ra trước controller. [FailClosedAuthorizationTest](../../../../src/test/java/org/example/FailClosedAuthorizationTest.java) là nguồn kiểm tra và [báo cáo phân quyền](../../04-experiments/06-authorization.md) trình bày kết quả trước/sau cùng giới hạn của phép kiểm.
