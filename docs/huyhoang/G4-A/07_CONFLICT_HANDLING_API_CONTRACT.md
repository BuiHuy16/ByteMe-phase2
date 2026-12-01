# Conflict handling và API contract

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-07; G4-A-03/G4-A-08. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Existing contract quan sát được

[GlobalErrors.lockConflict](../../../src/main/java/org/example/common/GlobalErrors.java) bắt PessimisticLockingFailureException, trả409 CONCURRENT_UPDATE qua helper `error` đặt no-store. [OrderWebTest.lockConflictsAre409RetryableInsteadOf500](../../../src/test/java/org/example/OrderWebTest.java) đã có, là mock handler regression. Tên “Retryable” không tạo contract tự retry.

[OpenAPI](../../../src/main/resources/static/openapi.yaml) đã nhắc CONCURRENT_UPDATE ở description và reusable conflict; không giả định toàn bộ spec thiếu. Khi implementation xong, inspect cụ thể checkout, admin update/delete, cancel/confirm/status response409 và reusable error headers; chỉ bổ sung chỗ thiếu trong A ownership, không đổi success schema.

| Condition | Status/code | Rollback/client semantics |
|---|---|---|
| No-wait/typed pessimistic deadlock | 409 CONCURRENT_UPDATE | Rollback; client đọc state rồi quyết định request mới, không automatic server retry |
| Lock được nhưng thiếu stock | 409 INSUFFICIENT_STOCK | Business rejection, không đổi nhãn conflict |
| Food inactive | 409 FOOD_UNAVAILABLE | Giữ code/message hiện tại |
| Food missing | 404 FOOD_NOT_FOUND | Không gộp lock failure thành not-found |
| Request sau winner commit thấy cart rỗng | 400 EMPTY_CART | Không gán CONCURRENT_UPDATE |
| Order state transition không hợp lệ | 409 INVALID_ORDER_TRANSITION | Giữ semantics hiện tại |
| Unexpected lỗi không phải contention được chứng minh | Existing generic500 | Điều tra; không bắt mọi RuntimeException thành409 |

## Assertions

ApiError giữ status/code/message/path/fieldErrors shape; không trả SQL/vendor/Hibernate message. Error có Cache-Control no-store; không thêm Retry-After. Success creation vẫn201/Location, food update/status200, soft delete204. No automatic retry bởi service, repository hoặc advice; đếm invocation/transaction để phát hiện retry ẩn. Log exception để điều tra phải redact token/credentials.

## Giới hạn thay đổi

Chỉ mở rộng typed exception set nếu MySQL proof cho thấy lỗi no-wait/deadlock hợp lệ chưa được map. Không ánh xạ stale object failure đại trà để che same-cart race; phải khóa Cart và chứng minh final data. HTTP409 tồn tại từ baseline không có nghĩa A đã IMPLEMENTED/VERIFIED.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — exception timing và mapping assertions

Verify error ở ba thời điểm: repository query throw, flush/saveChanges throw, transaction commit throw sau method body return. HTTP caller phải nhận error sau rollback; test gọi proxied service và MockMvc/web boundary, không direct target bypass proxy. Capture actual type/cause chain before considering exception-set expansion. Database/business exception FOOD_UNAVAILABLE/INSUFFICIENT_STOCK/EMPTY_CART/INVALID_ORDER_TRANSITION giữ đúng code, không bị blanket concurrent handler nuốt.

Existing mocked `OrderWebTest.lockConflictsAre409RetryableInsteadOf500` là baseline mapping regression đã được chạy trong PF14 khi report pass; chưa proof generated locking SQL hoặc MySQL error3572→Spring exception. No-store/error shape/absence of vendor detail và absence of Retry-After phải assert. Count entry/query calls để phát hiện retry ẩn. Transaction rollback DB assertions cần riêng ngoài response code.

Recovery: giữ failed report/source, restore disposable fixtures sau workers quiescent, rerun only khi có fix/diagnosis rõ; không rollback approved architecture hoặc sửa production code trong preflight hardening.
