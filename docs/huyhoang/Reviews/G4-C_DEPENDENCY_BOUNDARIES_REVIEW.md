# G4-C — Technical review và chuẩn bị human reviewer decision

**Observed UTC:** 2026-12-02T14:24:35.235918+00:00. **Owner:** Bùi Công Huy. **Human reviewer:** Nguyễn Văn Huy Hoàng.

**Phạm vi:** C-01…C-07 / ADR-003; A/B compatibility và D shared Auth handoff. Chỉ static review, đọc historical raw XML và CI logs đã có. Không chạy application tests, apply patch, submit review, thay tracker hoặc mở CP4.

**Kết luận kỹ thuật: RECOMMEND_APPROVAL.** Chưa phát hiện correctness/security/architecture source defect trong diff được review. Recommendation đã được Hoàng trực tiếp xác nhận qua actual post-merge technical approval; xem decision record ở đầu. Official tracker/publication reconciliation còn pending, CP3 đã mở local D execution; không AI/GitHub approval giả. Không yêu cầu Huy viết lại C hoặc chạy lại CI chỉ để tạo approval.

Source of truth: [ADR-003 và approved gates](../../phase2/03_ARCHITECTURE_DECISIONS.md#8-adr-003--remove-repository-to-service-dependency-and-enforce-package-boundaries), [approved C plan](../../phase2/implementation/G4-C_DEPENDENCY_BOUNDARIES.md), [workflow §2/3/5](../../phase2/GIT_WORKFLOW.md), [latest tracked TASK_TRACKER snapshot tại 245eed6](../Evidence/cp3-20261202T140351Z/observed-source/docs/phase2/TASK_TRACKER.md), [playbook CP3/4](../07_CODING_EXECUTION_PLAYBOOK.md#checkpoint-3--c-integration-readiness), [execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Local tracker/source ở 553e9fc cũ hơn remote; không dùng local reverse imports hoặc local C TODO làm bằng chứng C chưa merge.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## A. Exact reviewed source và provenance

| Ref / artifact | Full identity | Scope |
|---|---|---|
| Local HEAD/main + cached origin/main | 553e9fc35c6509f7980d8749931a00402bbc375b | Giữ nguyên A+B; CP2 tested source |
| PR8 head / live C | 0e8f9d015acd39582e4ac7523132fee6789a3090 | Actual reviewed diff từ A+B; 11 source/test files đổi |
| Actual remote main / PR8 merge | 245eed60314e270817459235d09be359ea44c758 | Merged 2026-12-02T13:40:21Z; A→B→C ancestry exit0 |
| PR CI checkout (synthetic merge) | 603b25b7267d3e304f58b6dd13ff54101a8f61e9 | Parents 553e9fc + 0e8f9d0; không phải actual published merge SHA |
| Tree của C head / synthetic merge / actual merge | 83792d8cdfaae41a221b844a3d2c8630e5aa704b | Cả ba tree IDs khớp; commit IDs khác nhau |

Live refs kiểm tra lại bằng `git ls-remote --heads origin main feature/g4-c-dependency-boundaries`; không fetch root refs. Object inspection dùng `target/cp3-20261202T140351Z/inspection.git`, không checkout working tree. PR8 vẫn MERGED, reviews/comments rỗng, reviewDecision rỗng tại observation; [PR8 snapshot](../Evidence/cp3-20261202T140351Z/PR8.json) giữ bằng chứng lịch sử, không overwrite.

**Hiệu chỉnh provenance CP3 trước:** GitHub run metadata `headSha` là C head cho cả hai events; điều đó không xác định checkout của PR job. Checkout logs cho thấy push job chạy 0e8f9d0, PR job chạy 603b25b. Không có bằng chứng workflow checkout chính actual merge245eed6. Tree equality hỗ trợ source applicability, không biến hai runs thành direct actual-merge executions. [PR8 diff](https://github.com/BuiHuy16/ByteMe-phase2/pull/8/files), [synthetic merge/tree](https://api.github.com/repos/BuiHuy16/ByteMe-phase2/commits/603b25b7267d3e304f58b6dd13ff54101a8f61e9).

## B. C-01…C-07 acceptance review

Source references dưới đây luôn thuộc **0e8f9d0**, không local main cũ. `S1…S8` được định nghĩa ở mục C. `E1…E5` ở mục D.

| Task | Approved acceptance criteria | Source evidence | Test evidence / assertion được review | Findings / remaining gap | Technical recommendation |
|---|---|---|---|---|---|
| G4-C-01 (`c8fb9d0`, trước rebase `be286ed`) | BEFORE đúng 1 cycle và 2 reverse imports; không exclude package để xanh | S1: added rules51–62; original adapter có hai service imports; rebased commit chỉ thêm15 lines của rules | E1: historical raw Architecture7 /2 failures; repositoriesDoNotDependOnServices nêu4 constructor-call dependencies tới2 service exception classes; cycle rule nêu đúng1 repository↔service cycle. Không nhầm2 failed rules với2 dependency edges | XML thuộc old be286ed, không phải new c8fb9d0 run. Blob ArchTest/adapter/Auth test giữa old/rebased C01 đã so sánh khớp; historical BEFORE scope được giữ | RECOMMEND_APPROVAL — original baseline có raw proof; không claim new rebased BEFORE execution |
| G4-C-02 (`32c787f`) | Exceptions không import service/controller/HTTP; giữ cause | S2: repository-local unchecked base + duplicate subtype, constructors gọi super(cause) | RepositoryExceptionTest 2 assertions cause identity và subtype; E2/E3 mỗi run2/2 | Không có source defect được tìm thấy; internal type names không xuất hiện trong outward controller contract | RECOMMEND_APPROVAL |
| G4-C-03 (`0f024ed`) | Adapter0 service imports; mapping/entity/transaction behavior không đổi | S3: chỉ đổi exception construction; giữ @Transactional readOnly/write, saveAndFlush, mapping, SQL1062 + email/phone constraint detection | MySqlAccountRepositoryTest6 incl2 parameterized duplicate constraints, generic failure/type, cause identity, entity/result mapping; MySQL Auth race8-suite giữ unique DB proof; Arch direction/cycle7/7 | SQL vendor inspection là existing design; không mở transaction/vendor refactor ngoài approved scope | RECOMMEND_APPROVAL |
| G4-C-04 (`4762771`) | Duplicate/general type/cause semantics, validation/login không đổi | S4/S5: catch repository subtype trước base; chỉ catch repository calls; hash ngoài catch; duplicate initCause; validation/token/account-state flow giữ | AuthServiceExceptionMappingTest6: duplicate create, precheck true, exists/create general failures, login lookup failure, hash failure không bị map; AuthWebAndServiceTest10 giữ success/invalid/locked behavior | Không thấy broad catch nuốt validation hoặc hash exception; approved service exceptions vẫn outward | RECOMMEND_APPROVAL |
| G4-C-05 (`a7d7283`) | Duplicate409 ACCOUNT_CONFLICT; no-store/payload policy; không leak DB; D-owned blocks không đổi | S6: chỉ C duplicate/race methods+SQLException import đổi; S7 web adds cause/no-leak contracts; S8 unchanged handlers | AuthIntegrationTest8: duplicate email/phone409+code+no-store từ send helper; response không chứa duplicate entry/uq_users_/sql; race exactly1 success + loser cause1062 + finalrow1. Web tests assert generic500/INTERNAL_ERROR/no-store/no SQL/JDBC leakage | Race case gọi repository trực tiếp để chứng minh unique/race; outward mapping được proof ở unit+web layers, không claim HTTP race test mới. D echo/error/JSON method, controller và fixture unchanged | RECOMMEND_APPROVAL — technical C05 đủ review; human handoff acknowledgement còn chờ |
| G4-C-06 (`7133c3f`) | Architecture0 reverse/0 cycle; Auth pass; không chạm A/B/D owned methods | S1 gates unchanged5+new2, import all production packages/no new exclusions; diff whitelist11 files; A/B/security paths unchanged | E2 push + E3 PR each193/193 incl Arch7/Auth8/web10/repo6+2/mapping6/A/B gates. E4 owner-recorded targeted39 và171 phân biệt với observed CI | Không có new local run. Không gán full193 cho old39 hoặc source khác. Raw CI XML không được upload; logs+reviewed tests đủ source-linked observed CI result | RECOMMEND_APPROVAL |
| G4-C-07 (`0e8f9d0`) | Sau B merge, updated A+B base; reviewer approves; A/B preserved; merge SHA và architecture evidence recorded | Ancestry553e9fc→Chead→245eed6; exact tree comparison; PR8 merge record; S1/C guards; B09 existing accepted record trong latest tracker | E2/E3 PASS193 trên head/synthetic merge với source tree bằng actual merge; A61/NOWAIT4/B8; merged source test tree không drift | **C-REV-01 P1:** actual reviewer approval chưa recorded; tracker IN_REVIEW dù merged. Các technical gates đạt; official acceptance chưa đạt, không infer approval từ merge | RECOMMEND_APPROVAL cho nội dung kỹ thuật; formal closure PENDING HUMAN DECISION |

Không thay approved acceptance hoặc ownership. C01…06 latest tracker vẫn TODO; C07 IN_REVIEW; recommendation không sửa official rows.

## C. Architecture và actual source contracts

- **S1:** [src/test/java/org/example/ArchitectureTest.java:14–68](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/ArchitectureTest.java#L14-L68). `DO_NOT_INCLUDE_TESTS`, importPackages("org.example"); năm gates cũ giữ nguyên. `repositoriesDoNotDependOnServices`51–55 cấm repository→service; `topLevelPackagesAreFreeOfCycles`58–62 dùng slices org.example.(*).. và beFreeOfCycles. Không ignoreDependency, allow-list hoặc loại production package. Controller→repository, repository→controller và service→controller gates vẫn chạy; service không phụ thuộc web/DB libs hoặc JpaRepository methods.
- **S2:** [AccountRepositoryException.java:1–7](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/repository/AccountRepositoryException.java#L1-L7), [DuplicateAccountRecordException.java:1–7](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/repository/DuplicateAccountRecordException.java#L1-L7). RuntimeException→AccountRepositoryException→DuplicateAccountRecordException, repository package, cause preserved, không HTTP handling. `Throwable` cause có thể chứa vendor detail nội bộ; unchanged error handlers chỉ trả generic message, không serialize cause.
- **S3:** [MySqlAccountRepository.java:20–64](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/repository/MySqlAccountRepository.java#L20-L64). ReadOnly exists/findCredential, write create; repository sở hữu saveAndFlush/JPA và SQLException detection. Không service imports. Mapping User→AccountRecord/AccountCredential unchanged; no schema/isolation/annotation change.
- **S4:** [RegisterService.java:24–60](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/service/RegisterService.java#L24-L60). Pre-check true vẫn DuplicateAccountException không cause; duplicate repository signal map qua helper initCause; other repository error map AccountPersistenceException. Hashing outside try, post-create CUSTOMER/ACTIVE invariant giữ nguyên.
- **S5:** [LoginService.java:26–46](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/service/LoginService.java#L26-L46). Credential lookup map repository error; invalid credentials, inactive account, record validation và tokens.issue giữ nguyên. Service chỉ dùng repository interface/local contract, không MySqlAccountRepository implementation/JPA/SQL.
- **S6:** [AuthIntegrationTest.java:49–52,96–161](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/AuthIntegrationTest.java#L49-L161). Helper no-store còn hiệu lực cho duplicate responses; race tăng cause assertions, không bỏ final DB row count. D OtherModuleController141–148 / strictJson…149–161 không đổi so với A+B; C không thêm fixture bypass chain.
- **S7:** [AuthWebAndServiceTest.java:93–132](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/AuthWebAndServiceTest.java#L93-L132); [MySqlAccountRepositoryTest.java:33–101](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/repository/MySqlAccountRepositoryTest.java#L33-L101); [RepositoryExceptionTest.java:9–24](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/repository/RepositoryExceptionTest.java#L9-L24); [AuthServiceExceptionMappingTest.java:33–101](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/test/java/org/example/service/AuthServiceExceptionMappingTest.java#L33-L101). Added assertions không thay weaker expected results hoặc skip tests.
- **S8:** [AuthErrors.java:28–31](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/controller/AuthErrors.java#L28-L31) giữ ACCOUNT_CONFLICT; [common/GlobalErrors.java:77–85](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/common/GlobalErrors.java#L77-L85) giữ generic INTERNAL_ERROR và no-store. Hai files không đổi trong PR8. Không nhầm GlobalErrors vào controller package.

Public interface [AccountRepository.java:8–12](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/src/main/java/org/example/repository/AccountRepository.java#L8-L12) giữ nguyên:

```java
boolean existsByEmailOrPhone(String email, String phone);
AccountRecord createCustomer(NewCustomer input);
Optional<AccountCredential> findCredentialByEmail(String email);
```

Hướng dependency trong scope: controller→service→repository interface/exceptions→adapter/entity; repository không quay lại service/controller. AccountRepository vẫn nằm repository package theo ADR; không claim toàn application đã là hexagonal architecture. Shared AuthenticatedUser/Role/TokenIssuer contracts không đổi, không cần PermissionService hoặc Principal API mới cho D.

## D. CI evidence review — inventory và source applicability

| Evidence | Identity / source / command | Result và limitation |
|---|---|---|
| E1 historical BEFORE raw | [PF21-C01 XML](../Evidence/hardening-20261201T061747Z/PF21-C01-surefire/TEST-org.example.ArchitectureTest.xml), [provenance](../Evidence/hardening-20261201T061747Z/snapshot-C01-provenance.json), source be286edba09372261d483f0dbe585d920d976a0a | 7 tests/2 expected failures/0 errors/skips; one cycle/two imported service types; historical, không current AFTER |
| E2 push CI [46892404047](https://github.com/BuiHuy16/ByteMe-phase2/actions/runs/46892404047) | Checkout **0e8f9d0…**; `mvn --batch-mode --no-transfer-progress verify`; Java21 Temurin theo workflow; job13:31:35–13:33:48Z | **193/193**, 0 failures/errors/skips, BUILD SUCCESS; direct C head execution |
| E3 PR CI [46893357420](https://github.com/BuiHuy16/ByteMe-phase2/actions/runs/46893357420) | Checkout **603b25b…**, run metadata headSha0e8f9d0; same command; job13:36:52–13:39:18Z | **193/193**, 0 failures/errors/skips; source tree bằng actual merge245eed6; không direct actual-merge commit execution |
| E4 owner-recorded reports | [C06](../Evidence/cp3-20261202T140351Z/observed-source/docs/phase2/evidence/G4-C-06_ARCHITECTURE_COMBINED_GATE.md), [C07](../Evidence/cp3-20261202T140351Z/observed-source/docs/phase2/evidence/G4-C-07_REBASE_PR_PREPARATION.md) | Targeted39/171 và verify193 do owner ghi. CI193 kiểm độc lập qua GitHub log; không nhận prose như raw XML |
| E5 prior CP3 package | [metadata push](../Evidence/cp3-20261202T140351Z/CI-46892404047.json), [metadata PR](../Evidence/cp3-20261202T140351Z/CI-46893357420.json), [push excerpts](../Evidence/cp3-20261202T140351Z/CI-46892404047-test-excerpts.json), [PR excerpts](../Evidence/cp3-20261202T140351Z/CI-46893357420-test-excerpts.json), [manifest](../Evidence/cp3-20261202T140351Z/SHA256SUMS) | Immutable snapshots; selected log lines, không complete raw log/CI XML. New review kiểm checkout log riêng ở E2/E3; không chỉnh old metadata |

Checkout log evidence đọc lại bằng `gh run view <id> --log`:

```text
46892404047 2026-12-02T13:31:48.6199541Z 0e8f9d015acd39582e4ac7523132fee6789a3090
46893357420 2026-12-02T13:37:05.3875309Z 603b25b7267d3e304f58b6dd13ff54101a8f61e9
```

`git rev-parse 0e8f9d0^{tree}` và `245eed6^{tree}` trong isolated object repository đều83792d8c…; `gh api repos/BuiHuy16/ByteMe-phase2/commits/603b25b7267d3e304f58b6dd13ff54101a8f61e9` trả cùng tree và đúng2parents. [Workflow](https://github.com/BuiHuy16/ByteMe-phase2/blob/0e8f9d015acd39582e4ac7523132fee6789a3090/.github/workflows/ci.yml) chỉ chạy push feature/** và pull_request→main, không trigger main-push mới. API `actions/runs/46893357420/artifacts` trả total_count0; không có uploaded CI Surefire XML trong run đã kiểm. Historical PF17-C XML có sẵn nhưng thuộc old8d4dc39, không thay CI current-source evidence.

Cả hai logs có cùng inventory bên dưới; cộng các suite counts = **193**, không chỉ tin dòng BUILD SUCCESS:

| Test class (prefix org.example.) | Count mỗi run | Coverage liên quan |
|---|---:|---|
| FoodServiceTest | 11 | Food behavior/A compatibility |
| AdaptersTest | 2 | Auth adapters |
| OrderWebTest | 10 | Order API/error regression |
| OrderConcurrencyIntegrationTest | 61 | A locking/transitions/rollback/concurrency |
| FoodCartSecurityTest | 9 | Existing security regression |
| OrderIntegrationTest | 14 | Order integration |
| FoodBatchStockTest | 6 | Batch stock behavior |
| ArchitectureTest | 7 | Existing5 + reverse/cycle2 |
| repository.MySqlAccountRepositoryTest | 6 | Adapter cause/mapping/vendor detection |
| repository.RepositoryExceptionTest | 2 | Exception hierarchy/cause |
| AuthIntegrationTest | 8 | MySQL register/login/roles/validation/duplicate/race/quota/JWT/scope |
| service.AuthServiceExceptionMappingTest | 6 | Repository→service mapping |
| AuthWebAndServiceTest | 10 | Service/web status/body/header contracts |
| LoginIpFilterTest | 1 | Existing filter |
| RateLimiterTest | 2 | Existing quota |
| OrderMutationBatchTest | 3 | Mutation batch behavior |
| DatabaseDesignTests | 10 | Existing schema invariants |
| OrderServiceTest | 13 | A mutation + B list contract |
| RepositoryNowaitIntegrationTest | 4 | Application NOWAIT/conflict mapping |
| OrderQueryCountIntegrationTest | 8 | B pagination/filter/order/query counts |
| **Total** | **193** | Mỗi suite0 failures/errors/skips |

Auth integration8 methods: registerThenLoginAgainstRealMysql; seedRolesAndAccountStatuses; validationDoesNotCreatePrivilegedOrMalformedAccounts; duplicateEmailAndPhoneAre409; databaseUniqueProtectsConcurrentInserts; loginEmailQuotaAndPublicBearerBehaviour; protectedUnknownRouteRejectsInvalidJwt; strictJsonIsLimitedToAuthButErrorBodyIsShared. Nhóm repo6 gồm5 methods với duplicate constraint parameterized2 invocations, không đếm nhầm6 methods.

Chưa có D terminal-deny suite/72-role matrix trong CI này; Auth scope đang dùng authenticated fallback chưa đổi. Không có official45-round G5 campaign, D integrated acceptance, frozen AFTER performance hoặc human approval được suy ra từ193 PASS. Không chạy local runtime mới trong phiên này.

## E. A/B/C compatibility và ownership

Diff553e9fc→0e8f9d0 đổi đúng5 production files C (2 exceptions mới, adapter, Register/Login) và6 test files (Arch/Auth integration/Auth web +3 mới). Không đổi OrderService/OrderRepository/OrderServiceTest/OrderQueryCountIntegrationTest/Cart/Food paths, entities/DTO, security config, schema/config/dependencies hoặc existing error handlers. Sáu A/B blobs đã so sánh trong [CP3 source checks](../Evidence/cp3-20261202T140351Z/readiness-source-checks.json); diff11-file whitelist xác nhận phần còn lại không bị C sửa. Coordination docs thay đổi riêng để ghi local-gate C và existing B09 decision; không waive C reviewer requirement.

C giữ A transaction/lock methods và B list/query assembly. Runtime compatibility được hỗ trợ bởi193 CI với A61, NOWAIT4, order/service/web và query8; B sizes1/5/20/50 đều3 app SELECT/3 captured/0 collection fetches. Không gán các assertions/concurrency campaign ngoài inventory cho CI này; không claim không thể deadlock hoặc performance improvement.

## F. Shared Auth / D handoff review

| Component | Owner | Review result / required preservation |
|---|---|---|
| duplicateEmailAndPhoneAre40996–106 / databaseUniqueProtectsConcurrentInserts107–127 / DB setup | C/Huy | Assertions mạnh hơn; C05 DB fixture/cleanup giữ; D không chỉnh những blocks này |
| OtherModuleController141–148 / strictJson…149–161 | D/Hoàng | Không đổi bởi C; mục đích echo200 / error500 / trailingAuthJSON400 giữ |
| @Import + nested ScopeSecuritySetup trong prepared patch | D/Hoàng | Test-only chain @Order(0), match chính xác /scope-check/echo và /scope-check/error; authenticated JWT; không production allow-list |
| SecurityConfiguration.protectedApi fallback / FailClosedAuthorizationTest | D/Hoàng | Chưa tích hợp remote main; D dirty snapshot giữ nguyên; boundary test không được import ScopeSecuritySetup |
| ArchitectureTest / C persistence assertions | C/Huy | D không sửa/nới để integration PASS |

Patch [D05-owned-auth-blocks.patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch), SHA256 **19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f**. Base Auth blob ef1714b trên Chead/remote main khớp patch preimage. Prior CP3 dry-check exit0 đã kiểm target cụ thể ngoài root repository, chỉ `--check`, không apply; [exact command/result](../Evidence/cp3-20261202T140351Z/readiness-source-checks.json).

Static review patch xác nhận chỉ thêm @Import và nested test setup; không bỏ/đổi assertion, không sửa persistence fixtures hoặc endpoint production. `@TestConfiguration` và explicit @Import là cơ chế isolation dự kiến; phải kiểm actual beans/context sau integration, static dry-check không chứng minh runtime isolation. JWT converter mặc định của test chain chỉ phục vụ JSON fixture không consume principal; không thay production principal contract.

D05 còn phải áp dụng đúng owned setup trên ready source sau human C decision, giữ C blocks/fixtures, restore scope200/500/400 trong D denyAll candidate. D06 phải chạy cùng-source C architecture/Auth + D72/probe4/controller0/invalidBearer3 + security + impacted A/B/full regression. Detached CD187 và D standalone168PASS/1FAIL là historical khác source; không thay gate mới. Không apply patch hoặc mở CP4 trong phiên này.

## G. Findings tại technical review trước human decision — current disposition ở đầu

| Finding | Severity | Actual evidence / problem | Disposition / owner |
|---|---|---|---|
| C-REV-01 | **P1 — formal acceptance/evidence gate** | PR8 MERGED245eed6 nhưng reviews=[], comments=[], reviewDecision rỗng; latest tracker C07 IN_REVIEW, C01…06 TODO; C07 preparation record nói chưa approval. Không chứng minh approval không tồn tại ngoài sources đã kiểm, nhưng chưa đủ record để đóng official acceptance | RESOLVED_FOR_LOCAL_EXECUTION bởi actual Hoàng post-merge decision đã lưu; Huy/Hoàng còn reconcile official merge/status record qua workflow. Không yêu cầu code fix; không retrospective fabricated pre-merge approval; Actual decision mở local CP3 gate; official publication/status pending |
| C-REV-02 | **P3 — provenance wording** | CP3 prose cũ nói cả hai CI chạy Chead, trong khi PR checkout603b25b; metadata headSha không phải checkout identity. Source tree603b25b=Chead=actualmain nên không phát hiện source mismatch | Đã hiệu chỉnh trong review này và ledger; giữ historical CP3 artifacts nguyên; không tạo new CI run hoặc thay raw evidence |

**P0:** không tìm thấy trong scoped source review. **P2:** không có maintainability defect đủ căn cứ để ghi finding. Không biến absence of uploaded XML thành source failure; đó là evidence-retention limitation. Nếu reviewer yêu cầu XML archive, Huy cung cấp đúng existing reports/provenance nếu còn, hoặc coordinated verification mới với run ID riêng; không gắn oldPF17 XML cho current CI.

## H. Technical recommendation và reviewer comment dự thảo

**Overall technical recommendation: RECOMMEND_APPROVAL cho source content tại0e8f9d0 / tree83792d8c.** C01…06 có source/test/CI đủ để Hoàng ra quyết định kỹ thuật; C07 technical integration evidence đủ, formal tracker reconciliation/publication còn pending. C-REV-01 đã có actual Hoàng decision record ở đầu; AI recommendation/draft không được dùng thay record đó.

**Draft bên dưới CHƯA được Hoàng xác nhận, CHƯA gửi/đăng; chỉ sử dụng sau khi Hoàng đọc và chủ động xác nhận.** Không đăng như approval đã có trước merge. PR8 đã merged, record actual post-merge review timestamp theo workflow/quyết định dự án.

> Tôi đã đọc và xác nhận technical review G4-C tại head `0e8f9d015acd39582e4ac7523132fee6789a3090`, đã merge vào main `245eed60314e270817459235d09be359ea44c758` qua PR #8. Implementation phù hợp ADR-003: repository-local exceptions giữ cause; adapter không còn service imports; Register/Login giữ outward service exceptions và API/error behavior; hai architecture rules mới không nới exclusions. Auth duplicate409/no-store/no DB leakage và unique-race assertions được bảo toàn/tăng coverage; D-owned scope/JSON blocks và A/B ownership không đổi.
>
> Tôi chấp thuận nội dung kỹ thuật G4-C được review. Evidence: push CI46892404047 checkout0e8f9d0 và PR CI46893357420 checkout synthetic merge603b25b đều193/193 PASS,0 failures/errors/skips. Hai checkout trees bằng actual merge tree83792d8c; đây không phải direct actual-merge run hoặc D-integrated/G5 acceptance. Các gates gồm Architecture7, AuthIntegration8, concurrency61, NOWAIT4 và query8; sizes1/5/20/50 đều3 SELECT/3 statements/0 collection fetches.
>
> Đây là reviewer decision tại thời điểm tôi thực sự xác nhận/đăng, không xác nhận có approval trước merge. Đề nghị đối soát C01…07 tracker và ghi reviewer/date/head/CI/merge provenance đúng workflow. Chấp thuận này không bao gồm D05/D06 runtime isolation, D acceptance, official G5, freeze hoặc benchmark. D phải giữ C persistence assertions, áp dụng test-only scope policy đúng ownership và chạy lại required gates trên source tích hợp.

Nếu Hoàng chưa đồng ý, không dùng câu “Tôi chấp thuận”; ghi REQUEST_CHANGES với actual finding hoặc yêu cầu evidence cụ thể. AI không submit comment/review, không ký thay reviewer.

## I. Handoff requirements cho Huy và CP3 closure

1. **Không còn thiếu C source/merge/CI:** PR8/main245eed6 và hai green CI đã xác minh; không yêu cầu Huy reimplement/rebase C lần nữa.
2. **Human review record:** Hoàng xác nhận hoặc yêu cầu thay đổi dựa trên package này; Huy phối hợp ghi nhận actual decision/date/source. Nếu decision ngoài GitHub, cần actual accepted project decision basis, không tự mở rộng PR7 exception hoặc backdate approval.
3. **C handoff acknowledgement:** Huy xác nhận head/base/CI links và method ownership S6; C fixtures/duplicate/race assertions phải giữ; D chỉ Import/scope setup và D terminal fallback/test. Dùng existing source/CI reports, không tạo tài liệu tổng thể mới. Nếu còn exact-source raw XML, cung cấp như supporting archive; current CI logs đã có source-linked evidence nhưng không có uploaded XML.
4. **Tracker/merge reconciliation:** Huy/Hoàng theo quyền thực tế cập nhật C07 merge record/status và C01…06 khi đủ Git workflow conditions; không đổi criteria/owner. Phiên này không sửa official tracker.
5. **CP4 readiness sau human gate:** verify remote SHA không drift, preserve dirty D + untracked test, chọn ready candidate chứa A+B+C (245eed6 hoặc successor đã review). Chưa cấp quyền commit/push/merge/rebase; không chạy playbook rebase trên dirty D. Sau đó mới D05 scoped setup→required tests→D06 same-source/full gate→Huy D review.

**Closure sau actual user decision:** C technical approval RECORDED_POST_MERGE; CP3 local gate MET; CP4/D05 và CP5/D06 LOCAL_VERIFIED trên candidate. Official tracker publication chưa thực hiện. Không tự mở gate hoặc ký nhận C. [D integration procedure](../G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md) và playbook giữ exact execution steps, không cần lập kế hoạch lại.

## J. Verification limitations và scope compliance

Không new local runtime execution; không CI trên commit245eed6 trực tiếp; không downloaded current CI XML, chỉ logs/run metadata/source inspection. BEFORE oldbe286ed và PF17-C old8d4dc39 giữ scope lịch sử. No D-integration proof từ C-only CI. No exhaustive proof future defects/deadlock absence/performance improvement.

Chỉ review doc này và execution ledger được cập nhật; historical suffixes và CP2/CP3/raw manifests giữ nguyên. Source/test/config/schema/database/root refs/history và D/CD dirty worktrees không thay đổi; no Git publish/integration action, no review submission, no patch application. Validation đã chạy: current relative links PASS; git diff --check exit0; ledger69 unique task IDs; chỉ2 allowed docs thay đổi,1.415 existing files khác giữ hash; root refs và D/CD status/head/source hashes không đổi; CP2 manifest23/23 và CP3 manifest21/21 PASS. Official tracker/criteria/status không được sửa. Các old validation manifests là historical snapshots, không bị cập nhật để khớp docs mới.

## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Review G4-C — dependency boundaries

> Technical task reviews02…06 now also prepared: [task-level checks/findings](../Evidence/deferred-20261201T103453Z/cross-workstream-technical-review.json). Independent existing same-SHA evidence reused,CD full187 tested anew. All local review packages REVIEW_READY,official acceptance REVIEW_DEFERRED;B04/B06 architecture blocker remains.

> **Current cached refs rechecked:** B=eaf259781062a8ef1be1ce08cf1f7f027bb6e677,C=8d4dc396650f660e146fa557a70c9606e6368292; not fetched/live-remote verification. B-R01 still PageRequest.of at OrderService.list line88; ownerHuy action. C+D full187PASS on detachedCbase with scopedDpatch,not official Cacceptance or A+B+C+D integration. A/Bmethodownership [checks](../Evidence/deferred-20261201T103453Z/ownership-check.json)PASS; no ownercode takeover.

**Current reviewer package:** [review-handoff](../Evidence/implementation-20261201T080424Z/review-handoff.json) kiểm lại cached C không đổi,không fetch. C01 BEFORE `be286edba09372261d483f0dbe585d920d976a0a`7 rules/2 Expected RED (reverse repository→service/cycle); independent raw hardening reports đã có. Current C `8d4dc396650f660e146fa557a70c9606e6368292`:39 selected PASS. Đã đọc source ArchitectureTest hiện tại qua EX05;7 rules giữ boundary/cycle constraints. Local C01 review package REVIEW_READY; official owner publication/PR provenance PENDING. Không dùng isolated39PASS thay integrated C05/C06/C07 acceptance hoặc mở D05 shared Auth gate; không Huy ownership takeover.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · snapshot main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Hoàng reviewer; Huy primary owner. Task: G4-C-01, G4-C-02, G4-C-03, G4-C-04, G4-C-05, G4-C-06, G4-C-07. OBSERVED static review; runtime/approval PENDING.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [workflow](../../phase2/GIT_WORKFLOW.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Snapshot và actual implementation

Cached ref `origin/feature/g4-c-dependency-boundaries` tại `8d4dc396650f660e146fa557a70c9606e6368292`, chưa main. Repository exceptions `AccountRepositoryException`, `DuplicateAccountRecordException` đã có trên branch. MySqlAccountRepository bỏ hai service imports, giữ MySQL 1062/uq_users_email/uq_users_phone detection và throw wrappers giữ cause. RegisterService.register map duplicate/general failures ở precheck và create; LoginService.login map lookup failure. `duplicateAccount` helper giữ cause bằng initCause vào existing service exception.

ArchitectureTest trên branch có `repositoriesDoNotDependOnServices` và `topLevelPackagesAreFreeOfCycles` bên cạnh5 rules gốc. New branch test classes `org.example.repository.RepositoryExceptionTest`, `MySqlAccountRepositoryTest`, `org.example.service.AuthServiceExceptionMappingTest` tồn tại. `AuthIntegrationTest`/`AuthWebAndServiceTest` có persistence changes riêng. Không copy source sang main hay thực hiện C implementation trong khảo sát30/11.

## Evidence posture

Branch tracker ghi BEFORE7 tests/2 failures, later7/7 architecture và targeted Auth/unit/MySQL gate counts. Đó là existing record, chưa raw XML/log cùng commit được independently verify trong khảo sát30/11. Mark NEEDS_REVIEW cho C-01…06; C-07 còn chờ B merge và rebase. Không dùng branch prose để khai báo C-05/C-06 DONE trên main hoặc mở D shared gate không theo workflow.

## Review từng task

| Task | Acceptance phải đối chiếu | Reviewer action |
|---|---|---|
| G4-C-01 | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-02 | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-03 | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-04 | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-05 | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-06 | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-07 | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | Đối chiếu source đúng branch SHA + raw report; chờ B merge/rebase trước integration acceptance. |

## Boundary và behavior checklist

- [ ] Repository exceptions unchecked, giữ cause, không HTTP/service/controller imports.
- [ ] Adapter0 service import; vendor1062 chỉ email/phone constraint đúng, general failure giữ original cause; mapping/entity/transaction behavior không đổi.
- [ ] Duplicate precheck và unique-race đều existing DuplicateAccountException/409 ACCOUNT_CONFLICT/no-store; generic persistence500 INTERNAL_ERROR/no-store không leak DB message.
- [ ] Validation/password/hash/token/login inactive/invalid behavior giữ, exception mapping không bắt hasher failure như repository failure.
- [ ] ArchUnit import tất cả production packages;0 repository→service,0 top-level cycle, không allow-list/exclude để xanh.
- [ ] C không sửa OrderService/OrderRepository/Cart/Food/security fallback/DTO/schema; D-owned scope-check block giữ nguyên cho D tích hợp.
- [ ] Raw BEFORE failures có đúng offending path, AFTER reports cùng actual SHA; source0 imports không tự chứng minh architecture suite pass.
- [ ] Sau B merge rebase integrated A+B; rerun C/Auth+impacted A/B; Hoàng review, merge C trước D, cung cấp merge SHA/evidence cho D.

## D handoff

Huy cung cấp C-05/C-06 accepted evidence, shared Auth fixture/method diff và C merge SHA. Hoàng sửa đúng scope-check/test-only setup sau prerequisite, không overwrite persistence assertions; D rerun C gates sau final rebase. Nếu cycle khác phát hiện, đưa ADR003 review, không nới rule hoặc refactor rộng trong conflict resolution.

## Reviewer closure

- [ ] Findings được owner xử lý và raw reports/evidence cùng head SHA đã kiểm.
- [ ] Gate sau rebase/integration đủ, không giảm acceptance hoặc đổi ownership.
- [ ] Chỉ ghi sign-off khi reviewer thực sự approve; đợt docs chưa approve.

## Hardening 01/12 — BEFORE/AFTER snapshot evidence độc lập

PF21-C01 tạibe286ed chạy7architecture tests với2expectedfailures: repository→service và top-levelcycle. PF17-C tại8d4dc396650f660e146fa557a70c9606e6368292 chạy39 selectedtests pass:ArchUnit7,AuthMySQL8,Authweb10,repositoryexception/adapter8,service mapping6. Đã archive sanitizedXML/logs với fullSHA/extractionhash,không chỉnh source hoặc actual branch.

Kết luận hẹp: selected C source boundaries/Auth mapping regression VERIFIED trên snapshot độc lập;không main integratedA+B+C acceptance,không C-07 merge/sign-off hoặc tự đổi C-01…06TODO. Huy vẫn cần integratedraw reports sau B merge,rebasepreserve A/B và review thật. Đừng dùng C39 pass để che B-R01 hoặc bỏ C checks sau Dcontextintegration. Source/testreferences còn đúng;không phát hiện reverse dependency mới ở C snapshot trong gates đã chạy.

[Actual preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) là source kết quả mới;BEFOREfailures/AFTERpass khác codeSHA có provenance,không rerun-until-green cùng code. Matrixsharedownership dưới cross-phase giữ contractC/D.

</details>
