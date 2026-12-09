# G4-CA — Báo cáo kiểm chứng kỹ thuật trên nhánh cục bộ

**Ngày:** 09/12/2026. **Người phụ trách:** Bùi Công Huy. **Người thẩm định chính thức:** Nguyễn Văn Huy Hoàng (chưa thẩm định tại thời điểm lập báo cáo). **Trạng thái tại thời điểm lập báo cáo:** kiểm tra tính đúng đắn có mục tiêu và các cổng G4-A bị ảnh hưởng đều `PASS`; G4-CA vẫn `IN_PROGRESS` vì chưa commit/push/PR/thẩm định, chưa đánh giá hiệu năng hoặc nguyên nhân gốc của deadlock W2. Chưa triển khai G5-CA hoặc đóng băng lại mã nguồn.

## Mã nguồn và phạm vi

- Base `origin/main` sau PR #22: `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`; G3-CA local commit `9496aa9`.
- Thay đổi G4-CA chưa commit: `CartService.addToCart/updateCartItem/removeCartItem` cùng `UserRepository.findByIdForUpdate`, và test `CartMutationConcurrencyIntegrationTest`. Không sửa `OrderService`, `FoodService`, schema, G2 harness, frozen JAR hoặc raw benchmark.
- `add` chỉ dùng đọc thường để chọn nhánh; cart đã có thì khóa Cart trước đọc items. Cart vắng thì khóa User, kiểm lại bằng Cart locking/current read dưới `REPEATABLE READ`, rồi tạo trong cùng transaction. `update/remove` dùng Cart lock; checkout giữ Cart lock hiện có. Lock failure được GlobalErrors hiện hữu ánh xạ `409 CONCURRENT_UPDATE`; unique guard first-cart vẫn `409 CONFLICT` nếu phát sinh.

## Kiểm thử hồi quy và đồng thời

Diagnostic trên frozen treatment trước sửa: 12/12 vòng HTTP update quantity 1→2 và checkout trả `200`/`201` nhưng order quantity 1, cart rỗng, stock giảm 1. Bản đầu sau sửa: **0/12** vòng còn outcome 2xx mất update. Bản final dùng MySQL 8.4 Testcontainers và MockMvc, hai worker ở transaction riêng. Test-only repository interceptor dừng cả hai ngay trước `Cart FOR UPDATE` (first-cart: `User FOR UPDATE`), xác nhận cả hai transaction đang active rồi thả barrier. Vì vậy 225 vòng dưới đây là overlap tại lock boundary, không chỉ cùng khởi động HTTP.

| Scenario | Vòng hợp lệ | Outcome HTTP (mutation, checkout hoặc add thứ hai) | Sai invariant / unexpected 5xx |
|---|---:|---|---:|
| add-existing ↔ checkout | 45 | `(409,201)` 24; `(200,409)` 21 | 0 / 0 |
| add-new ↔ checkout | 45 | `(409,201)` 20; `(200,409)` 25 | 0 / 0 |
| remove ↔ checkout | 45 | `(200,409)` 20; `(409,201)` 25 | 0 / 0 |
| first-cart add ↔ add | 45 | `(200,409)` 18; `(409,200)` 27 | 0 / 0 |
| update ↔ checkout | 45 | `(409,201)` 28; `(200,409)` 17 | 0 / 0 |

Mỗi vòng đối chiếu status, commit/reject, order count/items, cart items và stock với trạng thái tuần tự hợp lệ. Các request 409 là rollback/reject, không được coi là thao tác thành công bị mất. Cả hai phía đều thắng ít nhất một lần ở từng scenario. [Bản ghi 225 vòng](DIAGNOSTIC_ROUNDS.txt) giữ HTTP code/body, DB cuối, SQL theo worker, thời điểm thử/lấy lock và `COMMIT`/`ROLLBACK`; class test là nguồn cho barrier, assertion và fixture. Bản ghi không có wait-for graph của MySQL; deadlock `cart_add` official W2 chưa được quy nguyên nhân từ phép thử này.

`CartMutationConcurrencyIntegrationTest`: **5/5 PASS**, 0 failure/error/skip. Các gate G4-A bị ảnh hưởng trên cùng working tree: `OrderConcurrencyIntegrationTest` **61/61**, `RepositoryNowaitIntegrationTest` **4/4**, `OrderServiceTest` **13/13**, `FoodServiceTest` **11/11**, `FoodCartSecurityTest` **9/9** PASS; tổng **98/98** invocation, 0 failure/error/skip. Log local `target/g4-ca-detailed.log` SHA-256 `796a311118ebe3325600c60de40604e97a94deeda13964656b233c4a1992a786`; `target/g4-ca-impacted.log` SHA-256 `a4efb9d74e2fbb58b52a7b554b2f842821757cefeb2bcf12def5549dd0ad10d0`. Surefire XML nằm trong `target/surefire-reports` local, chưa công bố.

## Giới hạn và bước tiếp

Không chạy W2/performance benchmark hoặc full G5 regression; không tuyên bố đã loại deadlock W2 hay đạt latency guard. Chưa có formal review của Hoàng. G5-CA refreeze và G6-CA AFTER mới chỉ bắt đầu theo dependency sau khi G4-CA được review/merge. Treatment cũ `780193d` và toàn bộ evidence G6 hiện hữu giữ nguyên.
