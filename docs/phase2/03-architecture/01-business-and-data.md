# Nghiệp vụ, dữ liệu và bất biến

ByteMe phục vụ một nhà hàng, với ba vai trò `CUSTOMER`, `EMPLOYEE`, `ADMIN`. Khách hàng tạo và hủy đơn trong phạm vi cho phép; nhân viên xác nhận và chuyển trạng thái; quản trị viên thay đổi món/tồn kho. [Đặc tả 18 use case gốc](../../phase1-archive/Project%20KTPM.md), [thiết kế cơ sở dữ liệu](../../phase1-archive/database-design.md) và [OpenAPI đang đi cùng mã nguồn](../../../src/main/resources/static/openapi.yaml) cung cấp chi tiết endpoint. Tài liệu này chỉ ghi những ràng buộc tác động trực tiếp đến Phase 2.

| Dữ liệu | Quan hệ và ràng buộc liên quan |
|---|---|
| `users`, `carts`, `cart_items` | Mỗi người dùng có tối đa một giỏ; thêm/sửa/xóa mục giỏ và checkout phải thống nhất trên giỏ đó. Unique `carts.user_id` là lớp bảo vệ cuối khi tạo giỏ lần đầu. |
| `foods` | Tồn kho không được âm; thay đổi bởi checkout, hủy đơn và quản trị viên cần được xét theo một thứ tự hợp lệ. |
| `orders`, `order_items` | Tạo đơn phải chụp tên/giá/số lượng của món; commit đơn, trừ tồn và làm sạch giỏ cùng một transaction. Hủy đơn hoàn tồn trong transaction phù hợp. |
| Vai trò và quyền sở hữu | Khách hàng chỉ được xem/thao tác đơn của mình; nhân viên có hàng đợi xử lý; route quản trị không được truy cập bằng role khác. |

Ba phép thử cạnh tranh quan trọng là: hai checkout cùng món không bán vượt số lượng; hai checkout cùng giỏ không tạo hai lần tiêu thụ; checkout đồng thời với quản trị viên gán tồn kho phải cho trạng thái cuối tương ứng một thứ tự tuần tự. Một HTTP `409` do lock conflict là thao tác **không commit**; đánh giá phải đọc cả response và DB cuối, thay vì chỉ so con số tồn kho. [Quy tắc đọc outcome/DB](../evidence/G6-03/C4_OUTCOME_EVALUATION_RULE.md) được ghi trước các lần benchmark sau cải tiến và không sửa log thô.

Đối với đọc danh sách, hợp đồng gồm lọc theo chủ sở hữu/trạng thái/loại đơn, sắp xếp `createdAt DESC, id DESC`, `total` chính xác, DTO giữ cả đơn không có mục và thứ tự mục ổn định. Cải thiện truy vấn không được đổi những hành vi này. [Bộ kiểm tra truy vấn và phân trang](../evidence/G5-04/SUMMARY.md) là evidence có mục tiêu cho các ràng buộc đó.
