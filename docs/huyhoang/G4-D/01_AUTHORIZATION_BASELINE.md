# Authorization baseline

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-01. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Current configuration

[SecurityConfiguration](../../../src/main/java/org/example/config/SecurityConfiguration.java) có hai SecurityFilterChain. `publicAuth` order1 `securityMatcher` theo hai **path** `/api/auth/register`, `/api/auth/token`, permitAll và LoginIpFilter; matcher này không giới hạn HttpMethod. Approved plan mô tả POST theo operations nghiệp vụ, không được âm thầm sửa chain thành method-specific. `protectedApi` order2 cho documentation/health/error, Food GET, explicit role matchers Cart/Food writes/Orders, cuối `.anyRequest().authenticated()`.

Protected OAuth2 resource server dùng JWT role→ROLE_*; entryPoint401 JSON UNAUTHENTICATED + WWW-Authenticate Bearer + no-store. accessDenied403 JSON FORBIDDEN + no-store. Không có role hierarchy ADMIN kế thừa CUSTOMER/EMPLOYEE.

## Source-level BEFORE proof

[AuthIntegrationTest](../../../src/test/java/org/example/AuthIntegrationTest.java) có nested `OtherModuleController` routes `/scope-check/echo`, `/scope-check/error` và test thật `strictJsonIsLimitedToAuthButErrorBodyIsShared`: valid CUSTOMER được kỳ vọng200 echo,500 generic error. Không có matcher production cho scope-check; source này chứng tỏ test dựa authenticated fallback. Đợt này chưa chạy nó, nên không viết “runtime BEFORE pass”. `protectedUnknownRouteRejectsInvalidJwt` thực tế gọi `/api/cart` với token thiếu/hỏng, không phải synthetic unlisted-route proof.

## Inventory bổ sung ngoài 18 business operations

Giữ public matchers `/error`, `/openapi.yaml`, `/swagger-ui.html`, `/swagger-ui/**`, `/v3/api-docs/swagger-config`, `/actuator/health`, `/actuator/health/**`; Food GET matcher rộng `/api/foods/**` vẫn giữ. D không đổi wildcard để đóng các concerns khác. Unlisted synthetic path phải ở ngoài tất cả existing matchers, ví dụ PLANNED `/phase2-unlisted/probe`, không dưới Food/Auth/Cart.

## Discrepancy và phạm vi

[README](../../../README.md) và [UC18](../../../docs/Project%20KTPM.md) nêu EMPLOYEE; source/OpenAPI/approved ADR cho CUSTOMER/EMPLOYEE GET order list/detail. D giữ approved actual policy, customer scoping ở service. Không thu hẹp role theo README, không tự sửa tài liệu nguồn. Plan D nhắc tên test khác source; dùng tên thật ở trên khi sửa D-owned block.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — verified baseline và matcher inventory

Source main/SHA chưa đổi. PF14 baseline đã thực thi AuthIntegrationTest8, FoodCartSecurityTest9, OrderWebTest10 và AuthWebAndServiceTest8 thành công; scope-check200 và generic500 trong `strictJsonIsLimitedToAuthButErrorBodyIsShared` giờ là **runtime baseline observation** trên cùng source, không còn chỉ source inference. Xem [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) và XML đã redact. Chưa có D fail-closed test hoặc production denyAll.

Matcher precedence cần giữ: order1 publicAuth theo **path** (không theo method), order2 public infrastructure→GET Food wildcard→method-specific Food writes→all-method Cart prefix→method-specific Order writes→GET Order prefixes→terminal. `GET /api/foods/search` cũng match GET `/api/foods/**`; không bị terminal chặn. Wrong methods tới path publicAuth hoặc Cart vẫn đi chain/policy tương ứng trước controller405; không sửa rộng policy trong D. Synthetic probe phải ngoài mọi wildcard hiện hữu.

Không tìm thấy @EnableMethodSecurity/@PreAuthorize/@Secured/@RolesAllowed trên production source main; quyền endpoint ở filter chains, ownership ở `OrderService.requireOwner`, customer list ownerId và CartService userId predicates. Role matrix không thay ownership/BOLA regression. UC18 discrepancy còn đúng: README/UC18 prose EMPLOYEE-only; source/OpenAPI/approved ADR giữ CUSTOMER+EMPLOYEE. Không tự đổi permission hoặc tạo endpoint19 để “sửa” discrepancy.
