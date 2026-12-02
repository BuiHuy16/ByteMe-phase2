# G4-B re-review — current merged source

**Cập nhật hiện hành:** 2026-12-02T13:26:25.789124+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Separate sourcefix, runtime retest and actual review acceptance

**Phạm vi / Task IDs:** Hoàng reviewer, Huy owner · B01 …09; B-R01.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## CP2 — runtime verification ngày 02/12/2026

**FIX_CONFIRMED_BY_TEST — TECHNICAL_CLOSURE_RECOMMENDED; official acceptance không thay đổi.** Tested SHA `553e9fc35c6509f7980d8749931a00402bbc375b`, chứa A `f81378c`, merge A `c63ece3`, fix B-R01 `ce68896` và B `3398fb1`. Chạy một lần trong Git-archive isolation, inputs khớp commit, Java 21/Maven Wrapper/MySQL Testcontainers: **26 tests, 0 failures, 0 errors, 0 skipped, exit 0** (ArchitectureTest 5, OrderServiceTest 13, OrderQueryCountIntegrationTest 8). UTC 13:25:29.940709–13:26:25.789124.

Page sizes **1/5/20/50** đều **3 application SELECT / 3 captured statements / 0 collection fetches**. ID-only pagination, bulk fetch không paginate, explicit count, ordering, scope/filter, empty page và zero/multi-item DTO được assertions xác minh. SQL strings không được test in ra; SQL evidence là runtime assertions + source excerpts + raw XML/counts, không phải raw SQL transcript. ArchUnit 5 rules PASS, không suy hai rules bổ sung của C đã chạy. A mutation methods/locking contracts được static-compare và service regression PASS; chưa chạy lại A concurrency/NOWAIT hay full regression.

Commands, timestamps, tool versions, source manifest, XML và kết quả: [run.json](../Evidence/cp2-20261202T132446Z/run.json), [raw console](../Evidence/cp2-20261202T132446Z/maven-console.log), [SQL evidence](../Evidence/cp2-20261202T132446Z/sql-evidence.json), [A/B compatibility](../Evidence/cp2-20261202T132446Z/AB-static-compatibility.json), [SHA256 manifest](../Evidence/cp2-20261202T132446Z/SHA256SUMS). Giữ PR7 review/CI và B09 official reconciliation riêng; C chưa tích hợp, D-05 vẫn chờ prerequisite. Các kết luận pending runtime B-R01 trong historical sections là trạng thái trước CP2.

## Current reviewer conclusion

**FIX_CONFIRMED_BY_TEST — TECHNICAL_CLOSURE_RECOMMENDED.** Main 553e9fc containsPR7merge, Bhead 3398fb1 andfix ce68896. LiveB 3398fb1 verifiedatrediscovery; cachedorigin/feature/g4-b-two-step-fetching eaf2597 stale. Old current claims B-R01unfixed/AunmergedbelowareSUPERSEDED, oldPF17failure remains valid historical BEFORE.

Original finding B-R01High: OrderService.list called PageRequest.of/import Spring Data, violatesP1-05 and ArchitectureTest.businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries. Fix3files14insertions/11deletions: OrderRepository adds primitive wrapper, OrderService calls(page, size)without import, OrderServiceTest stubs/verifiesnew5argoverload. NoArchrule/query/A-owned method change.

```java
// repository wrapper at OrderRepository:44–47
 default List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type,
                               int page, int size) {
     return findPageIds(userId, statuses, type, PageRequest.of(page, size));
 }
```

## Two-step/pagination review

ID only query FILTER owner/status/type+ createdAt DESC, idDESC, no implicit count; fetchdistinctleftjoinitemsbyIDswithoutPageable, keep zero items; validate reject duplicate/missing/unexpected IDs thenreorder andmapDTO; explicit count same FILTER/ readOnly snapshot, emptyskipsfetchbutcounts. Page validation/overflow/size1…100/customer owner/employeequeue/item id AS C unchanged. Preserve A findByIdForUpdate /mutation locks. No new static regression found in reviewed scope; notwholeapplication PASS orlatencyimprovement.

## Evidence and remaining closure

HistoricalPF17B( eaf2597 ):26 tests/1Archfailure, service 13/query 8 pass. [B08recorded evidence](../../phase2/evidence/G4-B-08_REBASE_INTEGRATION.md) records ce68896 A+B135/full 175, Arch5/query 8, app/captured 3 for all 1/5/20/50; raw exact new head 175 archive notfoundamongrelevantartifactschecked, rootstale164XMLnotreplacement. Documentation finalization trước CP2 không chạy tests. CP2 hiện có independent raw reports trên main 553e9fc: 26/26 PASS; không xác minh lại owner full 175.

 CP2 đã thực thi đúng ba suites, exit 0. Đề nghị đóng technical finding B-R01 trên tested SHA; official reviewer acceptance và B09 giữ pending. Actual PR7 CI/review record cần owner cung cấp; B07/B08 canonical DONE giữ nguyên.

## Task-level handoff / check list

| Task | Original acceptance | Current source status | Remaining review |
|---|---|---|---|
| G4-B-01 | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-02 | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-03 | Zero-item Order còn tồn tại; không lazy item query/order | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-04 | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-05 | Không duplicate/missing; item/root order, total, fields và scopes đúng | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-06 | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |
| G4-B-07 | B locking findings resolved; approval recorded without editing A-owned methods | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-08 | A locks preserved; A+B targeted/impacted regression pass; no scope drift | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-09 | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | CP2 PASS; đề nghị technical closure B-R01; chờ actual PR7 review/CI record và authorized B09 reconciliation |

- [x] New head static diff confirms no forbiddenserviceDBdependency, noArchweakening.
- [x] ExactnewheadArch/list/query/page/SQL reports verified, impacted A preserved.
- [ ] Actual review/CI/ B09 record reconciled by authorized owner; no fabricated approval.

CP2 không sửa B code hoặc tests; không có runtime failure trong ba suites đã chạy. [CP2](../07_CODING_EXECUTION_PLAYBOOK.md).


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Review G4-B — two-step fetching

> Technical task reviews02…06 now also prepared: [task-level checks/findings](../Evidence/deferred-20261201T103453Z/cross-workstream-technical-review.json). Independent existing same-SHA evidence reused,CD full187 tested anew. All local review packages REVIEW_READY,official acceptance REVIEW_DEFERRED;B04/B06 architecture blocker remains.

> **Current cached refs rechecked:** B=eaf259781062a8ef1be1ce08cf1f7f027bb6e677,C=8d4dc396650f660e146fa557a70c9606e6368292; not fetched/live-remote verification. B-R01 still PageRequest.of at OrderService.list line88; ownerHuy action. C+D full187PASS on detachedCbase with scopedDpatch,not official Cacceptance or A+B+C+D integration. A/Bmethodownership [checks](../Evidence/deferred-20261201T103453Z/ownership-check.json)PASS; no ownercode takeover.

**Current reviewer package:** [review-handoff](../Evidence/implementation-20261201T080424Z/review-handoff.json) kiểm lại cached B ref không đổi; không fetch/live-remote verification. B01 BEFORE raw source `53236033061e48d4e233895e65c04e8bc9675591`8 invocations/3 Expected RED đúng page sizes5/20/50. Current B `eaf259781062a8ef1be1ce08cf1f7f027bb6e677`: hardening independent26 tests/25PASS/1ArchUnit failure; current EX04 source vẫn `OrderService.list`line88 PageRequest.of. **B-R01 VERIFIED failure trên cached snapshot**, không còn chỉ static suspicion. Huy owner sửa repository wrapper, chạy ArchUnit/list/query/page gates với new head. Hoàng reviewer không sửa code hoặc tự đóng owner tasks; local B01 review package REVIEW_READY, official acceptance/publication PENDING.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · snapshot main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Hoàng reviewer; Huy primary owner. Task: G4-B-01, G4-B-02, G4-B-03, G4-B-04, G4-B-05, G4-B-06, G4-B-07, G4-B-08, G4-B-09. OBSERVED static review; runtime/approval PENDING.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [workflow](../../phase2/GIT_WORKFLOW.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Snapshot và actual implementation

Cached ref `origin/feature/g4-b-two-step-fetching` tại `eaf259781062a8ef1be1ce08cf1f7f027bb6e677`, chưa ancestor main. `OrderRepository.findPageIds` query scoped ID page `createdAt DESC,id DESC`; `findWithItemsByIdIn` distinct left-fetch items không Pageable; count riêng. `OrderService.list` gọi IDs→fetch→`assemblePageContent` kiểm duplicate/missing/unexpected IDs→DTO→count; empty page bỏ fetch. Đây là code quan sát được ở branch, không existing main methods.

`OrderQueryCountIntegrationTest` tồn tại **trên branch**, methods `pageIdQueryAppliesScopeFiltersStableOrderAndNoImplicitCount`, `bulkFetchReturnsDistinctRootsIncludingZeroItemOrderWithoutLazySelects`, `listContractPreservesScopedFiltersStablePagesAndTotals`, `listContractPreservesZeroAndMultiItemOrderDtos`, parameterized `orderListMustUseAtMostFourSelects(int size)`. Test-only Hibernate statistics và StatementInspector SqlCapture; fixture50 orders với items, zero/multi-item additions. Branch tracker ghi local gate counts, chưa raw reports độc lập để xác nhận runtime.

## Finding B-R01 — High, cần sửa trước merge

OBSERVED: branch `OrderService.java` import `org.springframework.data.domain.PageRequest` và `list` gọi `PageRequest.of(page,size)`. Existing [ArchitectureTest.businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries](../../../src/test/java/org/example/ArchitectureTest.java) cấm service depend `org.springframework.data..`. Đây là mâu thuẫn source trực tiếp với P1-05; chưa chạy ArchUnit nên không fabricate failed runtime result.

Đề xuất Huy giữ Pageable-based query trong repository, thêm domain-neutral repository wrapper nhận page/size primitive như existing `findPage`, tạo PageRequest bên repository. Service gọi wrapper, xóa Spring Data import. Không đổi two-step query shape, filters, transaction, DTO hoặc nới ArchUnit rule. Test requirement: ArchUnit hiện hữu pass, list unit/query-count/page tests pass và captured count giữ budget. Không sửa A-owned mutation methods hoặc repository locking method. Không tự đổi approved ADR002; wrapper là cách giữ boundary existing, reviewer kiểm scope/signature.

## Review từng task

| Task | Acceptance phải đối chiếu | Reviewer action / hiện trạng |
|---|---|---|
| G4-B-01 | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-02 | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-03 | Zero-item Order còn tồn tại; không lazy item query/order | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-04 | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-05 | Không duplicate/missing; item/root order, total, fields và scopes đúng | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-06 | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | Code/test trên cached branch; yêu cầu raw evidence đúng SHA, xử lý B-R01. |
| G4-B-07 | Blocking findings resolved; approval recorded without editing A-owned methods | Chờ A gate/merge; review thật, rebase giữ A, rerun impacted A+B trước merge. |
| G4-B-08 | A locks preserved; A+B targeted/impacted regression pass; no scope drift | Chờ A gate/merge; review thật, rebase giữ A, rerun impacted A+B trước merge. |
| G4-B-09 | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | Chờ A gate/merge; review thật, rebase giữ A, rerun impacted A+B trước merge. |

## Checklist kỹ thuật và integration

- [ ] ID query paginate duy nhất; fetch left join không Pageable/limit;0-item Order không mất.
- [ ] Nonempty3 applicationSELECT,captured≤4,size1/5/20/50 có items; empty2 appSELECT,không hidden count.
- [ ] SQL capture không per-order `order_id=?`; clear caches/statistics đúng ngay trước call, không để seed/query leak vào count.
- [ ] Tie ordering, page boundary, filters, customer owner/employee queue,count/DTO/items orderASC và zero/multi-item snapshot đúng.
- [ ] Missing/duplicate/unexpected IDs fail rõ ràng; không silent partial page; same read-only transaction/snapshot/default isolation.
- [ ] B-R01 được fix bởi owner, ArchUnit không bị nới; architecture/query/page reports cùng SHA.
- [ ] Sau A merge, B rebase giữ Cart/Food/Order locks, hints, mutation tests; rerun targeted A+B và impacted regression.
- [ ] Hoàng review PR B thật; B merge sau A, trước C; merge SHA có record. Không ký approval từ local gate prose.

Read-only review commands:

```bash
git diff main...origin/feature/g4-b-two-step-fetching -- src/main/java/org/example/service/OrderService.java src/main/java/org/example/repository/OrderRepository.java
git show origin/feature/g4-b-two-step-fetching:src/test/java/org/example/OrderQueryCountIntegrationTest.java
```

Official W1 latency/query digest/DB/resources acceptance vẫn thuộc G6; bounded query source không tự chứng minh latency improvement.

## Reviewer closure

- [ ] Findings được owner xử lý và raw reports/evidence cùng head SHA đã kiểm.
- [ ] Gate sau rebase/integration đủ, không giảm acceptance hoặc đổi ownership.
- [ ] Chỉ ghi sign-off khi reviewer thực sự approve; đợt docs chưa approve.

## Hardening 01/12 — independently verified finding và handoff

**B-R01 VERIFIED runtime**,không chỉ potential static conflict: PF17-B sourceeaf259781062a8ef1be1ce08cf1f7f027bb6e677 chạy26 tests,1 failure ArchUnit/0 errors/0 skips. `ArchitectureTest.businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries` nêu `OrderService.list` gọi `PageRequest.of` tại line88. Service13/13 và MySQL query/page8/8 pass;không kết luận pagination hỏng hoặc toànbranchPASS. PF21-B01 tại5323603 có8 invocations/3expectedfailures sizes5/20/50,baselinecountN+2appSELECT;size1desired≤4 pass là đúng,không épRED cho mọi size.

Recommended owner fix giữ nguyên: repository wrapper nhận primitive page/size tạo PageRequest trong repository,service không import/call Spring Data. Query shape/ordering/filter/snapshot/count không đổi;không nới ArchUnit hay refactor A-owned methods. Huy sửa trên B branch;Hoàng chỉ review. Acceptance patch: ArchUnit allpass,OrderService tests,query/page sizes1/5/20/50+empty/zero/multi-item/ties/owner/filter/snapshot pass,same source/head andraw SQL≤4;afterA rebase phải giữ locks và rerun impactedA+B.

Raw logs/XML/sourcearchivehash và exact commandtimestamps ở [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Existing prose localgate không còn là nguồn duy nhất,nhưng officialTODO/merge prerequisites không đổi. Reviewer sign-off vẫn PENDING;B integration NO-GO khi B-R01 chưafix hoặc A chưamerge. Không tạo PR/rebase/merge trong hardening.

</details>
