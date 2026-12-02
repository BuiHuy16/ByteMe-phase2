# Repository rediscovery và source drift

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Ghi observation mới, locations/ancestry/freshness

**Phạm vi / Task IDs:** Read-only Git/source/manifest checks · G4-A/B/C/D; G5–G7 inputs.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Trạng thái hiện hành và mức độ kết luận

| Workstream | Actual implementation / integration | Verification áp dụng | Official boundary |
|---|---|---|---|
| G3 | ADR-001…004 ACCEPTED, plans APPROVED; publication PR4/db39c50 | Decision và publication record | G3-01…04 DONE; không suy implementation accepted |
| G4-A | Actual source f81378c, merge c63ece3 vào main trước B; branch tên chuẩn A vẫn b10fbe6 | Historical A164/164;45 attempts/45 eligible/45 PASS trên A patch;13/13 archived source hashes match f81378c | A09 DONE theo one-time PR6 decision; A01 …08 TODO, OD01/proof-scope disposition chưa rõ riêng |
| G4-B | ce68896 repository pagination wrapper; 3398fb1 →PR7merge 553e9fc; main chứa A+B | SOURCE_FIX_VERIFIED — RUNTIME_RETEST_PENDING độc lập trên current head; owner narrative ghi 135/175, raw exact-head 175 chưa có trong artifacts đã kiểm | B07 / B08 DONE; B09 IN_PROGRESS dù merge đã có; cần actual PR7 review/CI record, không tự đổi tracker |
| G4-C | Live và cached C 8d4dc39 trên b10fbe6; chưa ancestor main | C39 selected pass; detached C+D187 pass, không A+B+C integration | C01 …07 TODO; Huy cung cấp C05 / C06 handoff và C07 integrated base/gates/review/merge |
| G4-D | D work tree b10fbe6 +dirty denyAll +untracked Dtest; main vẫn authenticated fallback |79 D+32 regression=111 pass; standalone 168 PASS /1 FAIL; detachedCD187 PASS; source hashes vẫn match archived D | D01 …07 TODO; D05 prepared patch chưa có trên feature D; D06 / D07 chờ C |
| G5 | Pre-integration campaign đã có; official A+B+C+D chưa có | Old45 rounds không thay official integrated campaign | G5 tasks TODO, không freeze |
| G6/G7 | Runbooks/reports/RTM chuẩn bị được từ evidence hiện có | No frozen AFTER group/minimum gate, no rehearsal/receipt | Final evidence/approval/package/submission PENDING |

Observation Git dùng live `git ls-remote --heads origin`, không fetch: live main 553e9fc, B 3398fb1, C 8d4dc39. Cached B eaf2597 là STALE. Không giả định unpublished changes của Huy. Ancestry f81378c → c63ece3 → ce68896 → 553e9fc đã kiểm; C 8d4dc39 không ancestor main. Không unresolved index conflict được quan sát.

## Locations và drift

- Root main `553e9fc35c6509f7980d8749931a00402bbc375b`, initial status chỉ untracked context report; source/index clean.
- Local branch chuẩn A b10fbe6 là stale name; actual A đã commit f81378c /PR6merge c63ece3; không suy từ B merge.
- Dpath `/home/hoang/ByteMe-phase2-worktrees/g4-d`: b10fbe6, modified SecurityConfiguration /untracked FailClosedAuthorizationTest. CD path `target/deferred-20261201T103453Z/compatibility-CD`: detached 8d4dc39, modifiedconfig/ AuthIntegrationTest +untracked D test.
- Live refs main 553e9fc /B 3398fb1 /C 8d4dc39 verified at observation; cached B eaf2597 not fresh. No fetch/pull/historychange.
- A13 archived source hashes match f81378c 13/13; main differs3files OrderService / OrderRepository / OrderServiceTest dueB. Preserve A historical results but mark integrated source REVERIFICATION_REQUIRED.
- D2 source hashes match actual D work tree. D05 only patch remains `19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f`; CD complete patch matches run metadata, but not current main base.

Machine-readable audit: [evidence reconciliation](Evidence/finalization-20261202T105938Z/evidence-reconciliation.json). No future conflict-free rebase/runtime/approval inferred. No unresolved index conflict observed. PR7merge exists but actual review/CIeventdata not collected; tracker B09 /milestonesneedauthorizedfactualreconciliation.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Repository discovery snapshot

> **Current deferred execution:** base SHA unchanged, A feature now has repository locks/batch transactions and164fulltestsPASS; D has denyAll/79casesPASS. Detached C+D snapshot187PASS; Dstandalone168PASS/1sharedAuthfixturefailure,preparedD05patch waits correctCintegration. Actualworkspaces/sourcepatches/hashes in [final provenance](Evidence/deferred-20261201T103453Z/final-provenance.json); [ledger](IMPLEMENTATION_EXECUTION_LOG.md) supersedes prior test-only snapshot. CachedB/C refs unchanged,no fetch/live remote assertion.

> **Execution update 01/12/2026:** source base vẫn `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; branch A `feature/g4-a-pessimistic-locking`, D branch/worktree riêng. A-01: 8 tests,5 PASS/3 Expected RED,0 errors/skips sau một lần sửa observer test-only; lần đầu có harness defects vẫn được giữ. D-01:79 cases,76 PASS/3 Expected RED,0 errors/skips. Local state **REVIEW_READY**, Huy review PENDING. Xem [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md). Không mở A-02/D-02; dependency graph/merge order A→B→C→D không đổi.
>
> Schedule: hôm nay 01/12, mốc merge chính thức 02/12/2026 còn một ngày. Vì chưa có A/D acceptance và B-R01 vẫn tồn tại trên cached B ref, forecast là **HIGH RISK**, không cam kết hoàn tất mốc merge. Đề nghị Huy review hai test-first slices trước; owner B sửa architecture boundary song song; chốt OD01/proof scope trước A-03. Không giảm acceptance hoặc sửa deadline.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Khảo sát30/11/2026 · `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`. Read-only discovery; không chạy application/test/benchmark.

## Scope / trạng thái ban đầu

Branch main, HEAD ở trên; `git status --short` trước thay đổi chỉ có `?? docs.zip` (artifact người dùng, không đọc/ghi đè/xóa). Không có docs/huyhoang lúc bắt đầu. `git worktree list --porcelain` chỉ một main worktree; không có `target/surefire-reports` hoặc `.local` để lấy raw B/C reports ở workspace. Không fetch remote, không checkout/rebase/commit/push/PR. Các remote-tracking refs là cache local, không cam kết trạng thái server tại hiện tại.

Executable diff `git diff 510f6415b6af535ceec77213f0b0c7d5082123f7 HEAD -- src pom.xml Dockerfile compose.yaml scripts` rỗng. Điều này cho code identity trong các paths, không đồng nhất tất cả tooling/docs hoặc runtime result.

## Git sources

| Ref/record | SHA / kết quả | Ý nghĩa |
|---|---|---|
| main | `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` | Merge closeout G3, không G4 integration |
| origin/feature/g4-b-two-step-fetching | `eaf259781062a8ef1be1ce08cf1f7f027bb6e677` | B commits01…06, chưa main |
| origin/feature/g4-c-dependency-boundaries | `8d4dc396650f660e146fa557a70c9606e6368292` | C commits01…06, chưa main |
| G3 approval publication | `db39c50d9a8d9d53d2c41d026729e5e7905249aa` | Ancestor main; PR4 record trong tracker |
| G3 approval commit | `dac1293` | Ancestor main |
| G3 closeout | `17db6ab` | Publish completion record, parent of HEAD merge |
| Baseline application | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Locked Intel BEFORE treatment |

Không thấy cached A/D feature refs trong `git branch -a`. Không kết luận các branch ấy không tồn tại trên server.

## Architecture / configuration

Java 21/Boot3.5.16; package-by-layer controllers→services→repositories/JPA; JWT RS256 filter chains; InnoDB7tables. Cart/Order item lists có @OrderBy("id"); items lazy. Không @Version/locking methods trên main. Hibernate ddl-auto none/open-in-view false; SQL schema/seed thủ công, không versioned Flyway/Liquibase migrations trong repo/POM. Users có CHECK constraints; không nói toàn schema không CHECK. Food/Cart/Order chưa CHECK/version mới. Docker multi-stage Temurin21, runtime USER10001:10001, Compose MySQL8.4; benchmark compose pin image digest và REPEATABLE-READ. Không chép environment credentials từ Compose/application/seed vào docs.

CI source có GitHub Actions `mvn verify` cho feature pushes/PR main. Existing main test source90 @Test methods/12 test classes,14 Java files gồm utility; 3 MySQL Testcontainers classes (AuthIntegrationTest/OrderIntegrationTest/DatabaseDesignTests). Không đo coverage phần trăm; test source presence không runtime proof. Benchmark kit có W1 read JS, W2 write JS, W3 Python, rootless Kaggle runner/locked toolchain, comparator và aggregate_runs. Historical mirrored dataset bundles không coi là executable source mới; provenance theo manifest từng bundle.

## Danh mục tài liệu đã đọc và fingerprint

Hashes phục vụ kiểm tra snapshot, không là checksum của artifact chạy ứng dụng. Các assessment cũ là historical record, được đối chiếu với later evidence và actual source, không cập nhật chúng.

| Input | Bytes | SHA256 |
|---|---:|---|
| [README.md](../../README.md) | 11505 | `c3ee856f2141a67135e94de660b7455e6fda917bfd8e2648f2a69b18d6de378f` |
| [AGENTS.md](../../AGENTS.md) | 1649 | `f8c16ee8d919326f3582d42265d78475d940dd2d2065a9bfde13d02f4c88125a` |
| [pom.xml](../../pom.xml) | 5042 | `e03d3c266b437fed8cf2da798344e41f9afaf2abf6a1236d62aac2744e05848f` |
| [Dockerfile](../../Dockerfile) | 423 | `24af47b1e41fc2a9e9ae1b76eb3df3a6232c162c4c6cea145588ebe7e79e3fdd` |
| [compose.yaml](../../compose.yaml) | 1334 | `9f07447c3aeda1e52e73a94230075708838def32ca23631d411abff28236fd11` |
| [.github/workflows/ci.yml](../../.github/workflows/ci.yml) | 504 | `7075bca400483e006a96c5daca0c98ddd0256674f0eee14ce875c4f1294ca712` |
| [docs/2026.md](../2026.md) | 1954 | `e3919f1106ec2658569f6cd018b58b81e33942f95d0b61de3700babb78736f65` |
| [docs/Project KTPM.md](../Project%20KTPM.md) | 45321 | `34845e20c70d2e8ab6a5b5d288c54cd812ee1e727eea3f3bde5044200b398332` |
| [docs/architecture-single-restaurant.md](../architecture-single-restaurant.md) | 12398 | `6d9cd13a91ddebc42f040e66c2bb6a2717d1bb566eca9bb0b331410025c46bf6` |
| [docs/database-design.md](../database-design.md) | 7914 | `2d0b3daa377f58589b88539e5a459075a978ca8d0b7a26628a13bce0e400a139` |
| [docs/security-report.md](../security-report.md) | 19925 | `b5ac16a02d14e26800c4343127d73eedf81ae0baef18fafba2ea1eceeb8c4f93` |
| [docs/phase2/00_REQUIREMENTS_AND_BASELINE.md](../phase2/00_REQUIREMENTS_AND_BASELINE.md) | 16269 | `be422993cec2c6559b30ee5a8efc16eb650817de7547c21cd4382357109eada5` |
| [docs/phase2/01_SYSTEM_ASSESSMENT.md](../phase2/01_SYSTEM_ASSESSMENT.md) | 19912 | `d2af0f99ba99f5a79ad4ca1dec8076e91ea1c3d8432b894167e80dfc74ab1e95` |
| [docs/phase2/02_BASELINE_BENCHMARK.md](../phase2/02_BASELINE_BENCHMARK.md) | 68466 | `3a01e11e96dba328984f0c7e02b4ada34ef1f90f380b3c19db32008bb6fa6330` |
| [docs/phase2/03_ARCHITECTURE_DECISIONS.md](../phase2/03_ARCHITECTURE_DECISIONS.md) | 63877 | `4050dafb6d5de796f75b6373903e8edcbaf1920115700bfa020aebbc27ab3a7e` |
| [docs/phase2/GIT_WORKFLOW.md](../phase2/GIT_WORKFLOW.md) | 12244 | `3d5d6a429a1c4eab4ab3cef602e6a655b81e77d18fcf7701b1504d8ff4ab8931` |
| [docs/phase2/ROADMAP.md](../phase2/ROADMAP.md) | 23801 | `f17757059d515a0ffaf1d11c5d4e1e880392654b8852f450de7421445a8b2d51` |
| [docs/phase2/TASK_TRACKER.md](../phase2/TASK_TRACKER.md) | 36131 | `f20fb5218529932e3c9d2aba993eca5d7f5b4dec0c4af7bd4a8d8f0db989ff13` |
| [docs/phase2/implementation/G4-A_CONCURRENCY.md](../phase2/implementation/G4-A_CONCURRENCY.md) | 17253 | `c27af5e91d7772babd880c6aad4f1b4bcc36c04b7c2b1ee66947d2c8a3c1a6e3` |
| [docs/phase2/implementation/G4-B_DATA_ACCESS.md](../phase2/implementation/G4-B_DATA_ACCESS.md) | 13813 | `11eee30bdd848726ad028546a19b6858ce22e2775a91df43f8bda82b34765f54` |
| [docs/phase2/implementation/G4-C_DEPENDENCY_BOUNDARIES.md](../phase2/implementation/G4-C_DEPENDENCY_BOUNDARIES.md) | 12569 | `364c50990915c9bde440fdc0e8f62561f2e860e1e1a03fa37e3c3589eee8eb41` |
| [docs/phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md](../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md) | 12450 | `4934b25c14d4a0c5053a9a6a6ca2f6f1976fe2bdb992fb5775d16db419a99af4` |
| [docs/phase2/System Assessment/01_BUSINESS_ASSESSMENT.md](../phase2/System%20Assessment/01_BUSINESS_ASSESSMENT.md) | 19535 | `dea8e314aabac28fcc615d1cbf1b05ef21ae64242595670eb62bcbea2777334f` |
| [docs/phase2/System Assessment/02_ARCHITECTURE_ASSESSMENT.md](../phase2/System%20Assessment/02_ARCHITECTURE_ASSESSMENT.md) | 28708 | `e129e3ce410826c157dcb910ae758bdc25ac134fddc647ef146d6297f685a4c6` |
| [docs/phase2/System Assessment/03_SOURCE_CODE_ASSESSMENT.md](../phase2/System%20Assessment/03_SOURCE_CODE_ASSESSMENT.md) | 23306 | `ccc7f881c42dfad00af1a49a209c7e54bd5b628682d10dfe9885d38ad81f3360` |
| [docs/phase2/System Assessment/04_DATABASE_ASSESSMENT.md](../phase2/System%20Assessment/04_DATABASE_ASSESSMENT.md) | 28097 | `37e6a257c30324e9ff3cbe27c4ad349809798bc4372ca7ad07815ae414530dae` |
| [docs/phase2/System Assessment/05_API_ASSESSMENT.md](../phase2/System%20Assessment/05_API_ASSESSMENT.md) | 26707 | `a8dd4b77211647558cef43551c16057337dee430d95540e69f3caaa4ffbc9c25` |
| [docs/phase2/System Assessment/06_SECURITY_ASSESSMENT.md](../phase2/System%20Assessment/06_SECURITY_ASSESSMENT.md) | 36763 | `8c569dd923ee8036caf8f2acd06abafc0fd7d75a8df8aeebb1747164ac594b18` |
| [docs/phase2/System Assessment/07_DOCKER_CONFIGURATION_ASSESSMENT.md](../phase2/System%20Assessment/07_DOCKER_CONFIGURATION_ASSESSMENT.md) | 29301 | `42b35ac6703b94f0e5a9702279aa718d13e7b6bdac37bc86cd56ae7eece86dcb` |
| [docs/phase2/System Assessment/08_TESTING_ASSESSMENT.md](../phase2/System%20Assessment/08_TESTING_ASSESSMENT.md) | 39596 | `b9cd82b2a1025286182d68ce3acc3765737f7c7d8be9f0f00fc681e113e64f40` |

## Source / test catalogue (OBSERVED main)

Tên dưới đây được extract từ source, không là proposed methods. Catalogue bao gồm source/application/tests; lookup specific task qua gap cards và RTM. Lombok-generated accessors không liệt kê như source method.

| File | Class / declared methods quan sát được |
|---|---|
| [src/main/java/org/example/Application.java](../../src/main/java/org/example/Application.java) | `Application`; `main` |
| [src/main/java/org/example/common/ApiError.java](../../src/main/java/org/example/common/ApiError.java) | `ApiError`; `ApiError`, `FieldError` |
| [src/main/java/org/example/common/BusinessException.java](../../src/main/java/org/example/common/BusinessException.java) | `BusinessException`; `BusinessException`, `invalid`, `forbidden`, `notFound`, `conflict`, `type`, `code` |
| [src/main/java/org/example/common/CurrentUser.java](../../src/main/java/org/example/common/CurrentUser.java) | `CurrentUser`; `CurrentUser`, `id` |
| [src/main/java/org/example/common/GlobalErrors.java](../../src/main/java/org/example/common/GlobalErrors.java) | `GlobalErrors`; `business`, `invalid`, `badRequest`, `notFound`, `method`, `integrity`, `lockConflict`, `media`, `internal`, `error` |
| [src/main/java/org/example/config/SecurityConfiguration.java](../../src/main/java/org/example/config/SecurityConfiguration.java) | `SecurityConfiguration`; `publicAuth`, `protectedApi` |
| [src/main/java/org/example/controller/AuthController.java](../../src/main/java/org/example/controller/AuthController.java) | `AuthController`; `AuthController`, `register`, `login` |
| [src/main/java/org/example/controller/AuthErrors.java](../../src/main/java/org/example/controller/AuthErrors.java) | `AuthErrors`; `auth`, `duplicate`, `quota` |
| [src/main/java/org/example/controller/AuthJsonAdvice.java](../../src/main/java/org/example/controller/AuthJsonAdvice.java) | `AuthJsonAdvice`; `AuthJsonAdvice`, `supports`, `beforeBodyRead`, `HttpInputMessage`, `getBody`, `getHeaders` |
| [src/main/java/org/example/controller/CartController.java](../../src/main/java/org/example/controller/CartController.java) | `CartController`; `getCart`, `addToCart`, `updateCartItem`, `removeCartItem` |
| [src/main/java/org/example/controller/FoodController.java](../../src/main/java/org/example/controller/FoodController.java) | `FoodController`; `getFoods`, `getFoodById`, `searchFoods`, `createFood`, `updateFood`, `deleteFood` |
| [src/main/java/org/example/controller/OrderController.java](../../src/main/java/org/example/controller/OrderController.java) | `OrderController`; `create`, `list`, `get`, `cancel`, `confirm`, `updateStatus`, `ok` |
| [src/main/java/org/example/dto/AccessToken.java](../../src/main/java/org/example/dto/AccessToken.java) | `AccessToken`; `AccessToken`, `toString` |
| [src/main/java/org/example/dto/AccountCredential.java](../../src/main/java/org/example/dto/AccountCredential.java) | `AccountCredential`; `AccountCredential`, `toString` |
| [src/main/java/org/example/dto/AccountRecord.java](../../src/main/java/org/example/dto/AccountRecord.java) | `AccountRecord`; `AccountRecord` |
| [src/main/java/org/example/dto/AddToCartRequest.java](../../src/main/java/org/example/dto/AddToCartRequest.java) | `AddToCartRequest`; `AddToCartRequest` |
| [src/main/java/org/example/dto/CartDto.java](../../src/main/java/org/example/dto/CartDto.java) | `CartDto`; `CartDto` |
| [src/main/java/org/example/dto/CartItemDto.java](../../src/main/java/org/example/dto/CartItemDto.java) | `CartItemDto`; `CartItemDto` |
| [src/main/java/org/example/dto/CreateOrderRequest.java](../../src/main/java/org/example/dto/CreateOrderRequest.java) | `CreateOrderRequest`; `CreateOrderRequest` |
| [src/main/java/org/example/dto/FoodDto.java](../../src/main/java/org/example/dto/FoodDto.java) | `FoodDto`; `FoodDto`, `fromEntity` |
| [src/main/java/org/example/dto/FoodRequest.java](../../src/main/java/org/example/dto/FoodRequest.java) | `FoodRequest`; `FoodRequest` |
| [src/main/java/org/example/dto/LoginCommand.java](../../src/main/java/org/example/dto/LoginCommand.java) | `LoginCommand`; `LoginCommand`, `toString` |
| [src/main/java/org/example/dto/LoginRequest.java](../../src/main/java/org/example/dto/LoginRequest.java) | `LoginRequest`; `LoginRequest`, `toString` |
| [src/main/java/org/example/dto/LoginResult.java](../../src/main/java/org/example/dto/LoginResult.java) | `LoginResult`; `LoginResult`, `toString` |
| [src/main/java/org/example/dto/NewCustomer.java](../../src/main/java/org/example/dto/NewCustomer.java) | `NewCustomer`; `NewCustomer`, `toString` |
| [src/main/java/org/example/dto/OrderDto.java](../../src/main/java/org/example/dto/OrderDto.java) | `OrderDto`; `OrderDto`, `fromEntity` |
| [src/main/java/org/example/dto/OrderItemDto.java](../../src/main/java/org/example/dto/OrderItemDto.java) | `OrderItemDto`; `OrderItemDto`, `fromEntity` |
| [src/main/java/org/example/dto/OrderPage.java](../../src/main/java/org/example/dto/OrderPage.java) | `OrderPage`; `OrderPage` |
| [src/main/java/org/example/dto/RegisterCommand.java](../../src/main/java/org/example/dto/RegisterCommand.java) | `RegisterCommand`; `RegisterCommand`, `toString` |
| [src/main/java/org/example/dto/RegisterRequest.java](../../src/main/java/org/example/dto/RegisterRequest.java) | `RegisterRequest`; `RegisterRequest`, `toString` |
| [src/main/java/org/example/dto/StatusRequest.java](../../src/main/java/org/example/dto/StatusRequest.java) | `StatusRequest`; `StatusRequest` |
| [src/main/java/org/example/dto/TokenResponse.java](../../src/main/java/org/example/dto/TokenResponse.java) | `TokenResponse`; `TokenResponse`, `toString` |
| [src/main/java/org/example/dto/UpdateCartItemRequest.java](../../src/main/java/org/example/dto/UpdateCartItemRequest.java) | `UpdateCartItemRequest`; `UpdateCartItemRequest` |
| [src/main/java/org/example/entity/AccountStatus.java](../../src/main/java/org/example/entity/AccountStatus.java) | `AccountStatus`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/Cart.java](../../src/main/java/org/example/entity/Cart.java) | `Cart`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/CartItem.java](../../src/main/java/org/example/entity/CartItem.java) | `CartItem`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/Category.java](../../src/main/java/org/example/entity/Category.java) | `Category`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/Food.java](../../src/main/java/org/example/entity/Food.java) | `Food`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/Order.java](../../src/main/java/org/example/entity/Order.java) | `Order`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/OrderItem.java](../../src/main/java/org/example/entity/OrderItem.java) | `OrderItem`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/OrderStatus.java](../../src/main/java/org/example/entity/OrderStatus.java) | `OrderStatus`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/OrderType.java](../../src/main/java/org/example/entity/OrderType.java) | `OrderType`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/PaymentMethod.java](../../src/main/java/org/example/entity/PaymentMethod.java) | `PaymentMethod`; Types/signatures/fields; xem file |
| [src/main/java/org/example/entity/User.java](../../src/main/java/org/example/entity/User.java) | `User`; `User` |
| [src/main/java/org/example/platform/config/AdapterConfiguration.java](../../src/main/java/org/example/platform/config/AdapterConfiguration.java) | `AdapterConfiguration`; `clock`, `passwordHasher`, `pem`, `jwtDecoder` |
| [src/main/java/org/example/platform/security/BCryptPasswordHasher.java](../../src/main/java/org/example/platform/security/BCryptPasswordHasher.java) | `BCryptPasswordHasher`; `hash`, `matches`, `requireLength` |
| [src/main/java/org/example/platform/security/LocalRsaTokenIssuer.java](../../src/main/java/org/example/platform/security/LocalRsaTokenIssuer.java) | `LocalRsaTokenIssuer`; `LocalRsaTokenIssuer`, `issue` |
| [src/main/java/org/example/platform/security/LoginIpFilter.java](../../src/main/java/org/example/platform/security/LoginIpFilter.java) | `LoginIpFilter`; `LoginIpFilter`, `shouldNotFilter`, `doFilterInternal` |
| [src/main/java/org/example/platform/security/LoginRateLimiter.java](../../src/main/java/org/example/platform/security/LoginRateLimiter.java) | `LoginRateLimiter`; `LimitExceeded`, `retryAfter`, `Bucket`, `LoginRateLimiter`, `email`, `ip`, `take` |
| [src/main/java/org/example/repository/AccountRepository.java](../../src/main/java/org/example/repository/AccountRepository.java) | `AccountRepository`; Types/signatures/fields; xem file |
| [src/main/java/org/example/repository/CartRepository.java](../../src/main/java/org/example/repository/CartRepository.java) | `CartRepository`; `saveChanges` |
| [src/main/java/org/example/repository/CategoryRepository.java](../../src/main/java/org/example/repository/CategoryRepository.java) | `CategoryRepository`; Types/signatures/fields; xem file |
| [src/main/java/org/example/repository/FoodRepository.java](../../src/main/java/org/example/repository/FoodRepository.java) | `FoodRepository`; Types/signatures/fields; xem file |
| [src/main/java/org/example/repository/MySqlAccountRepository.java](../../src/main/java/org/example/repository/MySqlAccountRepository.java) | `MySqlAccountRepository`; `MySqlAccountRepository`, `existsByEmailOrPhone`, `createCustomer`, `findCredentialByEmail`, `map` |
| [src/main/java/org/example/repository/OrderRepository.java](../../src/main/java/org/example/repository/OrderRepository.java) | `OrderRepository`; `findPage` |
| [src/main/java/org/example/repository/UserRepository.java](../../src/main/java/org/example/repository/UserRepository.java) | `UserRepository`; Types/signatures/fields; xem file |
| [src/main/java/org/example/service/AccountPersistenceException.java](../../src/main/java/org/example/service/AccountPersistenceException.java) | `AccountPersistenceException`; `AccountPersistenceException` |
| [src/main/java/org/example/service/AuthFailure.java](../../src/main/java/org/example/service/AuthFailure.java) | `AuthFailure`; `AuthFailure`, `code`, `fields` |
| [src/main/java/org/example/service/AuthValidation.java](../../src/main/java/org/example/service/AuthValidation.java) | `AuthValidation`; `AuthValidation`, `email`, `phone`, `text`, `password`, `invalid` |
| [src/main/java/org/example/service/CartService.java](../../src/main/java/org/example/service/CartService.java) | `CartService`; `getCart`, `addToCart`, `updateCartItem`, `removeCartItem`, `getItemsForCheckout`, `clearCart`, `toCartDto`, `cartItemNotFound` |
| [src/main/java/org/example/service/DuplicateAccountException.java](../../src/main/java/org/example/service/DuplicateAccountException.java) | `DuplicateAccountException`; `DuplicateAccountException` |
| [src/main/java/org/example/service/FoodService.java](../../src/main/java/org/example/service/FoodService.java) | `FoodService`; `getActiveFoods`, `getFoodById`, `searchFoods`, `createFood`, `updateFood`, `deleteFood`, `getAvailableFood`, `findByIds`, `reserveStock`, `releaseStock`, `findFood`, `requireCategory`, `requireActive`, `foodNotFound`, `duplicateName`, `escapeLike` |
| [src/main/java/org/example/service/LoginService.java](../../src/main/java/org/example/service/LoginService.java) | `LoginService`; `LoginService`, `login` |
| [src/main/java/org/example/service/OrderService.java](../../src/main/java/org/example/service/OrderService.java) | `OrderService`; `create`, `list`, `get`, `cancel`, `confirm`, `updateStatus`, `canMove`, `moveTo`, `applyOrderTypeRules`, `required`, `trimToNull`, `requireOwner`, `now`, `orderNotFound`, `invalidTransition` |
| [src/main/java/org/example/service/PasswordHasher.java](../../src/main/java/org/example/service/PasswordHasher.java) | `PasswordHasher`; Types/signatures/fields; xem file |
| [src/main/java/org/example/service/RegisterService.java](../../src/main/java/org/example/service/RegisterService.java) | `RegisterService`; `RegisterService`, `register` |
| [src/main/java/org/example/service/TokenIssuer.java](../../src/main/java/org/example/service/TokenIssuer.java) | `TokenIssuer`; Types/signatures/fields; xem file |
| [src/main/java/org/example/shared/api/AuthenticatedUser.java](../../src/main/java/org/example/shared/api/AuthenticatedUser.java) | `AuthenticatedUser`; `AuthenticatedUser` |
| [src/main/java/org/example/shared/api/Role.java](../../src/main/java/org/example/shared/api/Role.java) | `Role`; Types/signatures/fields; xem file |
| [src/test/java/org/example/AdaptersTest.java](../../src/test/java/org/example/AdaptersTest.java) | `AdaptersTest`; `bcryptRoundTripAndUtf8Limit`, `signedTokenContainsServerIdentityAndExpiresExactly` |
| [src/test/java/org/example/ArchitectureTest.java](../../src/test/java/org/example/ArchitectureTest.java) | `ArchitectureTest`; `businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries`, `businessLayerDoesNotCallJpaSpecificRepositoryMethods`, `controllersGoThroughServices`, `repositoriesDoNotDependOnControllers`, `servicesDoNotDependOnControllers` |
| [src/test/java/org/example/AuthIntegrationTest.java](../../src/test/java/org/example/AuthIntegrationTest.java) | `AuthIntegrationTest`; `config`, `seed`, `registration`, `send`, `registerThenLoginAgainstRealMysql`, `seedRolesAndAccountStatuses`, `validationDoesNotCreatePrivilegedOrMalformedAccounts`, `duplicateEmailAndPhoneAre409`, `databaseUniqueProtectsConcurrentInserts`, `loginEmailQuotaAndPublicBearerBehaviour`, `protectedUnknownRouteRejectsInvalidJwt`, `Input`, `echo`, `fail`, `strictJsonIsLimitedToAuthButErrorBodyIsShared` |
| [src/test/java/org/example/AuthWebAndServiceTest.java](../../src/test/java/org/example/AuthWebAndServiceTest.java) | `AuthWebAndServiceTest`; `setUp`, `registerServiceSuccess`, `registerServicePasswordMismatch`, `registerServiceDuplicateAccount`, `loginServiceSuccess`, `loginServiceInvalidCredentials`, `loginServiceAccountLocked`, `webRegisterEndpoint`, `webLoginEndpoint` |
| [src/test/java/org/example/DatabaseDesignTests.java](../../src/test/java/org/example/DatabaseDesignTests.java) | `DatabaseDesignTests`; `loadSampleData`, `sampleDataHasExpectedCountsAndHistoricalTotals`, `demoPasswordsAreBcryptHashes`, `namesAndAccountIdentifiersCannotBeDuplicated`, `cartLinesAndReferencesStayConsistent`, `invalidUserEnumsAndMissingOrderTypeAreRejected`, `orderTypeIsExplicitAndSupportedPaymentsAreAccepted`, `totalsFollowItemChangesWithoutUpdatingTheHeader`, `changingTheMenuPreservesOrderSnapshotsAndTotals`, `schemaCanBeRerunWithoutChangingData`, `sampleDataCannotBeLoadedTwice`, `runScript`, `snapshots`, `values`, `total`, `rollback`, `reject` |
| [src/test/java/org/example/FoodCartSecurityTest.java](../../src/test/java/org/example/FoodCartSecurityTest.java) | `FoodCartSecurityTest`; `tokens`, `token`, `publicMenuWorksWithoutTokenButFoodWritesRequireAuthentication`, `onlyAdminCanWriteFoods`, `cartUsesJwtOwnerAndIgnoresSpoofedOwnerHeader`, `onlyCustomersCanUseAnyCartEndpoint`, `invalidQuantitiesAndFoodIdsNeverReachCartService`, `foodInputBeyondColumnLimitsIs400AndNeverReachesService`, `invalidPriceStockOrStatusIs400AndNeverReachesService`, `uniqueViolationIs409Conflict`, `foodAndCartErrorsUseTheSharedErrorBody` |
| [src/test/java/org/example/FoodServiceTest.java](../../src/test/java/org/example/FoodServiceTest.java) | `FoodServiceTest`; `request`, `food`, `assertError`, `updateWithoutStockOrStatusKeepsCurrentValues`, `updateChecksFoodCategoryAndNameOfOtherFoods`, `deleteOnlyStopsSelling`, `createUsesDefaultsAndChecksNameAcrossWholeMenu`, `missingCategoryOrFoodIsNotFound`, `searchEscapesLikeWildcardsAndRejectsBadKeywords`, `cartCanOnlyAddExistingActiveFood`, `findByIdsReturnsDisplayInfoKeyedById`, `reserveStockChecksAndDecrements`, `checkoutErrorsNameTheFood`, `releaseStockRestoresEvenForInactiveFood` |
| [src/test/java/org/example/LoginIpFilterTest.java](../../src/test/java/org/example/LoginIpFilterTest.java) | `LoginIpFilterTest`; `countsMalformedBodiesBeforeControllerAndDoesNotTrustForwardedIp` |
| [src/test/java/org/example/OrderIntegrationTest.java](../../src/test/java/org/example/OrderIntegrationTest.java) | `OrderIntegrationTest`; `database`, `seed`, `cartTarget`, `checkoutPersistsSnapshotsUpdatesStockAndClearsCart`, `timestampsAreStoredAsUtcWallClock`, `cartClearFailureRollsBackHeaderItemsStockAndCart`, `unavailableOrMissingFoodRollsBackEarlierReservations`, `customerScopeEmployeeFiltersAndBothServingFlowsUseRealMysql`, `employeeCancellationKeepsConfirmationAndRollsBackIfSavingFails`, `cancellationRestoresStockOfFoodThatStoppedSelling`, `missingOrEmptyCartsDoNotCreateOrders`, `userWithoutCartSeesEmptyCartAndReadsDoNotInsertRows`, `cartCrudFeedsDeliveryCheckoutAndProtectsOtherOwners`, `cartShowsFoodThatStoppedSellingButCannotAddIt`, `cartTimestampsComeFromMysql`, `quantityOverflowDoesNotChangeCart`, `cartWriteAndCheckoutRollBackTogether`, `add`, `stock`, `cartRows`, `total` |
| [src/test/java/org/example/OrderServiceTest.java](../../src/test/java/org/example/OrderServiceTest.java) | `OrderServiceTest`; `setUp`, `dineIn`, `order`, `food`, `assertCode`, `checkoutUsesServerPricesInCartOrderAndClearsCartLast`, `missingCartIsEmptyCartAndDoesNotTouchFoodsOrOrders`, `appliesOrderTypeRulesBeforeCallingCart`, `CreateOrderRequest`, `deliveryKeepsTrimmedRecipientAndBlankNoteBecomesNull`, `emptyCartOrFoodFailureNeverSavesOrClears`, `customerListIsAlwaysScopedAndEmployeeDefaultsToActiveOrders`, `ownershipIsCheckedBeforeAnyMutation`, `everyStatusTransitionMatchesServingTypeAndConfirmationMetadata`, `confirmIsPendingToConfirmedOnly`, `customerCanOnlyCancelPendingAndStockIsRestoredOnceInItemOrder` |
| [src/test/java/org/example/OrderWebTest.java](../../src/test/java/org/example/OrderWebTest.java) | `OrderWebTest`; `tokens`, `token`, `order`, `unauthenticatedAndWrongRolesNeverReachService`, `subjectThatIsNotADatabaseIdIsForbidden`, `creationReturnsLocationAndServerCalculatedSnapshot`, `listAndDetailReturnPageAndSnapshot`, `allThreeStatusEndpointsCallTheCorrectUseCase`, `businessFailuresHaveExplicitJsonStatus`, `lockConflictsAre409RetryableInsteadOf500`, `CannotAcquireLockException`, `numericEnumsAre400AndNeverReachService`, `malformedBodiesIdsAndEnumsAre400`, `missingOrTooLongFieldsAre400WithFieldErrors` |
| [src/test/java/org/example/RateLimiterTest.java](../../src/test/java/org/example/RateLimiterTest.java) | `RateLimiterTest`; `getZone`, `withZone`, `instant`, `fixedWindowAndIndependentBuckets`, `concurrentRequestsCannotOverrunQuota` |
| [src/test/java/org/example/TestAuthKeys.java](../../src/test/java/org/example/TestAuthKeys.java) | `TestAuthKeys`; `TestAuthKeys`, `register`, `create`, `pem` |
| [src/test/java/org/example/dev/LocalTokenCli.java](../../src/test/java/org/example/dev/LocalTokenCli.java) | `LocalTokenCli`; `main`, `readPem` |

## Branch-only symbols và reproducible read-only queries

B branch: OrderRepository.findPageIds/findWithItemsByIdIn, OrderService.assemblePageContent và OrderQueryCountIntegrationTest chỉ có ở branch. C branch: repository exceptions, ArchitectureTest.repositoriesDoNotDependOnServices/topLevelPackagesAreFreeOfCycles và new repository/service tests chỉ có ở branch. Main A/D proposed methods/classes phải ghi PLANNED; không link file chưa tồn tại như existing.

```bash
git status --short
git branch -a
git rev-parse HEAD origin/feature/g4-b-two-step-fetching origin/feature/g4-c-dependency-boundaries
git log -12 --oneline
git merge-base --is-ancestor dac1293 HEAD
git merge-base --is-ancestor db39c50d9a8d9d53d2c41d026729e5e7905249aa HEAD
git diff --stat main...origin/feature/g4-b-two-step-fetching
git diff --stat main...origin/feature/g4-c-dependency-boundaries
```

Finding B-R01: B service import PageRequest vi phạm existing architecture boundary; [review](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md). Source comparisons không thay runtime test.

## Re-discovery01/12/2026 — current authoritative delta

Main/HEAD và cachedB/Ctips không đổi;chỉ mộtmainworktree,khôngfetch/checkout/rebase/merge. Initialstatus nay có thêm untracked `docs/huyhoang.zip` so với30/11;haiarchive `docs.zip`/`docs/huyhoang.zip` không đọc nội dung/ghi đè,xác minhhashgiữ nguyên. Docs46 files được backup/fingerprint trước sửa,không bỏ user changes.

Preflight run `hardening-20261201T061747Z` đã tạo ignoredtarget compile/classes/reports/taskJDK21/brancharchives và rawsanitizedevidence trong docs/huyhoang/Evidence/hardening-20261201T061747Z. DefaultJava17;task-localTemurin21.0.12.1,Wrapper3.9.11,Docker29.1.3,Testcontainers1.21.4,MySQL8.4.13,RRobserved,SpringBoot3.5.16,DataJPA3.5.13,Hibernate6.6.53.Final,Connector9.7.0. Fullmain90 pass,Bsnapshot26/1Archfailure,Csnapshot39 pass;BEFOREB01(8 tests/3RED),C01(7 tests/2RED) độc lập. No G4-A/Dnewimplementation hoặc integrationmerge.

Actualcommand/time/exit/source/evidence ở [preflight](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Bytecode/nativeJDBCcapability không appNO_WAITproof;actualAppSessionFactorydialectchưa introspect riêng,không suy verifiedfield từmanualDialectconstructor. Ports8080/8081occupied,không gọishared app/DB. JDK/toolingexport task-local,không global package/dependency/CIchange. Source/testcatalogue30/11 còn applicable;futurelocking/probetestclasses vẫn PLANNED.

</details>
