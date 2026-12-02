# Authorization BEFORE/AFTER record

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Bằng chứng fallback policy và registered probe đúng nguồn

**Phạm vi / Task IDs:** Preserve 18 existing policies · D01 /02/04.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current state và source scope

Main 553e9fc có A+B, protectedApi vẫn `.anyRequest().authenticated()`. D work tree `/home/hoang/ByteMe-phase2-worktrees/g4-d` ở b10fbe6 có dirty one-line`.denyAll()` và untracked FailClosedAuthorizationTest;2 source hashes match archived D provenance. D01 …04 local verified, không cần viết lại. [D selectedrun](../Evidence/deferred-20261201T103453Z/D02-D04-authorization.json):79D+32 regression=111 PASS. [Dstandalonefull](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json):168 PASS /1 FAIL. [DetachedCDfull](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187/187 PASS trên C 8d4dc39 +patch 468c85 …, không A+B+C+D accepted. C05 / C06 handoff/ C07 integration còn external; all official D rows TODO.

## BEFORE và AFTER

Baseline b10fbe6 : hai SecurityFilterChain s; publicAuth path-only permitAll; protected chain explicit public/roles rồi terminal authenticated. All 18 production operations đã có policy; exposurelàfutureunmatchedroute được valid role đi vào, không claim currentexploit. AuthIntegrationTest strictJsonIsLimitedToAuthButErrorBodyIsShared dùng scope-check outside production matchers vàmong200/generic 500.

 D01 test-first trên BEFORE:79 invocations/3ExpectedRED ở valid CUSTOMER/EMPLOYEE/ADMINunlistedprobe;76 remaining cases pass. Registered probe handler exists, old fallback allows controller; không dùng 404/nonexistentroute làmproof. Nguồn `docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json` và source patch/raw XML.

AFTER one-line policy: test `/phase2-unlisted/probe` anonymous 401,3 valid roles 403, no-store,401 Bearer và controller counter 0.72 operations/roles preserved,3 invalid bearer paths 401; current production main chưa có D. Auth scope fixture fail standalone đúng nguyên nhân và D05 narrowtestsetupđãthửCD; không sửa production policy.

## Role/public nuance và limitation

NoADMINhierarchy. FoodGETpublicbutinvalidbearertriggersprotectedJWT401; Auth public chain không resource-serverfilter, giữdifferentbearernuance. publicAuth matcher path-only và Cart all-method prefix giữ nguyên dùplanmôtảPOSTbusinessoperation. UC18 CUSTOMER+EMPLOYEE giữ approved source/OpenAPI; employee-onlyhistoricalprose làdiscrepancykhông tự đổi quyền.

## Remaining acceptance

Rerun 79+existing C/Auth/security/impacted A/B trên actual integrated C+D base; evaluatepublicinfra/precedence/body coverage; Huy real review/D merge after C. Matrix details ở[18×4record](03_ENDPOINT_ROLE_MATRIX.md), shared fixture ở[runbook](06_AUTH_REGRESSION_AND_INTEGRATION.md).


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
