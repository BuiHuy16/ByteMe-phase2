# Actual fail-closed design

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Giải thíchmatcherprecedence/JWT/errors/ownership

**Phạm vi / Task IDs:** Production diff duy nhất terminal fallback · D02 /03/04/05/06.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current state và source scope

Main 553e9fc có A+B, protectedApi vẫn `.anyRequest().authenticated()`. D work tree `/home/hoang/ByteMe-phase2-worktrees/g4-d` ở b10fbe6 có dirty one-line`.denyAll()` và untracked FailClosedAuthorizationTest;2 source hashes match archived D provenance. D01 …04 local verified, không cần viết lại. [D selectedrun](../Evidence/deferred-20261201T103453Z/D02-D04-authorization.json):79D+32 regression=111 PASS. [Dstandalonefull](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json):168 PASS /1 FAIL. [DetachedCDfull](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187/187 PASS trên C 8d4dc39 +patch 468c85 …, không A+B+C+D accepted. C05 / C06 handoff/ C07 integration còn external; all official D rows TODO.

## Matcher order và flow

1. Order 1 publicAuth matches paths /api/auth/register,/api/auth/token (không method-specific), permitAll và LoginIpFilter limitedPOSTtoken.
2. Order 2 protected: /error/OpenAPI/Swagger/health permitAll; GETFoodprefix permitAll; FoodwritesADMIN; Cart prefix CUSTOMER; Ordercreate/cancel CUSTOMER, confirm/status EMPLOYEE, GETordersCUSTOMER+EMPLOYEE.
3. Terminal denyAll chỉ trên D dirty source, unmatchedpolicybeforecontroller. PermanentADR004fail-safe default, khôngtemporaryplaceholderđợithaybằngpermit/authenticated.
4. JWTdecoderRS256/claims→ AuthenticatedUser (subject, Role)+ROLE_*authority, @AuthenticationPrincipal → CurrentUser.id positive DB ID→existing service owner checks. D không tạo Permission Service/interceptor/method security/redesignclaims.

```mermaid
flowchart TD
    Req["Request"] --> A{"Existing Auth path?"}
    A -->|"yes"| PA["publicAuth permitAll and existing filters"]
    A -->|"no"| M{"Existing explicit matcher?"}
    M -->|"yes"| Eval["Evaluate original public or role policy"]
    M -->|"no"| Deny["D denyAll before controller"]
    Eval --> OK["Allowed controller / existing owner checks"]
    Eval --> Err["Denied401 or403 / original ApiError and headers"]
    Deny --> Err
```

## Exact current main matcher/handlers (D changes only terminal)

```java
    @Bean @Order(1) SecurityFilterChain publicAuth(HttpSecurity http,LoginRateLimiter limiter,ObjectMapper json) throws Exception {
        return http.securityMatcher("/api/auth/register","/api/auth/token")
          .csrf(csrf->csrf.disable()).sessionManagement(s->s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
          .authorizeHttpRequests(auth->auth.anyRequest().permitAll())
          .addFilterBefore(new LoginIpFilter(limiter,json),UsernamePasswordAuthenticationFilter.class).build();
    }
    @Bean @Order(2) SecurityFilterChain protectedApi(HttpSecurity http,ObjectMapper json) throws Exception {
        return http.csrf(csrf->csrf.disable()).sessionManagement(s->s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
          .authorizeHttpRequests(auth->auth.requestMatchers("/error", "/openapi.yaml","/swagger-ui.html","/swagger-ui/**", "/v3/api-docs/swagger-config", "/actuator/health", "/actuator/health/**").permitAll()
              .requestMatchers(HttpMethod.GET, "/api/foods", "/api/foods/**").permitAll()
              .requestMatchers(HttpMethod.POST, "/api/foods").hasRole("ADMIN")
              .requestMatchers(HttpMethod.PUT, "/api/foods/*").hasRole("ADMIN")
              .requestMatchers(HttpMethod.DELETE, "/api/foods/*").hasRole("ADMIN")
              .requestMatchers("/api/cart", "/api/cart/**").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.POST, "/api/orders").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.DELETE, "/api/orders/*").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.POST, "/api/orders/*/confirm").hasRole("EMPLOYEE")
              .requestMatchers(HttpMethod.PUT, "/api/orders/*/status").hasRole("EMPLOYEE")
              .requestMatchers(HttpMethod.GET, "/api/orders", "/api/orders/**").hasAnyRole("CUSTOMER", "EMPLOYEE")
              .anyRequest().authenticated())
          .oauth2ResourceServer(resource->resource.jwt(jwt->jwt.jwtAuthenticationConverter(token->{
              Role role=Role.valueOf(token.getClaimAsString("role"));
              return UsernamePasswordAuthenticationToken.authenticated(new AuthenticatedUser(token.getSubject(),role),"",
                  List.of(new SimpleGrantedAuthority("ROLE_"+role.name())));
          })).authenticationEntryPoint((r,s,e)->{
              s.setStatus(401);s.setContentType("application/json");s.setHeader("WWW-Authenticate","Bearer");s.setHeader("Cache-Control","no-store");
              json.writeValue(s.getOutputStream(),new ApiError(401,"UNAUTHENTICATED","Cần token hợp lệ.",r.getRequestURI()));
          }).accessDeniedHandler((r,s,e)->{
              s.setStatus(403);s.setContentType("application/json");s.setHeader("Cache-Control","no-store");
              json.writeValue(s.getOutputStream(),new ApiError(403,"FORBIDDEN","Không có quyền truy cập.",r.getRequestURI()));
          })).build();
```

## Auth errors và test isolation

401filterhandlerJSONUNAUTHENTICATED/Bearer/no-store;403FORBIDDEN/no-store, no new403challengepromise. Auth service invalid credentials/inactive và BusinessException owner errors are separate handlers. Preserve ApiError status/code/message/path/ fieldErrors schema; not DB exception leak.

 D05 ScopeSecuritySetup chỉ exact 2 scope fixture paths trong AuthIntegrationTest. Boundary suite imports actual SecurityConfiguration +registered probe, không ScopeSecuritySetup; proof cần handler exists/counter 0, no production allow-list. Verifytestcontextactualbeans/discovery after integration. Method-level source/ready scope/exact patch ở[runbook](06_AUTH_REGRESSION_AND_INTEGRATION.md).

## Remaining work / stop

Keep current role permissions/current wildcards/handlers. Mất public access, unintendedroleallow/deny, route invocation>0, context by pass hoặc need production exception→ FAIL /stopreviewADR; không đổi expectationđểxanh. Full body fields/messages/publicinfra/precedencecases cần coverage check ở D06; không claim 79testsbaoquátcrypto/DB/BOLA.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Thiết kế default-deny

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-02, G4-D-04. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Thay đổi production duy nhất — PLANNED

Trong `SecurityConfiguration.protectedApi`, đổi terminal `.anyRequest().authenticated()` thành `.anyRequest().denyAll()`. Giữ matcher order, public Auth chain/path semantics, Food GET nuances, exact role assignments, JWT converter/decoder, entryPoint/deniedHandler và response schema.

```mermaid
flowchart TD
    Req["Request"] --> Auth{"Existing Auth path?"}
    Auth -->|"yes"| Permit["publicAuth permitAll + existing filters"]
    Auth -->|"no"| Match{"Existing explicit public/role matcher?"}
    Match -->|"yes"| Eval["Evaluate original policy"]
    Match -->|"no"| Deny["denyAll before controller"]
    Eval --> Allow{"Allowed?"}
    Allow -->|"yes"| Ctrl["Controller/service"]
    Allow -->|"no"| Error["401 anonymous / 403 valid wrong role"]
    Deny --> Error
```

## Security boundary cần chứng minh

Unlisted controller chỉ ở test source, có invocation counter; endpoint registered trong test application context thật, không chỉ request tới nonexistent route404. Anonymous401 UNAUTHENTICATED; valid CUSTOMER/EMPLOYEE/ADMIN403 FORBIDDEN; invocation0 cho mọi caller. Nếu counter>0 hoặc route không registered thì proof không đạt. Không thêm production allow-list/matcher cho synthetic route.

## Phân biệt allow qua security và business success

18×4 role matrix dùng valid input và mock service trả DTO hợp lệ để expected caller đi qua security và đến boundary đã mock. 400 do JSON sai không chứng minh request allowed. Wrong-role/anonymous assert no interactions. Existing business ownership/transition/validation vẫn giữ ở tests hiện có, không mở D sang service refactor.

## Risks/open issues

DenyAll làm scope-check test cũ mất mục đích JSON/error nếu chỉ đổi expected200→403; cần test-only security setup riêng cho test cũ, tách context khỏi fail-closed proof. Invalid bearer trên public Food vẫn có thể401 qua protected chain; Auth chain behavior khác vì không resource-server filter — giữ nuance baseline, không chuẩn hóa trong D.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — security contract và stop conditions

Production change vẫn chỉ terminal fallback, không signature mới. D-02 transaction/database side effects N/A; allowed requests giữ DTO/status/error contracts và service ownership checks. Failure handling: nếu explicit row mất quyền/public route bị401/403 mới, NO-GO, preserve case/source/log, kiểm matcher/context; không thêm broad permitAll hoặc synthetic production matcher để xanh.

401=authentication thiếu/hỏng ở protected chain, có Bearer challenge và no-store;403=valid authentication bị policy từ chối, no-store, existing custom handler không tự hứa WWW-Authenticate challenge cho403. Assert exact existing response behavior từ source/current regression, không “chuẩn hóa” invalid bearer trên publicAuth/Food theo cùng một rule. PublicAuth có chain riêng không resource-server converter; public Food thuộc protected chain vẫn đi JWT filter nếu có bearer hỏng.

Test-only chain cho scope-check JSON purpose phải confined to Auth regression context. Synthetic probe/boundary suite dùng actual production chains và assert không có permissive test chain import. Any security setup làm authenticated fallback proof pass nhờ bypass filters là HARNESS_FAILURE, không security PASS.

## Residual boundary limit cần nêu khi review/demo

`denyAll` terminal chỉ áp dụng request không match **bất kỳ** explicit matcher nào. Route mới nằm dưới wildcard hiện hữu như GET `/api/foods/**` hoặc `/api/cart/**` vẫn kế thừa policy wildcard đó, không tự bị chặn chỉ vì thiếu matcher exact path. Vì approved D giữ nguyên wildcard, không thu hẹp chúng trong implementation này và không claim mọi endpoint mới quên exact matcher đều403. Synthetic probe ngoài toàn bộ wildcard chứng minh đúng terminal fallback; broader route-registration governance là residual limitation, không mở scope production change.

</details>
