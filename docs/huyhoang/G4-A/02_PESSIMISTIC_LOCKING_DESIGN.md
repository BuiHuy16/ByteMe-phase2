# Thiết kế pessimistic locking

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-02, G4-A-03, G4-A-04, G4-A-05. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Design đã duyệt, chưa implement trên main

Repository giữ JPA concern; service không import `LockModeType`, `EntityManager`, JPA query hints hoặc gọi JpaRepository-specific flush. Giữ architecture gate hiện có; `CartRepository.saveChanges` tiếp tục encapsulate flush.

| File | Hiện tại | PLANNED contract |
|---|---|---|
| [CartRepository](../../../src/main/java/org/example/repository/CartRepository.java) | findByUserId không lock | `findByUserIdForUpdate(Long)` Optional Cart, PESSIMISTIC_WRITE, hint 0 |
| [FoodRepository](../../../src/main/java/org/example/repository/FoodRepository.java) | read/search/exists | `findAllByIdForUpdate(Collection<Long>)` lock distinct IDs, query ORDER BY id ASC |
| [OrderRepository](../../../src/main/java/org/example/repository/OrderRepository.java) | search/findPage/count | `findByIdForUpdate(Long)` Optional Order; không thay B-owned FILTER/list queries |

Snippet dưới là PLANNED trong repository, không phải code đã tồn tại:

```java
@Lock(LockModeType.PESSIMISTIC_WRITE)
@QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "0"))
```

Không dùng skip-locked: missing Food và lock conflict là hai tình trạng khác nhau. Nếu dùng batch Food lookup cho admin single ID, phải xác định not-found giống hiện tại. Query order và generated SQL cần được inspect trên MySQL; order danh sách input đơn thuần không chứng minh DB lấy lock theo ASC.

## Locked snapshot và batch mutation

`getItemsForCheckoutLocked` là tên PLANNED thay cho `CartService.getItemsForCheckout`: khóa Cart trước lazy items, copy LinkedHashMap sau lock, không release sớm. Cart absent/empty giữ `400 EMPTY_CART` tại create.

`reserveStocks`/`releaseStocks` là method PLANNED theo plan A, không có trên main. Nhận map foodId→quantity, distinct/sort IDs trước query; validate missing IDs deterministic, active (reservation), stock và quantities toàn bộ trước mutation. Return snapshot keyed ID cho checkout. Dựng OrderItem theo cart order gốc, không theo Food lock order. Release cho inactive Food vẫn hợp lệ; group quantity bằng overflow-safe addition, không mutate lặp một Food.

## Acceptance và rủi ro

Runtime chứng minh hint 0 trên Cart/Food/Order, all-before-mutate, sort và error codes. Không `@Version`, migration, global timeout, `SERIALIZABLE`, native SQL fallback, partial per-Food transaction hay auto-retry. Nếu no-wait không đúng thì [ADR review gate](06_MYSQL_NO_WAIT_VERIFICATION.md), không tiếp tục dựa vào annotation tĩnh.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — signatures, contracts và framework boundary

Các signatures dưới là **PROPOSED theo approved plan**, chưa tồn tại trên main; không được gọi chúng trong A-01 theo cách làm test không compile. DTO/entity giữ nguyên.

| Owner/file | Proposed signature | Input/output/error contract |
|---|---|---|
|A / CartRepository |`Optional<Cart> findByUserIdForUpdate(Long userId)` |JPQL by userId; PESSIMISTIC_WRITE/hint0; absent Optional.empty, lock conflict không biến thành absent |
|A / FoodRepository |`List<Food> findAllByIdForUpdate(Collection<Long> ids)` |Distinct bounded IDs đã chuẩn hóa; query ORDER BY primary key ASC; không Pageable/skipLocked; thiếu row để service map FOOD_NOT_FOUND |
|A / OrderRepository |`Optional<Order> findByIdForUpdate(Long orderId)` |Chỉ lock lookup mutation; FILTER/page/count/fetch của B giữ nguyên |
|A / CartService |`Map<Long,Integer> getItemsForCheckoutLocked(long userId)` |Cart lock trước đọc items; LinkedHashMap snapshot cùng transaction; absent/empty map cho EMPTY_CART tại create |
|A / FoodService |`Map<Long,FoodDto> reserveStocks(Map<Long,Integer> quantities)` |Lock sorted IDs một lượt; validate toàn bộ rồi decrement; immutable snapshot keyed IDs, không đổi cart item order |
|A / FoodService |`void releaseStocks(Map<Long,Integer> quantities)` |Group/sort trước call, validate missing/quantity/overflow trước tăng; inactive Food vẫn release; không commit từng Food |

Batch helper rỗng phải short-circuit không phát query `IN ()`; checkout empty đã bị EMPTY_CART chặn. Qty dương phải được xác minh theo existing request/fixture invariant; overflow nhóm quantity dùng Math.addExact hoặc bounded invariant, không silent wrap. Nếu gặp invalid internal quantity mà approved plan chưa quy định API code, không tự tạo public business code: giữ existing validation semantics và ghi invariant failure cho reviewer.

Service chỉ gọi repository contract/DTO/domain data; JPA LockModeType/QueryHint/EntityManager/flush không import vào service. Không dùng việc thêm sorted list ở Java để khẳng định physical lock order: review SQL ORDER BY và plan PK range/current-read trên MySQL. Nếu query plan dùng filesort hay thứ tự acquisition không đủ chứng cứ, ghi INCONCLUSIVE và review cách đáp ứng ADR-001; không tự native SQL/FORCE INDEX/schema change.

Tests: A-SIG kiểm method/result shape, A-ASC query/input ordering và reversed carts, A-VALIDATE kiểm tất cả entity chưa mutate trước khi validation cuối fail. A-RB DB rollback không thay A-VALIDATE managed-state observation. GO A-02 chỉ sau A-01 acceptance; A-04/A-05 chỉ sau A-02/A-03 và approved elapsed budget.
