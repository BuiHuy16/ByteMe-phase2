# Đặc tả security tests

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Implemented D-01 test-first:** source `src/test/java/org/example/FailClosedAuthorizationTest.java` tại D worktree `/home/hoang/ByteMe-phase2-worktrees/g4-d`, không nằm trong main/A workspace. [Source patch](../Evidence/implementation-20261201T080424Z/D01-01-targeted-source.patch), [raw counts](../Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json). Actual methods: `approvedOperationsPreserveRolePolicy`72 cases; `registeredUnlistedRouteMustNeverInvokeController`4 cases; `invalidBearerNeverReachesControllerInProtectedChain`3 cases. Production filter chains thật, actual production-controller spies, registered test-only probe counter. 76PASS/3ExpectedRED; không có AFTER denyAll/integrated acceptance. D03/D04 vẫn blocked theo task dependencies dù D01 skeleton đã bao các assertions. Xem [ledger](../IMPLEMENTATION_EXECUTION_LOG.md).

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-01, G4-D-03, G4-D-04, G4-D-06. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Test IDs đề xuất, chưa là methods hiện hữu

| ID | Preconditions / action | Expected / failure conditions | Evidence |
|---|---|---|---|
| D-MATRIX-UC01…18 | Production SecurityConfiguration import; mocked business boundary; numeric JWT sub; valid payload và fixture; run4 caller classes theo matrix | Allowed tới boundary đúng1 lần và expected business response; wrong role403/no interactions; anonymous protected401/no interactions; không accept404/400 làm positive proof |72 case rows, methods/paths/roles, response status, invocation counts, Surefire report |
| D-UNLISTED | Registered test-only `/phase2-unlisted/probe` ngoài matchers; reset AtomicInteger counter trước mỗi call; valid3roles + anonymous |3 roles 403 FORBIDDEN; anonymous 401 UNAUTHENTICATED; counter 0 tất cả; route presence asserted qua handler mapping |Handler registration assertion, status/body/headers, invocation0 cho từng role |
| D-ERROR | Anonymous protected request; authenticated wrong-role; unlisted request |401 có WWW-Authenticate Bearer;401/403 no-store; ApiError status/code/path/message; không thêm field/bộ xử lý mới |Header/body assertions; response đã redact |
| D-PUBLIC | Auth/Food/docs/health representative route |Public permissions không bị denyAll chặn; valid requests qua intended chain; invalid bearer nuances preserved |Chain/matcher source SHA + regression cases |
| D-AUTH-SHARED | C tests stabilized, scoped test-only context |Existing strict JSON/Auth vs other-module JSON/error vẫn meaningful; C persistence tests unchanged |Scoped diff và targeted C+D report |

## Cách chứng minh không controller invocation

Register nested test-only controller bằng explicit test import/configuration, không dựa accidental component scan. Handler tăng AtomicInteger ngay đầu method; assert handler mapping tồn tại trước request, reset counter và assert0 sau request. Dùng actual two production chains cho boundary suite. Kiểm test context không import permissive chain phục vụ scope-check JSON suite. Có thể kiểm context IDs/import graph để chứng minh isolation. Đừng request route không tồn tại rồi nhận403 và gọi đó proof registered boundary.

Trên BEFORE authenticated fallback, valid role tới probe và counter tăng (expected old source behavior); test desired403/counter 0 phải fail đúng nguyên nhân. Lưu failure đúng SHA trước D-02; không gọi suite xanh nếu chưa chạy.

## Hạ tầng và execution

Reuse JWT decoder mocks/role conversion patterns từ [FoodCartSecurityTest](../../../src/test/java/org/example/FoodCartSecurityTest.java) và [OrderWebTest](../../../src/test/java/org/example/OrderWebTest.java); khi error contract cần actual decoder/token thì reuse TestAuthKeys trong integration context. Không log bearer/password/key. Tránh mock authentication bypass cả SecurityFilterChain khiến test không kiểm denyAll.

PLANNED command sau khi test file đã tạo:

```bash
./mvnw test -Dtest=FailClosedAuthorizationTest,FoodCartSecurityTest,OrderWebTest,AuthWebAndServiceTest,ArchitectureTest
./mvnw test -Dtest=AuthIntegrationTest
```

Chạy impacted C tests trên branch C đã rebase, inventory tên class từ Git thực tế trước chọn. Lưu exit/Surefire/counts/skips cùng head/base SHA. No runtime execution trong khảo sát30/11. Matrix pass đơn lẻ không thay existing security/Auth regression.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — complete executable case contract

Các case IDs là PLANNED, không claim existing JUnit methods. Mỗi case record requirement/task/method/path/caller/fixture/setup/actions/expected response/exception/invocations/cleanup/evidence/result theo protocol dưới; database state N/A khi MockMvc dùng business mocks, không bịa DB assertion.

**Common fixture:** dedicated @WebMvcTest hoặc test-only context import actual SecurityConfiguration, production controllers được whitelist và probe @Import rõ ràng; business services mocked; token decoder setup theo existing OrderWebTest/FoodCartSecurityTest, principal numeric subject cho protected positive operations. Không chỉ `.with(user())` làm bypass converter/principal contract. Request malformed bearer dùng decoder throw, anonymous không Authorization. JWT crypto/claims bảo toàn bằng existing Adapters/Auth integration suite, không claim mock decoder kiểm RSA.

**Synchronization/timeout:** không concurrency ở D cases; unique test invocation/reset mocks/counters, JUnit overall timeout đề xuất10s/case (harness safety, không SLO). Login email/IP limiter isolated mock hoặc fixture độc lập để matrix không bị quota state từ case trước; limiter behavior vẫn kiểm bằng existing suites, không sửa production limiter. Cleanup reset counters/mocks/context theo class, không dùng DB shared; Auth DB integration chỉ Testcontainers.

| Case / objective | Tasks / requirement | Steps / expected result / negative assertions | Evidence / PASS-FAIL-INCONCLUSIVE |
|---|---|---|---|
|D-MATRIX-UC01…18 ×4 |D-01/03/06 / QAS-D2 |Assert route mapping registered→configure valid DTO/input→send actual request qua production chain→positive expected2xx+boundary call đúng actor, negative401/403+JSON/headers+no calls; exception N/A ngoài expected auth/denial handler |72 rows và Surefire; thiếu route/fixture hợp lệ INCONCLUSIVE, allowed wrong role hoặc denied approved role FAIL |
|D-UNLISTED-ANON |D-01/04 / QAS-D1/D3 |Register probe ngoài matchers;reset AtomicInteger→anonymous request→401 UNAUTHENTICATED,Bearer,no-store,counter0 |Handler mapping assertion + response/counter; nonexistent probe HARNESS_FAILURE |
|D-UNLISTED-C/E/A |D-01/04 / QAS-D1 |Valid3roles→403 FORBIDDEN/no-store/counter0; no production allowlist, no test chain override |BEFORE expected invocation>0/failing desired assertion là recorded RED nếu quan sát; AFTER all403/counter0 |
|D-ERROR-AUTHN |D-04/06 / QAS-D3 |Missing/invalid token protected request→401/Bearer/no-store/existing ApiError shape; no controller/service calls |Full headers/body redacted; status alone không PASS |
|D-ERROR-AUTHZ |D-04/06 / QAS-D3 |Valid wrong role/unlisted→403/no-store/ApiError; giữ current challenge behavior, no body schema changes |No vendor/internal detail, invocation0; wrong status or call leak FAIL |
|D-PUBLIC/D-PRECEDENCE |D-03/04/06 / QAS-D2/D3 |Public Auth vs Food invalid bearer nuance, Food search vs detail mapping, wrong method và docs/health chain matching |Expected baseline behavior recorded, no arbitrary new permission; context mismatch INCONCLUSIVE |
|D-OWNERSHIP-PRESERVE |D-06 / QAS-D2 |Existing customer list/detail/cart own-only regressions vẫn pass; matrix chỉ role |Existing Order/Food/Cart/Auth report same SHA; BOLA failure FAIL |
|D-AUTH-SHARED |D-05/06 / QAS-D3+QAS-C3 |Giữ strict JSON ngoài Auth và shared generic errors; scope-check test-only setup tách boundary context; C duplicate/persistence blocks nguyên |Scoped diff + C/Auth reports; auth-policy workaround production NO-GO |

Expected RED không phải bắt test compile lỗi hoặc cố tình mock insecure chain. Baseline PASS phải lưu và kiểm premise, không chỉnh asserted contract chỉ để đỏ. Sau D-02, context/header/hook defects phân loại test harness, không tự nới production matcher. Any unlisted controller invocation với target policy hoặc changed current-route permissions là P0 security blocker.

Các lệnh Maven ở phần lịch sử/spec giả định Java21. Hardening xác nhận host default17: khi thực thi phải dùng per-command `env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw ...` theo playbook; kiểm version ở một invocation không tự đổi JVM của invocation sau. Không thay global profile/config.
