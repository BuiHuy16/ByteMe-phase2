# G4-B-08 rebase and integration evidence

- **Executed:** 02/12/2026 (UTC+07)
- **Branch:** `feature/g4-b-two-step-fetching`
- **Scope:** ADR-001 + ADR-002 integration only; no G4-C/G4-D implementation change

## Provenance and rebase

- `origin/main` advanced from `b10fbe6` to PR #6 merge commit `c63ece37afc96606c3d6fd536b6aee68b424eeec`.
- PR #6 was merged from head `f81378c88a985f8fa85bb874228a2a6a6bc7c774` at `2026-12-01T16:54:48Z` (`23:54:48` UTC+07). Both recorded CI checks concluded `SUCCESS`.
- GitHub returned `reviews=[]`. Cross-review of G4-A was performed before merge at head `f81378c` and was not submitted to GitHub. Its `REQUEST CHANGES` conclusion concerned internal Git workflow, documentation scope and evidence packaging; the technical review found no clear correctness defect in the G4-A implementation.
- Local `main` was fast-forwarded to `c63ece3`. The B branch was rebased from old head `3b984e1` to `ce68896154d41a3961c68760232c3b26612623d9`.
- Rebase applied all seven B commits without a content conflict. `git range-diff` reports six patches identical and one expected context-only delta in `OrderServiceTest`: A's `findByIdForUpdate` setup remains beside B's list-test changes.
- `git merge-base --is-ancestor origin/main HEAD` passed. The post-rebase delta contains only the existing G4-B code/tests and its coordination/tracker documentation; no G4-C/G4-D implementation file was added or modified.
- Windows initially rejected PR #6's deeply nested evidence paths. Enabling repository-local `core.longpaths=true` allowed the fast-forward; this did not change application code or ADR scope.

## PR #6 workflow-exception decision

On 02/12/2026, the project group accepted a one-time internal Git Workflow exception for PR #6:

- Findings about workflow, documentation scope and evidence packaging are recorded but are not blockers for the already merged PR #6.
- The technical cross-review result is recorded as no clear correctness issue found; it is not represented as a GitHub approval.
- `reviews=[]` remains the authoritative GitHub review state. No approval, reviewer action or GitHub event is fabricated by this decision record.
- Merge commit `c63ece3`, successful PR CI and the A+B integration results below are the decision basis for closing G4-A-09, G4-B-07 and the G4-B-08 integration dependency. The exception applies to PR #6 only; it does not waive review/CI requirements for G4-B-09.

## A+B targeted integration gate

Command:

```text
mvn --batch-mode --no-transfer-progress "-Dtest=ArchitectureTest,RepositoryNowaitIntegrationTest,OrderConcurrencyIntegrationTest,FoodBatchStockTest,OrderMutationBatchTest,FoodServiceTest,OrderServiceTest,OrderIntegrationTest,OrderWebTest,OrderQueryCountIntegrationTest" test
```

Result: `BUILD SUCCESS`; **135 tests**, 0 failures, 0 errors, 0 skipped.

| Evidence | Result |
|---|---|
| ADR-001 concurrency/rollback/deadlock coverage | `OrderConcurrencyIntegrationTest` 61/61; `FoodBatchStockTest` 6/6; `OrderMutationBatchTest` 3/3 |
| MySQL no-wait and HTTP 409 | `RepositoryNowaitIntegrationTest` 4/4; Cart/Food/Order contenders produced `409 CONCURRENT_UPDATE` |
| Existing order API/transaction behavior | `OrderIntegrationTest` 14/14; `OrderWebTest` 10/10; `OrderServiceTest` 13/13; `FoodServiceTest` 11/11 |
| ADR-002 query/pagination contract | `OrderQueryCountIntegrationTest` 8/8 |
| Architecture boundaries | `ArchitectureTest` 5/5 |

The concurrency suite includes C1/C2/C4, rollback, reversed multi-food lock order and concurrent order-transition coverage. This is the deterministic/parameterized integration gate, not an official AFTER benchmark claim.

Query budget from the final Surefire report:

| Page size | Application SELECT | Captured statements | Collection fetches |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 |
| 5 | 3 | 3 | 0 |
| 20 | 3 | 3 | 0 |
| 50 | 3 | 3 | 0 |

## Full verification

Command: `mvn --batch-mode --no-transfer-progress verify`

Result: `BUILD SUCCESS`; **175 tests**, 0 failures, 0 errors, 0 skipped; repackaged `target/application.jar` produced. Testcontainers used MySQL `8.4.13`.

## Acceptance and handoff

- G4-B-08 technical acceptance is met locally: A locks and mutation tests are preserved, A+B targeted/impacted regression passes, query budget and architecture boundaries pass, and no G4-C/G4-D scope was introduced.
- With the recorded PR #6 exception/decision basis, G4-B-08 is `DONE` at `ce68896154d41a3961c68760232c3b26612623d9`.
- G4-B-09 preparation is `IN_PROGRESS`. Its remaining conditions are unchanged: publish the rebased branch when explicitly authorized, obtain CI on that exact PR head, receive actual reviewer approval, resolve any new technical findings, merge, then record the merge SHA. No push was performed.
