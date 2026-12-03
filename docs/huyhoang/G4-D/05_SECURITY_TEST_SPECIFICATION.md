# Actual security test specification

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Map actual 79 invocations/headers/context và missing proof

**Phạm vi / Task IDs:** MVCsecurityboundary, not crypto/persistence acceptance · D01 /03/04/05/06.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Current state và source scope

Main 553e9fc có A+B, protectedApi vẫn `.anyRequest().authenticated()`. D work tree `/home/hoang/ByteMe-phase2-worktrees/g4-d` ở b10fbe6 có dirty one-line`.denyAll()` và untracked FailClosedAuthorizationTest;2 source hashes match archived D provenance. D01 …04 local verified, không cần viết lại. [D selectedrun](../Evidence/deferred-20261201T103453Z/D02-D04-authorization.json):79D+32 regression=111 PASS. [Dstandalonefull](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json):168 PASS /1 FAIL. [DetachedCDfull](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187/187 PASS trên C 8d4dc39 +patch 468c85 …, không A+B+C+D accepted. C05 / C06 handoff/ C07 integration còn external; all official D rows TODO.

## Actual suite/fixtures

`/home/hoang/ByteMe-phase2-worktrees/g4-d/src/test/java/org/example/FailClosedAuthorizationTest.java`: @WebMvcTest actual Auth/Food/Cart/Order controllers, @Import SecurityConfiguration + UnlistedProbe, @MockitoSpyBean controllers, @MockitoBean services/ JwtDecoder / LoginRateLimiter. Roles use mockdecoderJwt with numeric actor IDs; real converter/filters execute, not `.with(user())` by pass. Counter/mock reset per case, registered handler assertion. Validpayloads supplied; mock responses chieflyauthorizationdelegation, notfullbusinesspayloadcontract.

| Method | Invocations | Premise / assertions | Applicable criterion |
|---|---:|---|---|
| approvedOperationsPreserveRolePolicy |72 |18×4; approved status, actual controller 1 allow/0deny, service 1 allow/no interactions deny, actor verification selected operations/Locationcreate |QAS-D2, D03 |
| registeredUnlistedRouteMustNeverInvokeController |4 |probe handler registered, outside all matchers; anonymous 401/valid C/E/A403, counter 0, JSON/no-store/401 Bearer |QAS-D1/D3, D04 |
| invalidBearerNeverReachesControllerInProtectedChain |3 |GET/cart, probe, Food withdecoderBadJwt;401/headers/body/0 controller/services |QAS-D3, D04 |

`denied` assertsstatus/code/path/no-store and401WWW-AuthenticateBearer. It doesnotasserteverymessage/field/newfieldabsence; final coverage review required forfullcontractclaims. @Repeated/parameterizedcounts are invocations, not 79 separate methods.

## Shared Auth fixture integration

Actual method `AuthIntegrationTest.strictJsonIsLimitedToAuthButErrorBodyIsShared`: outside Auth JSON coercion/unknown field allowed→echo 200; unrelated controller exception→generic 500 INTERNAL_ERROR; trailing Auth JSON→400. D denyAll breaks reachability without test policy; standalone failure expected 200 got 403. D05 ScopeSecuritySetup exact echo/error paths only in AuthIntegrationTest @Import, default JWT converter acceptable becausefixturedoesnotconsume AuthenticatedUser. It must not enter FailClosedAuthorizationTest or production. C-owned duplicate/persistence/race fixture untouched. [Detailedrunbook](06_AUTH_REGRESSION_AND_INTEGRATION.md).

## Coverage gaps / execution / acceptance

Inventory 72 raw cases in matrix; infra/docs/health/wrong method/precedence/exact body fields mapped to existing tests or add minimal D-owned cases in future if needed. Public Auth invalid bearer existing Auth integration covers nuance; D79 contains invalid Food bearer. Real crypto/claim negative cases remain existing Adapters/Auth suite, no exhaustedJWTsecurityclaim.

Future CP5 runsD/C/Auth/Arch+impacted A/B same head, with source/base+complete patch/JVM/UTC/exit/raw XML/case JSON and context isolation. Existing old D 111/CD187/standalone 168+1 retained. PASS needs all required criteria,0unexplainedfailure/skip, no probe calls/no existing permission drift. Stop on context by pass/production exception proposal. No newtestsrunhere.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
