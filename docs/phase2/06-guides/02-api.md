# Sử dụng API

Hợp đồng chính thức nằm trong [OpenAPI YAML](../../../src/main/resources/static/openapi.yaml); khi chạy ứng dụng, truy cập `/openapi.yaml` hoặc `/swagger-ui/index.html`. Bảng dưới đây tóm tắt route từ [các controller](../../../src/main/java/org/example/controller/) và [cấu hình bảo mật](../../../src/main/java/org/example/config/SecurityConfiguration.java), không thay thế schema request/response trong OpenAPI.

| Nhóm | Route chính | Quyền |
|---|---|---|
| Tài khoản | `POST /api/auth/register`, `/api/auth/token` | Công khai theo đúng hai đường dẫn |
| Món ăn | `GET /api/foods`, `/{id}`, `/search`; `POST /api/foods`; `PUT`, `DELETE /api/foods/{id}` | Đọc công khai; ghi chỉ quản trị viên |
| Giỏ | `GET /api/cart`; `POST /api/cart/items`; `PUT`, `DELETE /api/cart/items/{id}` | Khách hàng đã xác thực |
| Đơn | `POST /api/orders`; `GET /api/orders`, `/{id}`; `DELETE /api/orders/{id}`; `POST /api/orders/{id}/confirm`; `PUT /api/orders/{id}/status` | Khách hàng chỉ đọc và hủy đơn của mình, đồng thời có thể tạo đơn. Nhân viên đọc đơn, xác nhận và đổi trạng thái. Tầng nghiệp vụ áp dụng phạm vi đơn khi đọc chi tiết hoặc danh sách. |

Yêu cầu không khớp bất kỳ mẫu phân quyền nào sẽ bị từ chối theo mặc định. Các đường dẫn khớp wildcard kế thừa quyền của mẫu tương ứng. Yêu cầu đến API được bảo vệ mà thiếu hoặc sai thông tin xác thực nhận `401`, người dùng đã xác thực nhưng thiếu quyền nhận `403`. Tranh chấp khóa dự kiến và tài khoản trùng trả `409` theo từng hợp đồng lỗi. [Ma trận phân quyền và kiểm thử hộp đen](../04-experiments/06-authorization.md) ghi phạm vi 18 thao tác, bốn loại người gọi và kết quả HTTP. Mã lỗi, trường JSON và tham số phân trang hoặc lọc được mô tả trong OpenAPI và bộ kiểm API hiện hành.
