# G4-B-09 pull request preparation

## Proposed title

`perf(data-access): implement ADR-002 two-step order fetching [G4-B-09]`

## Proposed PR body

### Summary

Implements ADR-002 for order-list queries using two-step fetching:

1. Page only scoped/sorted Order IDs by `createdAt DESC, id DESC`.
2. Bulk-fetch the selected Orders and items without paginating a collection fetch join.
3. Validate and restore ID-page order, map DTOs and count within the existing read-only service transaction.

This branch was rebased after G4-A/PR #6 merged into `main` at `c63ece3`. Rebased head: `ce68896154d41a3961c68760232c3b26612623d9`.

### Architecture and scope

- Preserves ADR-001 locking methods, mutation transaction boundaries, lock ordering and HTTP `409 CONCURRENT_UPDATE` semantics.
- Changes only the G4-B-owned Order list query/service path and its tests, plus coordination/tracker evidence already associated with the workstream.
- Does not implement or modify G4-C/G4-D behavior.
- Does not add schema/index changes, global Hibernate tuning, batch-size configuration, projection DTOs or production statistics.

### B-R01 resolution

B-R01 is resolved: Spring Data pagination construction remains inside `OrderRepository` through the `findPageIds(..., page, size)` repository wrapper. `OrderService.list` passes primitive pagination values and does not import or construct `PageRequest`, preserving the repository/service boundary agreed for ADR-002.

### Rebase and integration evidence

- Base integration commit: `c63ece37afc96606c3d6fd536b6aee68b424eeec` (PR #6/G4-A merge).
- Rebased G4-B head: `ce68896154d41a3961c68760232c3b26612623d9`.
- Rebase applied all seven B commits without a content conflict.
- `git range-diff` preserved six patches exactly; the only contextual delta retains A's `findByIdForUpdate` test setup beside B's list-test changes.
- A+B targeted integration gate: **135/135 passed**, 0 failures/errors/skips.
- Full Maven verification: **175/175 passed**, 0 failures/errors/skips; application JAR produced.
- Architecture boundaries: `ArchitectureTest` **5/5 passed**.
- MySQL no-wait/409 proof: `RepositoryNowaitIntegrationTest` **4/4 passed**.
- Concurrency suite: `OrderConcurrencyIntegrationTest` **61/61 passed**, including C1/C2/C4, rollback, reversed multi-food ordering and concurrent transition coverage.

### ADR-002 acceptance evidence

| Page size | Application SELECT | Captured statements | Collection fetches |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 |
| 5 | 3 | 3 | 0 |
| 20 | 3 | 3 | 0 |
| 50 | 3 | 3 | 0 |

`OrderQueryCountIntegrationTest` passed 8/8 and confirmed constant query count, no per-order item SELECT, deterministic pagination, filter/ownership scope, zero/multi-item DTO behavior and page totals.

Detailed evidence: [`docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`](G4-B-08_REBASE_INTEGRATION.md).

### Completion record — 02/12/2026

- Project owner xác nhận trực tiếp Hoàng đã review và approve PR #7. Xác nhận này được chấp nhận làm decision basis cho G4-B-09; không yêu cầu thêm GitHub review metadata.
- Hai check `CI / build` của PR #7 đều kết thúc với `SUCCESS`.
- PR #7 được `huyhoang021105` merge vào `main` lúc `2026-12-02T09:22:15Z` (`16:22:15` UTC+07).
- Merge SHA: `553e9fc35c6509f7980d8749931a00402bbc375b`.
- Query/pagination/API gates vẫn theo evidence G4-B-08: targeted 135/135, Maven verify 175/175, query count 8/8 với 3 SELECT cho page size 1/5/20/50.

G4-B-09 đáp ứng acceptance criteria và chuyển `DONE`.

### Explicit non-claims

- Xác nhận trực tiếp của project owner là decision basis, không được mô tả thành GitHub review metadata.
- Các integration tests này không phải official AFTER benchmark claim.
