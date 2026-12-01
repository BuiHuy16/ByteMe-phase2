# Phân tích race và invariants

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-01, G4-A-04, G4-A-05, G5-03. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Hiện trạng và nguyên nhân

[OrderService.create](../../../src/main/java/org/example/service/OrderService.java) lấy cart map không lock rồi gọi `FoodService.reserveStock` từng entry. [FoodService](../../../src/main/java/org/example/service/FoodService.java) đọc bằng `findById`, kiểm rồi set stock; admin update gán stock tuyệt đối. `@Transactional` đảm bảo atomicity khi rollback, không ngăn hai transaction đọc cùng state. [CartService.getItemsForCheckout](../../../src/main/java/org/example/service/CartService.java) đọc items trước serialization point. `cancel/updateStatus` đọc Order không khóa nên transition/release có nguy cơ stale state. Không có `@Version` trong entity hoặc locking query trên main.

| Invariant | Công thức/điều kiện | Ví dụ failure cần bắt |
|---|---|---|
| C1 same Food / khác cart | Không admin/cancel trong round: `stock_final = stock_initial − SUM(quantity của committed new orders)`; stock ≥0; sum ≤initial; failed checkout giữ cart | Stock 10, hai cart ×7; 201+201, sum14, final3 là fail dù stock không âm |
| C2 same Cart | New order count ≤1; stock giảm đúng quantity của order commit; winner cart rỗng; loser rollback không ảnh hưởng winner | Hai snapshot cùng cart, stale item delete thành 500 hoặc duplicate order |
| C4 admin absolute set | Khi cả admin và checkout success: final thuộc tập hai thứ tự tuần tự; không dùng conservation C1 cho admin absolute write | Initial10, set20, buy3: final17 hoặc20; final7 là lost admin update |
| Rollback | Không header/item commit, stock và cart bằng trước call nếu failure; exception qua transaction proxy | Food thứ hai fail sau reserve thứ nhất; clear cart fail sau save |
| Order transition | Mỗi state change hợp lệ trên state đã khóa; cancel release đúng một lần | Hai cancellation cùng đọc PENDING rồi release hai lần |

## Bằng chứng đã có

[BEFORE G2.3](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md) ghi C1 6/15, C4 12/15; C2 invariant 0 violation nhưng 2 round 500. [Intel BEFORE](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md) ghi C1 0/45, C4 37/45, C2 0 data violation và 1 server-error round/45. Đây là kết quả lịch sử, không test run của đợt docs và không phủ định C1 đã tái hiện ở protocol khác.

## Phạm vi và giới hạn kết luận

A bảo vệ checkout, admin update/delete, cancel/confirm/status. Không tuyên bố giải quyết concurrent Cart CRUD vs checkout, first-cart C5, idempotency key, distributed coordination. C3 historical đúng data chỉ là observation trong rounds đã chạy. Chi tiết test ở [spec](05_CONCURRENCY_TEST_SPECIFICATION.md); không dùng số request overlap để khẳng định DB transaction overlap.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — readiness và evidence mới

Main source không đổi so với snapshot30/11; [preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) ghi baseline thực tế, không là AFTER acceptance. G4-A-01 có harness blueprint không production hook; classification Expected RED / Unexpected PASS / harness / infrastructure / missing overlap nằm trong [test spec](05_CONCURRENCY_TEST_SPECIFICATION.md). Không ép tests fail hoặc dùng compile failure làm race evidence.

GO/NO-GO theo [per-task gate](../05_IMPLEMENTATION_READINESS_GATE.md), approval pending ở [decision register](../06_OPEN_DECISION_REGISTER.md). Reviewer cần test-only isolation, exact transaction timeline, approved no-wait budget, actual outer rollback, source/Surefire provenance; không đồng nhất baseline90 pass với correctness sau implementation.
