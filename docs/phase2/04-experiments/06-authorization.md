# Kiểm chứng chính sách phân quyền

Bài kiểm tra tập trung vào rủi ro một đường dẫn mới được cho qua chỉ vì người gọi đã xác thực. [Cấu hình hiện tại](../../../src/main/java/org/example/config/SecurityConfiguration.java) giữ các quy tắc công khai và theo vai trò cho từng thao tác, sau đó từ chối mọi yêu cầu chưa khớp. `publicAuth` chỉ bao thao tác đăng ký và lấy token; chuỗi bảo vệ có quy tắc công khai riêng cho API đọc món. JWT không hợp lệ có thể bị trả 401 trước khi xét quyền công khai, còn API công khai vẫn cho phép yêu cầu không có token.

| Phép kiểm | Kỳ vọng và quan sát |
|---|---|
| 18 thao tác × bốn loại người gọi: chưa xác thực, khách hàng, nhân viên, quản trị viên | [Bộ kiểm phân quyền](../../../src/test/java/org/example/FailClosedAuthorizationTest.java) kiểm 72 tổ hợp vai trò và mã phản hồi; các đường dẫn hiện có giữ nguyên chính sách. |
| Đường dẫn thử đã đăng ký nhưng chưa có quy tắc phân quyền | Người gọi đã xác thực nhận 403, người chưa xác thực nhận 401; bộ đếm số lần vào controller bằng 0. Mã 404 ở một đường dẫn không tồn tại chưa chứng minh bộ lọc đã chặn yêu cầu, nên phép kiểm đăng ký đường dẫn thử trước. |
| Quyền sở hữu và hợp đồng lỗi | Kiểm thử xác thực và đơn hàng tiếp tục kiểm quyền sở hữu ở tầng nghiệp vụ và controller, mã 401/403 cùng yêu cầu không lưu phản hồi vào bộ nhớ đệm. |

[Hồ sơ kiểm tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md) ghi 82/82 phép kiểm bảo mật, gồm 72/72 trường hợp trong ma trận 18 thao tác × bốn loại người gọi. [Kiểm thử API qua HTTP](../evidence/G5-02/SUMMARY.md) đạt 72/72 trường hợp phân quyền trong tổng 272/272 phép kiểm hộp đen; bốn yêu cầu tới đường dẫn chưa liệt kê bị từ chối đúng mã 401/403. Hai tổng 82 và 272 thuộc hai bộ kiểm khác nhau, không cộng thành một mẫu số. Kết quả chỉ xác nhận chính sách từ chối mặc định trong phạm vi đường dẫn và dữ liệu thử đã kiểm; mỗi API mới vẫn cần chính sách và kiểm thử riêng.
