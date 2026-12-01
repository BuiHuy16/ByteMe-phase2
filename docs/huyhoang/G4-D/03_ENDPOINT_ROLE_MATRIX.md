# Ma trận phân quyền 18 endpoint

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-01, G4-D-03; G5-02. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Ma trận 18 patterns × 4 caller classes

Đối chiếu [controller mappings](../../../src/main/java/org/example/controller/), [SecurityConfiguration](../../../src/main/java/org/example/config/SecurityConfiguration.java), [OpenAPI](../../../src/main/resources/static/openapi.yaml), [business UC](../../../docs/Project%20KTPM.md) và approved ADR-004. Đây là expected policy đã duyệt, **chưa phải runtime result**. Ký hiệu A = allowed qua security,401 = anonymous protected,403 = valid role bị cấm. A phải có positive invocation assertion và input/mock hợp lệ; không mặc định mọi A trả200 (register/checkout201, delete Food204).

| UC | Method | Endpoint pattern | Anonymous | CUSTOMER | EMPLOYEE | ADMIN | Runtime result |
|---|---|---|---|---|---|---|---|
| UC01 | POST | `/api/auth/register` | A | A | A | A | PENDING |
| UC02 | POST | `/api/auth/token` | A | A | A | A | PENDING |
| UC03 | GET | `/api/foods` | A | A | A | A | PENDING |
| UC04 | GET | `/api/foods/{id}` | A | A | A | A | PENDING |
| UC05 | GET | `/api/foods/search?q=needle` | A | A | A | A | PENDING |
| UC06 | POST | `/api/foods` | 401 | 403 | 403 | A | PENDING |
| UC07 | PUT | `/api/foods/{id}` | 401 | 403 | 403 | A | PENDING |
| UC08 | DELETE | `/api/foods/{id}` | 401 | 403 | 403 | A | PENDING |
| UC09 | GET | `/api/cart` | 401 | A | 403 | 403 | PENDING |
| UC10 | POST | `/api/cart/items` | 401 | A | 403 | 403 | PENDING |
| UC11 | PUT | `/api/cart/items/{cartItemId}` | 401 | A | 403 | 403 | PENDING |
| UC12 | DELETE | `/api/cart/items/{cartItemId}` | 401 | A | 403 | 403 | PENDING |
| UC13 | POST | `/api/orders` | 401 | A | 403 | 403 | PENDING |
| UC14 | GET | `/api/orders/{orderId}` | 401 | A | A | 403 | PENDING |
| UC15 | DELETE | `/api/orders/{orderId}` | 401 | A | 403 | 403 | PENDING |
| UC16 | POST | `/api/orders/{orderId}/confirm` | 401 | 403 | A | 403 | PENDING |
| UC17 | PUT | `/api/orders/{orderId}/status` | 401 | 403 | A | 403 | PENDING |
| UC18 | GET | `/api/orders` | 401 | A | A | 403 | PENDING |

Query string ở UC05 chỉ fixture bắt buộc `q`, không là path matcher riêng. UC18 filters/page/size không thay role; CUSTOMER chỉ own orders, EMPLOYEE queue mặc định active states, explicit status filter và detail giữ existing semantics. ADMIN không tự có customer/employee privileges.

## Test data / expected positive behavior

- Auth register: payload theo RegisterRequest, unique email/phone test fixture; expected201. Token: LoginRequest hợp lệ và mocked login, expected200. Không archive token/password.
- Food list/search/detail: fixtures DTO và positive ID; search `q=needle`; read200. Food create FoodRequest hợp lệ201; update200; delete204.
- Cart GET/add/update/remove: CUSTOMER numeric subject và positive item IDs, AddToCartRequest/UpdateCartItemRequest hợp lệ; responses200.
- Order create: DINE_IN/tableNumber/CASH hoặc DELIVERY/shipping/COD hợp lệ;201 Location. Detail/list/cancel/confirm/status200 với mock OrderDto/OrderPage; status request enum hợp lệ.

Mỗi data-driven case reset service mocks/counters; anonymous không Authorization header; ba roles dùng token/decoder setup giống existing web tests, không dùng token hỏng cho wrong-role test. Ghi method/path/role/security outcome/invocations và expected HTTP/body từng row. 72 cases là đề xuất chạy tách từng caller, có thể parameterized; acceptance bắt buộc đủ18/18 rows, không đếm một loop JUnit là một endpoint.

## Public infrastructure / token nuances

Thêm representative tests docs/health/error không bị fallback chặn, và Auth vs public Food khi malformed bearer để giữ existing behavior. Chúng bổ sung, không được tính thay vào18 rows. Synthetic probe dùng path ngoài matchers hiện hữu, không tính là production endpoint thứ19.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — path-method và acceptance mapping

Re-discovery kiểm controller/OpenAPI vẫn18 method+path operations; không thêm/bớt matrix row. `?q=needle` là input fixture UC05, normalized policy path là `/api/foods/search`; unique inventory key `(HTTP method, normalized path)`; query/filter variants không tính thành endpoint mới. Approved UC IDs giữ nguyên.

Mỗi row sinh D-MATRIX-UCxx-ANON/CUSTOMER/EMPLOYEE/ADMIN (72 invocations), map QAS-D2 và G4-D-03. Positive fixture dùng DTO/mock hợp lệ, expected success status theo operation và verify service call principal/userId/params; negative401/403 kiểm JSON+headers và no controller/service invocation. UC14/18 CUSTOMER thêm own-only/BOLA regression từ existing business suites (QAS-D2 preservation), không cấp ADMIN mọi quyền. PublicAuth trường hợp valid role bearer không chứng minh JWT filter decode vì chain chủ ý public, ghi rõ level.

Infrastructure probes docs/health và malformed token/wrong-method/pattern precedence là additional cases D-PUBLIC/D-PRECEDENCE, không thay bất kỳ72 rows. Nếu endpoint inventory thực tế đổi trước implementation, NO-GO matrix regeneration tự động; ghi discrepancy và hỏi approved policy owner, không tự thêm permission.
