# Coding Execution Playbook — prompts sẵn dùng khi gate mở

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Execution checkpoint:** Checkpoints1(A01) và D01 trong checkpoint7 đã được thực thi; cả hai REVIEW_READY. Không chạy lại từ đầu hoặc mở checkpoint2/D02 trước Huy acceptance. Current source/worktrees/evidence/next exact action tại [ledger](IMPLEMENTATION_EXECUTION_LOG.md). Các câu “phiên coding sau” bên dưới là historical preparation contract, không phủ nhận test execution mới.

> Ngày01/12/2026. **Không tự thực thi các prompts này trong hardening.** Source main b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c; re-discover trước mỗi checkpoint.
> Owner Hoàng,reviewer Huy cho A/D/G5 primary; B/C vẫn Huy owner. Tracker/approved plans/ADRs ưu tiên hơn prompt.

## Common execution contract

Mỗi prompt dưới là yêu cầu implementation **cho phiên coding sau**. Đọc AGENTS,Task ID/dependencies/AC và [readiness](05_IMPLEMENTATION_READINESS_GATE.md). Chỉ tạo/dùng branch workstream khi phiên đó cho phép; hardening không checkout/rebase/merge. Không commit/push/PR/merge nếu chưa explicit request. Giữ user changes,không whole-file formatting hoặc sửa owner khác. Nếu predecessor chưa DONE/accepted đúng workflow,NO-GO,không tự dùng template/local test file để bypass.

Preflight đầu phiên: `git status --short`, `git branch --show-current`, `git rev-parse HEAD`; selected Java21+Maven3.9.11,Docker usable,Testcontainers DB isolated. Hiện Java host17,task-local JDK21 từ preflight ở:

```bash
TASK_JDK="/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21"
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw -version
```

Nếu path không còn,tìm JDK21 có sẵn hoặc restore từ image21 đã được phê phạm vi task;không cài system package/đổiglobal/dependencies. Chỉ chạy tests mà datasource được DynamicPropertySource/Testcontainers override;không dùng8080/8081/shared DB. Mỗi Maven invocation phải có per-command env prefix như trên; lệnh `env ... ./mvnw -version` không thay Java cho lệnh sau. Các prompts dùng `$TASK_JDK`, phải thiết lập biến này theo Common execution contract trước chạy; không dùng Java17.

Evidence mới ở unique run directory PLANNED,không overwrite reports: full SHA+working-tree diff/harness hashes,environment,exact command/start/end/exit,Surefire XML/log đã redact,timeline/DB/assertion outputs và reviewer state. Test mới chưa tồn tại→chỉ run command sau khi tạo hợp lệ;compile error không là expected RED. Các source refs dưới relative repository root.

## Checkpoint 1 — G4-A-01: targeted concurrency test skeleton

```text
Thực hiện riêng G4-A-01 trong /home/hoang/ByteMe-phase2.
Required reading: AGENTS.md; docs/phase2/TASK_TRACKER.md row G4-A-01;
docs/phase2/GIT_WORKFLOW.md; implementation/G4-A_CONCURRENCY.md và ADR-001/G3.2;
docs/huyhoang/G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md,03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md;
docs/huyhoang/Evidence/PREFLIGHT_EXECUTION_REPORT.md,05_IMPLEMENTATION_READINESS_GATE.md.
Prerequisites: G3-04 DONE; revalidate JDK21/Docker/MySQL isolation; baseline main90pass
không tự dùng lại nếu source/config đổi. Không cần elapsed-budget approval A-03 để viết tests A-01.
Allowed: tạo PLANNED src/test/java/org/example/OrderConcurrencyIntegrationTest.java
và helpers chỉ test-only trong ownership A. Compile trên existing create/update/cancel APIs.
Forbidden: production/source/schema/benchmark changes; PageRequest/B list/Auth C/D edits;
production hooks; sleeps làm synchronization chính; auto retries; commit/push/PR tự ý.
Steps:
1. Inventory existing OrderIntegrationTest fault injection,TestAuthKeys và transaction wiring.
2. Commit disposable fixtures trước workers; dedicated2transactions/2connections; active-proxy check.
3. Implement scoped repository observer theo BASELINE_READ_SCHEDULE trong spec,
preserve original proxy/delegate once; C1/C2/C4 invariants,rollback/holder-contender skeleton.
4. Capture ready/read/lock/commit/rollback timeline; fresh final DB read; finally releases/cancels/quiescence.
5. Run valid compiling cases. Lưu Expected RED hoặc Unexpected PASS đúng quan sát;
không ép violation hoặc compile failure. A-NW future method-specific assertions chỉ sau A-02/A-03,
không gọi proposed method chưa tồn tại gây lỗi compile.
Commands sau tạo file: env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=OrderConcurrencyIntegrationTest
và impacted existing OrderIntegrationTest khi cần xác minh fixture/proxy/fault path.
Expected: harness hữu dụng,compiled tests,raw baseline outcome và invariant/rollback assertions;
0fabricated results. Expected RED không là baseline regression đã sửa.
Stop: hook không match,no tx overlap,workers không quiesce,DB target không isolated,
cần production hook/architecture change. Classify HARNESS/INFRA/INCONCLUSIVE thay PASS.
Reviewer Huy: barrier placement/proxy preservation/final DB/negative assertions/timeout cleanup;
acceptance skeleton theo tracker. Report changed files,commands,all outcomes và missing proof.
Next gate A-02 chỉ mở khi A-01 deliverable/evidence/review được công nhận đúng workflow.
Không tự làm A-02 hoặc đổi tracker DONE trong lượt này.
```

## Checkpoint 2 — G4-A-02: repository lock methods

```text
Thực hiện G4-A-02 chỉ khi G4-A-01 prerequisite đã đạt; đọc tracker/ADR001/approved A plan,
A design02,transaction03 và signatures hardening; kiểm branch/môi trường trước sửa.
Allowed files: CartRepository.java,FoodRepository.java,OrderRepository.java A-owned lookup;
targeted A tests/helpers cần verify lock contract. Không B FILTER/page/fetch/count hoặc service mutation.
Steps: add proposed Optional<Cart> findByUserIdForUpdate(Long),
List<Food> findAllByIdForUpdate(Collection<Long>) với distinct IDs/ORDER BY id ASC,
Optional<Order> findByIdForUpdate(Long),PESSIMISTIC_WRITE và local jakarta.persistence.lock.timeout=0.
JPA imports chỉ repository,không schema/index/Version/serializable/native fallback/global timeout.
Guard empty IDs,no skipLocked,missing rows không masquerade conflict.
Run env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=ArchitectureTest,OrderConcurrencyIntegrationTest;
inspect SQL/order/transaction participation; stage targeted tests theo A-02 requirement,
không claim appNO_WAIT pass nếu chưa A-03. Preserve RED tests của later mutation paths có rationale.
Evidence: scoped diff/generated SQL/required test outcomes/source+working-tree identities.
Stop nếu query order/lock behavior khác approved design;record finding/Huy review.
DoD: locking methods correct,Food IDs ASC,no unrelated repository change;reviewer kiểm ownership.
Next A-03 chỉ sau A-02 prerequisite accepted;không tự triển khai A-04/A-05.
```

## Checkpoint 3 — G4-A-03: application NO_WAIT gate

```text
Thực hiện G4-A-03 chỉ sau A-02,đọc A/06_MYSQL_NO_WAIT_VERIFICATION.md và OD01/OD02.
Không coi PF20 JDBC capability hoặc mocked409 là application proof.
Trước run phải có Huy/team-approved elapsed budget+measurement boundary record.
Thiếu approval→NEEDS_APPROVAL,không tự coi <1s/>3s đã approved.
Allowed: verification tests/evidence của actual repository methods và web path được scaffold;
không orchestrate remainingA hoặc đổi production locking design.
Steps: committed fixtures,independentT1/T2,holder-ready sau actual Cart/Food/Order lock;
monotonic measurement generated ORM SQL/hint0,type/cause JDBC→Hibernate→Spring;
holder còn giữ tới contender xong; bounded futures; marker rollback/fresh DB;
HTTP mapping integration: test-only transactional gateway dùng repository thật + HTTP adapter/GlobalErrors thật
(theo A/06),không mock lock exception,không production endpoint/matcher mới. Production mutation
HTTP contention chỉ kiểm thêm sau A-06/A-08,không wire orchestration sớm để vượt dependency.
Assert409 CONCURRENT_UPDATE/no-store/no vendor leak/no Retry-After/no retry và marker rollback.
Commands: env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=OrderConcurrencyIntegrationTest,OrderWebTest,ArchitectureTest
(nếu suite cần focused method,use actual existing method names,chưa có thì ghi PLANNED).
Record failures ở query/flush/commit,không blanket-map business exceptions.
Stop gate A-04/A-05 nếu hint ignore/wait default/unknown type/HTTP500/rollback missing;
archive failure và request ADR001 review,no native/isolation/global-timeout/retry fallback.
DoD: actual app no-wait proof theo approved budget và typed-error/rollback contract.
Reviewer Huy verify timeline/budget/SQL/cause/HTTP/DB. Next A-04/A-05 chỉ khi A-03 accepted.
```

## Checkpoint 4 — G4-A-04 / G4-A-05: locked snapshot và batch stock

```text
Chỉ thực hiện task A-04/A-05 được yêu cầu khi cả A-02/A-03 prerequisites đã đạt;
giữ mỗi task deliverable/evidence riêng,không gộp status. Đọc A plan/design/transaction/test spec.
A-04 allowed CartService.getItemsForCheckout→proposed getItemsForCheckoutLocked và clearCart
trong same outer transaction;lock Cart trước items,capture LinkedHashMap snapshot;
missing/empty giữ EMPTY_CART tại create. Không mở scope Cart CRUD/first-cart race.
A-05 allowed FoodService.reserveStock/releaseStock batch replacement/extensions,
updateFood/deleteFood locking lookup; signatures proposed trong design02.
Steps: normalize distinct IDs ASC→one locking query→validate missing/active/quantity/stock
và overflow toàn bộ trước mutate→reserve/release once→return immutable keyed snapshots.
Release inactive Food vẫn được;metadata-only update vẫn lock;success/API unchanged.
No JPA imports service/no partial flush/no REQUIRES_NEW/no retry/schema/config change.
Tests: env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=FoodServiceTest,OrderServiceTest,OrderConcurrencyIntegrationTest,ArchitectureTest
cập nhật mocks chỉ A-owned cases;đừng sửa B list tests.
Assert sort/all-before-mutate managed entities,stock/cart/order DB rollback,admin races,
empty/missing semantics và output order gốc độc lập lock order.
Evidence per task,source/SQL/tx timeline/unit+DB reports. Stop on stale preload/lock release sớm,
query không đáp ứng order,exception swallowed. Reviewer Huy kiểm lock graph/compatibility.
Next A-06 chỉ sau cả A-04/A-05 accepted,không tự mở từ một trong hai task.
```

## Checkpoint 5 — G4-A-06 / G4-A-07: mutation orchestration và API conflicts

```text
A-06 chờ A-04/A-05;A-07 chỉ sau A-06. Đọc approvedA plan và A/07 contract.
Allowed A-owned OrderService.create/cancel/confirm/updateStatus/moveTo,mutation tests;
GlobalErrors.lockConflict/OpenAPI chỉ nếu actual evidence chứng minh gap.
Steps: create locked Cart snapshot→batch Food reserve→OrderItem snapshot theo cart order→save→clear;
Order transitions locked Order trước owner/state validation;cancel group quantities/lockFoodsASC/release once;
keep canMove/timestamps/order-type/ownership/DTO contracts. Keep outer REQUIRED/DEFAULT;
confirm self-invocation vẫn dựa outer proxy,chứng minh active transaction khi entry.
A-07 actual lock conflict→409 CONCURRENT_UPDATE/no-store/no retry;existing business codes giữ;
không generic RuntimeException→409 hoặc sửa spec success schemas.
Commands: env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=FoodServiceTest,OrderServiceTest,OrderWebTest,OrderIntegrationTest,OrderConcurrencyIntegrationTest,ArchitectureTest
Record flush/commit failures,all rollback/final-state assertions và source/patch hash.
Stop nếu phải sửa B list/query,C Auth,D fallback,changing approved lock policy hoặc latency threshold.
Reviewer Huy kiểm atomicity,metadata snapshots,owner/transitions,exception classification.
A-08 chờ A-03,A-06,A-07 accepted;giữ separate task outcomes,không status theo group.
```

## Checkpoint 6 — G4-A-08 / G4-A-09: gates và review handoff

```text
A-08 chỉ sau A-03/A-06/A-07. Đọc A acceptance08/review09 và exact trackerAC.
Run targeted unit/web/MySQL suites rồi env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test full existing+new per approvedA plan.
Inventory tests theo source mới,không hardcode90;archive all failures/errors/skips trước run kế tiếp.
C1/C2/C4/rollback/NO_WAIT proof,zero unresolvedP0 và no scope drift;official G6 latency vẫn pending.
No rerun-until-green;classify infra/harness/application/evidence issue,fix trong ownership khi được yêu cầu.
A-09 chỉ sau A-08 và Huy G4-B-07 cross-review. Prepare concrete review package:
base/head/working-tree patch+SHA,evidence/results/risks/checklist,locks/signatures handoff cho B.
Chỉ commit/push/PR/merge khi user đã explicit yêu cầu;không tạo approval hoặc mergeSHA giả.
Nếu B-07/reviewer approval còn thiếu,report BLOCKED A-09,không merge hay tự tiếp quản reviewHuy.
Reviewer checks exact ownership/no schema/config/protocol drift và required CI/local results.
Next B owner rebase/gates/merge sau A;C sau B;D sau C;không tự thực hiện B/C coding.
```

## Checkpoint 7 — G4-D implementation theo từng gate

```text
Đọc D baseline/design/matrix/plan/spec/sharedAuth/review,ADR004 và per-task readiness.
Chỉ task đầu đủ predecessor được thực hiện;không dùng prompt group để skip D gates.
D-01 (G3-04DONE): chỉ new PLANNED FailClosedAuthorizationTest/test-only context;
18 normalized operations×4 callers,registered probe ngoài existing matchers,production chains active;
record BEFORE valid-role invocation/no desired denial,expectedRED nếu actual;no production edit.
D-02 sau D-01: chỉ protectedApi terminal authenticated→denyAll,giữ path/method order/roles/handlers.
D-03 sau D-01/D-02:72 cases,positive đúngboundary actor/DTO,status;negative401/403+JSON+headers/no calls.
D-04 sau D-02:probe3roles403/anonymous401/Bearer/no-store,counter0,handler thật tồn tại.
D-05 chờ D-04+C-05;chỉ OtherModuleController/scope-check actual method
strictJsonIsLimitedToAuthButErrorBodyIsShared/test-only setup;giữ globalJSON/error purpose,
không C persistence fixtures/assertions;final integrate sau C merge,không production allowlist.
D-06 chờ D-03/04/05+C-06:security/Auth/ArchUnit+impacted gates same integrated source.
D-07 chờ D-06+C-07:rebase/review/merge chỉ khi user authorize đúng workflow,merge cuối.
Commands sau file tồn tại: env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=FailClosedAuthorizationTest,FoodCartSecurityTest,OrderWebTest,AuthWebAndServiceTest,ArchitectureTest
và env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test -Dtest=AuthIntegrationTest trên isolatedTestcontainers;C new tests khi đã integrated.
No payload/endpoints/permissions/schema/production helper changes;role không thay ownership.
Stop on matcher shadowing/new permit necessity/context leakage/current-route regression.
Reviewer Huy kiểm matrix/probe/context/shared diff;record task-specific evidence,không declareallDdone.
```

## Checkpoint 8 — G5 verification/freeze handoff

```text
Chỉ bắt đầu G5 sau bốn G4 merges và required gates;templates/preflight không mở task.
G5-01 ownerHoàng full env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw test trên integratedSHA,expected inventory/zeroerrors/skips đúngpolicy;
G5-03 ownerHoàng ≥45 eligible actual-transaction-overlap C1 rounds,all attempts retained,
C2/C4/state/rollback/freshDB integrity/zero targeted5xx;use approved spec/protocol,không officialbenchmark.
G5-06 fix verified blocker ngay khi xuất hiện (entry đủfourmerges),reproducer→ownedfix→focusedretest→
full integrated rerun khi required;B/C finding chuyểnHuy,không sửa owner khác.
G5-02/04/05 do Huy,Hoàng review API/query/pagination/Docker/cleanup evidence,
không tiếp quản hoặc chạy black-box vào sharedstack. G5-07 freeze Huy owner/Hoàng reviewer,
chỉ sau allG5/noP0;applicationSHA/JAR/build/tests/schema/benchmarklocks manifest thật.
Stop if missingreports/overlap/NO_WAIT/architecture/security gate,datasourceunsafe,source/JARmismatch.
Preserve failed evidence;no rerun-until-green/no codechange silent afterfreeze/no mixedSHA group.
DoD per exact tracker;reviewer/date/result thật. Next Huy G6prep/runs saufreeze,
HoàngG6-08/12 support/evaluate rồi G7 finalization khi dependencies đạt;không tự officialAFTER.
```

## G5–G7 primary tasks: input/output và recovery contract

Các task này không có method signature sản phẩm mới; không bịa Java file để điền template. Source input là integrated/frozen app tương ứng và evidence chain;output là artifact theo task card.

| Task | Input / allowed scope | Verification / DoD / recovery |
|---|---|---|
|G5-01 |Four-merge integrated SHA,full suite,test environment |Raw counts/XML/exit;failure classification;preserve failed reports,fix gate beforefreeze |
|G5-03 |Same SHA,approved C1/C2/C4 fixtures/protocol |≥45 eligible C1 overlap,all attempts ledger,zero violations/targeted5xx/finalDB;missingoverlap INCONCLUSIVE |
|G5-06 |Verified failures,reproducer,method owner |Scopedfix/retest log hoặc no-fix-needed backed byverification;no ownership takeover |
|G6-08 |Huy smoke/run incident inputs,frozen app/harness/locks |Incident/no-incident closure;proposedpatch được review;appchange re-freeze/rerun,không tự đổilocks |
|G6-12 |G6-10 +G5-01/02 reports,bốnADR criteria |Pass/fail/inconclusive từngcriterion;minimumNOT_MET không performancePASS;preservecomparabilitylimitations |
|G7-01 |FourmergedADRs/implementation/correctness artifacts |Architecturepre-draft→finalevidence backedreport;không claims trướcG6 |
|G7-02 |G5-07 freeze,source/test/evidence refs |Diagrams/RTM known/future slots rõ;link/symbolvalidation,không fabricatedartifact |
|G7-03 |G7-01/02 +G6-12 |Finalarchitecture/limitations/trade-offs;review claims từraw results |
|G7-05 |G7-03 +HuyG7-04 |Quality attribute criterion ledger;consistency/performance/maintainability/security/modifiability |
|G7-08 |Fourmerges,actualdemoenvironment,G6claimfinalization |Demorunbook/rehearsal/fallback evidence,nocredentialleak;actualfailurepreserved |
|G7-09 |HuyG7-06/07 +G7-08 |Finalrequirements/DoD/packageaudit,signedonlyrealreview;unmetgatecannottemplatePASS |
|G7-13 |ApprovedG7-11 package/hash,submissionincident |Sameacceptedcontent/receipt/no-incidentclosure;no unapprovedcontentchange or inventedreceipt |

Exact verification commands cho document tasks: run link/symbol/RTM validation theo VALIDATION_REPORT trên actual frozen source;G6 evaluation dùng existing comparator/aggregator commands do Huy vận hành theo official harness guide. Không chạy official benchmark hoặc tự chọn productionDB vì prompt này. Để rollback documentation correction,giữ version/evidence và sửa chính xác own prose,không xóa raw artifacts/đổi acceptedresults.

## Java selection rule cho mọi prompt

`env JAVA_HOME=... PATH=... ./mvnw -version` chỉ áp dụng cho invocation đó, không export môi trường cho các lệnh tiếp theo. Thiết lập `TASK_JDK` bằng path trong Common execution contract, rồi dùng **per-command prefix cho mọi Maven command**. Không chạy bare wrapper với default Java17. Các prompt riêng phải đọc common contract này trước thực thi. Không sửa shell profile hoặc global Java configuration.
