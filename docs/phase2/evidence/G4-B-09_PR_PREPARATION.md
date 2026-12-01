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

### Review checklist and remaining conditions

- [ ] Push the rebased branch only when explicitly authorized; because history was rebased, use the repository's approved safe push procedure.
- [ ] Confirm PR diff/base uses `main` at or after `c63ece3` and PR head matches the published rebased commit.
- [ ] Obtain CI success on the published PR head.
- [ ] Obtain an actual reviewer review/approval for G4-B-09; the PR #6 exception does not waive this requirement.
- [ ] Resolve any new technical blocker without changing ADR-002 or G4-C/G4-D scope.
- [ ] After merge, record the G4-B PR number, merge SHA and final CI/review evidence in the Task Tracker.

### Explicit non-claims

- The recorded PR #6 workflow exception is not a GitHub approval and does not create one.
- These integration tests are not an official AFTER benchmark claim.
- No push, PR creation, approval or merge was performed while preparing this text.
