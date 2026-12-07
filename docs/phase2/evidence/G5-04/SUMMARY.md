# G5-04 — Query/pagination verification

- Thời điểm: 04/12/2026 (UTC+07).
- Source SHA khi chạy: `e330be6a1aee43aa60df0ad6696b89a93e164ec2` (`test/huy-g5`). Integrated `main` base: `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`; không có thay đổi `src/main` giữa hai SHA.
- Command duy nhất: `mvn --batch-mode --no-transfer-progress -Dtest=OrderQueryCountIntegrationTest test`.
- MySQL Testcontainers `8.4`; không chạy G5-02 hoặc full suite.
- Evidence: [result.json](result.json), [targeted-run-summary.log](targeted-run-summary.log), [Surefire report](surefire-report.txt).

## Kết quả

`OrderQueryCountIntegrationTest`: **8/8 PASS**, 0 failure, 0 error, 0 skipped; `BUILD SUCCESS`.

| Page size | Application SELECT | Captured statements | Collection fetches | Budget ≤4 |
|---:|---:|---:|---:|---|
| 1 | 3 | 3 | 0 | PASS |
| 5 | 3 | 3 | 0 | PASS |
| 20 | 3 | 3 | 0 | PASS |
| 50 | 3 | 3 | 0 | PASS |

Các assertion của harness xác nhận page ID có owner scope, status/type filter, `createdAt DESC, id DESC`, không có implicit count; các trang 0/1/2/3 có total và boundaries đúng, không duplicate/missing Order; employee queue và customer ownership đúng. Bulk fetch giữ Order không có item, de-duplicate root, DTO/item order và zero/multi-item contract. SQL capture xác nhận một ID-page SELECT, một joined Orders/items SELECT và một explicit count SELECT; không có per-order item SELECT hoặc collection fetch.

MySQL và Ryuk Testcontainers của run đã tự dọn sau JVM exit; hai container ID trong log không còn trong `docker ps -a`. Không phát hiện query/pagination/ownership regression hay blocker kỹ thuật trong phạm vi G5-04.

Acceptance kỹ thuật đạt. Tracker giữ `IN_PROGRESS` vì evidence còn local và chưa commit/push/review theo `GIT_WORKFLOW.md` và yêu cầu hiện tại.
