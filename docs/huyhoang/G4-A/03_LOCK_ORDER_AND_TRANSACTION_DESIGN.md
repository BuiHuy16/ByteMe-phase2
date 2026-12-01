# Lock graph và transaction design

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-04, G4-A-05, G4-A-06. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Lock graph bắt buộc

| Entry | Outer transaction | Thứ tự acquisition | Sau validation |
|---|---|---|---|
| OrderService.create | @Transactional REQUIRED, DEFAULT | Cart → Food IDs ASC | Reserve, snapshot, save order, clear cart, DTO, commit |
| FoodService.updateFood/deleteFood | @Transactional REQUIRED, DEFAULT | Food | Gán field hoặc INACTIVE |
| OrderService.cancel | @Transactional REQUIRED, DEFAULT | Order → Food IDs ASC | Owner/state checks; release once; timestamps/state |
| OrderService.confirm/updateStatus | @Transactional REQUIRED, DEFAULT | Order; nếu cancel thì Food ASC | State checks trên locked order |

Helpers tham gia caller transaction; không REQUIRES_NEW hay catch exception để commit. `confirm` gọi `updateStatus` nội bộ nhưng outer confirm vẫn có transaction qua proxy. Giữ Isolation.DEFAULT / MySQL REPEATABLE READ và kiểm resolved runtime, không nâng SERIALIZABLE. Tránh load managed Food/Order stale trước locking query; integration phải xác nhận values sau lock là current state. DTO hoàn tất trong transaction.

```mermaid
flowchart LR
    Cart["Cart lock"] --> Food["Food IDs ASC"]
    Order["Order lock"] --> Food
    Admin["Admin update/delete"] --> Food
    Food --> End["Mutate → commit hoặc rollback"]
```

Không path Food→Cart/Order trong scope. FK checks/flush vẫn có implicit locks; graph có trật tự giảm rủi ro nhưng không hứa tuyệt đối không deadlock. Typed deadlock rollback → conflict.

## Sequence checkout cạnh tranh — PLANNED

```mermaid
sequenceDiagram
    participant T1 as Checkout T1
    participant DB as MySQL
    participant T2 as Checkout T2
    T1->>DB: BEGIN + lock Cart
    T1->>DB: Read items, lock Foods ASC NOWAIT
    T2->>DB: BEGIN + lock same Cart NOWAIT
    DB-->>T2: Typed lock failure
    T2->>DB: ROLLBACK
    T1->>DB: Validate all, reserve, save Order, clear Cart
    T1->>DB: COMMIT
    Note over T1,T2: T2 returns 409, request arriving after commit sees EMPTY_CART
```

## Admin versus checkout

Nếu checkout giữ Food, admin contender conflict trước khi set20. Nếu admin commit20 trước checkout lock, checkout current read20 rồi trừ3 =17. Nếu checkout commit7 trước admin lock, admin set20 =20. Nếu một request conflict, tính expected final state theo transaction đã commit; không buộc {17,20} khi admin rollback.

## Verification

Review lock entry trước mọi read dùng cho quyết định mutation; unit call-order chỉ hỗ trợ design, không chứng minh DB locking. MySQL reversed multi-Food carts phải giữ order items gốc nhưng lock Food ASC; concurrent cancel/status phải release một lần, loser 409 CONCURRENT_UPDATE khi lock contested hoặc INVALID_ORDER_TRANSITION sau state đổi. Rollback assertions dùng fresh transaction sau workers hoàn tất.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — proxy, persistence context, flush và commit

| Existing file/method | OBSERVED / risk (chưa mặc định là bug) | Required change / test / acceptance |
|---|---|---|
|OrderService.confirm→updateStatus |Self-invocation không đi lại qua proxy nhưng confirm đã có outer @Transactional; không kết luận transaction mất |Gọi proxied confirm từ worker; test A-TX assert active transaction tại first repository call, same connection cho mutation; không thêm REQUIRES_NEW |
|CartService.getItemsForCheckout hiện readOnly=true |Khi gọi từ create REQUIRED tham gia write transaction; readOnly helper không tự commit/release lock |Method locked mới phải dùng write-capable transactional boundary khi gọi độc lập; invariant lock sống tới create commit/rollback, không claim direct `new Service()` có transaction |
|FoodService.updateFood/deleteFood; OrderService.cancel/updateStatus |Hiện load ordinary findById; khóa sau khi đã quyết định từ stale state là sai design |Lock lookup đầu tiên trước decision/mutation; owner/state validation sau Order lock; A-ADMIN/A-ORDER verify outcomes |
|Food/Cart/Order managed entity |JPA identity map có thể trả object đã load; locking SQL current read không bảo đảm tự refresh mọi stale managed attribute |Entry path không preload entity trước locking lookup; instrument repository reads và test fresh-context path. Nếu actual path có preload, owner đề xuất repository-local refresh/lookup phù hợp và review; không clear EntityManager toàn cục hoặc đưa JPA vào service |
|OrderRepository.save + CartRepository.saveChanges |IDENTITY insert/flush/transaction commit có thể phát exception sau helper return |Runtime HTTP assertion phải bao cả outer transaction proxy/commit; A-RB2 checks header/items/stock/cart từ fresh connection; không chỉ assert repository call throws |
|GlobalErrors.lockConflict |Existing typed handler chỉ được gọi sau exception ra khỏi transaction proxy |Không catch/suppress để return success; verify unchecked typed exception→rollback→409/no-store; unit mock mapper không thay actual JDBC/Hibernate/Spring chain |

Test-only observer phải kiểm `TransactionSynchronizationManager.isActualTransactionActive()` và ghi `CONNECTION_ID()` qua transaction-bound connection, không mở connection mới rồi gán nhầm identity cho worker. Capture rollback/commit completion bằng test-only transaction synchronization callbacks; dùng completion events, không timestamp trước method return làm commit proof. Transaction timeout/future deadline dùng để bảo vệ harness, không là approved lock wait budget.

NO_WAIT error ở MySQL có thể chỉ kết thúc statement; application cần exception propagate qua transactional boundary để toàn transaction rollback. A-NW rollback test mutate fixture-marker khác row bị khóa trước conflict trong T2, assert marker trở lại ban đầu sau rollback. JDBC capability check có rollback thủ công chỉ chứng minh DB primitive, không chứng minh Spring rollback. Không thêm automatic retry, checked-exception swallowing hoặc generic RuntimeException→409 handler.
