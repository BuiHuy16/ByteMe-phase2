# G5 handoff for Bùi Công Huy

06/12/2026 · Prepared by documentation work for Nguyễn Văn Huy Hoàng · **PENDING_EXECUTION / PENDING_REVIEW**. This packet supports review without reading every earlier G4 document. No signature/approval is supplied by the agent.

## What is current

Observed live main `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`, tree `c33a9504268817c0a98f2fae94a77cd876bdc236`; A/B/C/D merges verified as ancestors. PR9 D merge213db40; PR10 acceptance reconciliation2e1d54b. Latest tracker records all G4 tasks/milestones DONE, including Huy's OD01<1000ms/>3000ms and staged A03 proof disposition. GitHub PR9 reviews is empty; official record uses actual direct reviewer decision, not a fabricated GitHub event. Local root main553e9fc is stale and dirty; it is not the execution source. Source/test/config identity must be revalidated against live main at execution.

## Task contracts and plan

| Task | Hoàng delivers; Huy reviews |
|---|---|
| G5-01 | Full suite on clean integrated main; expected tests including architecture/authorization pass; all failures classified, no rerun-until-green; raw XML/log/exit and inventory reconciliation |
| G5-03 | ≥45 genuine overlapping C1;0 oversell/lost update/targeted unexpected5xx; required C2/C4/order transitions/rollback/final DB/NOWAIT; all per-round attempts/proof retained |
| G5-06 | Rolling verified-blocker reproducer/scoped fix/focused+impacted/full retest as required; no unresolved P0 or failed mandatory gate; actual NO_FIX_NEEDED only after actual evidence |

Official dependencies for each are four G4 merges; recommended execution is full verify → audit same-run campaign/C2/C4/NOWAIT → rolling defect closure. G5-06 starts on first verified finding, not after every verification task. Huy concurrently owns G5-02 black-box,04 query verification,05 Docker/contract; all six gates precede Huy's07 freeze. Three Hoàng tasks do not authorize whole-G5 acceptance or freeze.

[Full regression procedure](01_FULL_REGRESSION_PLAN.md) uses wrapper3.9.11/Java21, MySQL8.4 Testcontainers, full `verify` without selector/skips. Static current inventory21 classes/140 methods/275 invocations; reconcile actual results, do not assume275 is fixed. Coverage includes architecture7, D82 (72 role cases plus boundary/invalid/isolation/infra), Auth8, concurrency61, NOWAIT4 and query8, all subsets of total. [06 complete method inventory/RTM](06_TEST_INVENTORY_AND_TRACEABILITY.md) maps26 acceptance/coverage rows to actual source/tests/evidence.

[Concurrency design](02_CONCURRENCY_VERIFICATION_PLAN.md): C1 stock10/two carts7→one201/one409, stock3/order1/winner empty/loser7; C2 one cart2→one commit/stock8/overlap409/sequential EMPTY_CART400; C4 stock10/admin20/checkout3→only serial/committed-actor states. Existing observer/latches bind real independent transactions/connections; no production hooks or mocked locks. @RepeatedTest45 already runs in full verify. Count only cases with real lock-holder/contender SQL/rollback-before-holder-commit evidence; keep every ineligible/infrastructure/harness/inconclusive/business failure.

## Evidence and decisions Huy needs

Use [05 schema/manifest/reproduction](05_EVIDENCE_COLLECTION_SPECIFICATION.md). New package must include current source trees/empty patch hash, config/test/protocol hashes, selected runtime/image/server/isolation, literal argv/UTC/exit, raw XML/log/SQL/DB/case JSON, XML↔round mapping, classification ledger, defects and checksum manifest. Raw G4/provisional labels are preserved and interpreted by sidecars referencing current decisions. Do not fill unavailable timestamps/transaction IDs with invented values.

Historical CP2 26, C193, CP45 275/D82 and A-only45 rounds are context only. Local CP45404/404 hashes match; remote tracked package omits two console logs. Do not reuse old campaign or add counts. Superseded B-R01/D-merge/OD01 blockers are not reopened; runtime proof on current integrated source still must be collected.

Current readiness NO_GO on active environment: default Java17, Docker socket denied, no fresh isolated execution preflight. Explicit existing JDK21 binary is available; source integration is complete. Reviewer scheduling and any Huy `test/huy-g5` run package are pending reconciliation. [04 readiness checklist](04_CODE_FREEZE_REVIEW_CHECKLIST.md) defines objective GO conditions. No newly missing architecture approval was inferred from the stale local docs.

B/C defects: Hoàng hands Huy exact failing source, minimal command, expected/actual/raw evidence, impacted ADR/invariant and scope; Huy retains implementation ownership. A/D fixes remain Hoàng's scope. Cross-owner edits require explicit agreement. Severity P0/P1 failures block relevant gates; operational P2/P3 classification cannot waive acceptance.

## Reviewer checklist and deliverables

- [ ] Actual selected source is integrated/clean, all four ancestors and runtime identities verified; no mixed candidate/main claims.
- [ ] Exact inventory and assertions match approved requirements; all mandatory XML and raw outputs present, checksums verified.
- [ ] Every counted C1 has correct fixture, distinct transaction-bound connections, genuine held-lock overlap, outcomes and fresh DB proof; eligible≥45, failure0, unexpected5xx0.
- [ ] C2/C4/state/cancel/batch/rollback and actual NOWAIT contracts are met; approved timer boundaries/staged scope preserved.
- [ ] Defects retain BEFORE/diff/RCA/AFTER and affected regression; B/C ownership respected; missing evidence unresolved honestly.
- [ ] NO_FIX_NEEDED, if proposed, links actual tested scope/source and full defect register, with Huy-owned outstanding gates disclosed.
- [ ] Review disposition actually recorded by Huy; no automatic acceptance/freeze. Huy's02/04/05 and Hoàng's review remain required for07.

Expected later deliverables: G5-01 run package/result, G5-03 campaign/round report, G5-06 defect/retest or no-fix recommendation, final applicable-source RTM, sealed manifests and actual reviewer decision. Next step is [Prompt A or master continuation](08_EXECUTION_PROMPTS.md), after resolving entry environment. No execution prompt was run in this session.
