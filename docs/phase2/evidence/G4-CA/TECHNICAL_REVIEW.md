# G4-CA — Báo cáo kiểm chứng kỹ thuật trên nhánh cục bộ

**Bổ sung 10/12/2026:** kết quả xử lý gap-lock/insert deadlock nằm ở cuối tài liệu. Các số liệu và nhận định ngày 09/12 bên dưới được giữ làm lịch sử của bản trước sửa.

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

## Bổ sung 10/12/2026 — xử lý deadlock first-cart khác user

Hai ZIP Kaggle AFTER v2 attempt 01/02 tại `../G6-CA/` đều nguyên vẹn và đều `FAIL` W2: một `POST /api/cart/items` nhận 409, backend ghi MySQL 1213/40001. [Diagnostic REPEATABLE READ](GAP_LOCK_DIAGNOSTIC_RR.log) với MySQL 8.4.13/Testcontainers ép hai user khác nhau cùng thấy cart vắng sau locking read; một HTTP 409 `CONCURRENT_UPDATE`, một HTTP 200, chỉ request 200 có cart/item trong DB. [InnoDB trace](GAP_LOCK_INNODB_DEADLOCK_TRACE.txt), SHA-256 `221f657631e2937cff579813d08c3cefeaa4325c3613f6b8ec10c1e7aea38acc`, xác định cả hai `INSERT INTO carts(user_id)` giữ X trên `supremum` của `uq_carts_user` rồi chờ X insert intention của nhau. Không có Food/FK wait edge trong vòng này. [Diagnostic READ COMMITTED](GAP_LOCK_DIAGNOSTIC_RC.log) với cùng race cho hai 200 và hai cart/item; [đối chứng AFTER v1](GAP_LOCK_DIAGNOSTIC_AFTER_V1.log) dưới REPEATABLE READ cũng cho hai 200 vì đường add cũ không có locking read trên cart vắng. Không quy các deadlock official AFTER v1 chưa có trace vào vòng này.

Thay đổi production duy nhất là `@Transactional(isolation = READ_COMMITTED)` trên `CartService.addToCart`; User/Cart lock, HTTP 409 và các nghiệp vụ khác giữ nguyên. [Test 45 vòng khác user](DIFFERENT_USER_45.log) đặt barrier **sau** hai lần `Cart FOR UPDATE` trả rỗng, xác minh Spring transaction và JDBC session đều `READ-COMMITTED` trong 90/90 lượt, rồi đối chiếu HTTP/DB: **45/45 overlap hợp lệ, 90/90 add trả 200, 90/90 item được lưu, 0 deadlock/5xx**. [Lần chạy tổng hợp](IMPACTED_AFTER_RC.log) đạt **104/104 test**, gồm 6 test cart concurrency với **270/270 vòng** (225 cũ + 45 mới) và 98 gate G4-A bị ảnh hưởng; 0 assertion failure. Các 409 NOWAIT trong kịch bản cùng cart tiếp tục là rollback/reject hợp lệ, không có 2xx bị mất theo assertion trạng thái cuối.

[Smoke cục bộ](W2_LOCAL_SMOKE_RC/smoke-result.json) dùng nguyên `run_smoke.ps1`, `w2_write.js`, profile `smoke`, 2 actor và ngưỡng hiện hành trên Docker build từ working source: `PASS`; W1 6/6, [W2 8/8 check, 8 request](W2_LOCAL_SMOKE_RC/w2/summary.json), 0 `write_error_rate`, hai `cart_add` 200, hai `cart_update` 200, hai checkout 201 và hai cancel 200. Initial/reset dataset SHA-256 cùng bằng `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`. [Cleanup](W2_LOCAL_SMOKE_RC/cleanup/post-cleanup.txt) xác nhận 0 container/network/volume/listener và backend image của project đã được dọn. Log điều phối riêng tại [LOCAL_SMOKE_RUN.log](LOCAL_SMOKE_RUN.log); quét evidence không thấy PEM private key hoặc JWT/Bearer marker.

**Kết luận kỹ thuật của bổ sung: PASS cho regression có mục tiêu và smoke cục bộ.** Hai Kaggle FAIL vẫn là evidence của source/JAR ứng viên `778395f`/`da00132…`, không được đổi thành PASS. Source đã thay đổi nhưng **chưa thực hiện G5-CA full regression/refreeze, chưa có JAR/bundle mới, chưa chạy Kaggle AFTER v2 mới**; các kết quả G5-CA trước đây chỉ áp dụng cho ứng viên cũ. G4-CA giữ `IN_PROGRESS` chờ formal review/Git workflow; không ghi approval của Hoàng.
