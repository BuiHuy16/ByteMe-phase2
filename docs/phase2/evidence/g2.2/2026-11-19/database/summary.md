# Tóm tắt khởi tạo cơ sở dữ liệu

- Khối lượng dự án mới có bảy bảng dự kiến và phiên bản MySQL `8.4.13`.
- Các ràng buộc CHECK chính, duy nhất, khóa ngoại và người dùng được liệt kê trong `schema-and-constraints.txt`.
- Trước khi khởi tạo: mỗi bảng nghiệp vụ chứa các hàng 0; `stock_total=0`.
- Lệnh Seed chạy đúng 1 lần, thoát `0`.

| Bảng/số liệu | Sau hạt giống |
|---|---:|
| người dùng | 8 |
| chuyên mục | 6 |
| món ăn | 18 |
| xe đẩy | 5 |
| giỏ hàng_items | 6 |
| đơn hàng | 8 |
| đơn hàng_items | 16 |
| kho_total | 846 |

Nhóm mẫu đã xác nhận các vai trò/trạng thái dự kiến, món ăn 17 ACTIVE + 1 INACTIVE và sáu trạng thái đơn hàng được biểu thị bằng dữ liệu hạt giống.

