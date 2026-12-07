# Evidence collection, reproducibility and record templates

06/12/2026 · **Templates only — NOT_RUN**. [Source/preflight and execution](01_FULL_REGRESSION_PLAN.md), [campaign interpretation](02_CONCURRENCY_VERIFICATION_PLAN.md). Use existing `docs/huyhoang/Evidence` convention. Never overwrite historical packages or rewrite a manifest to conceal changed artifacts.

## Directory and identity contract

```text
docs/huyhoang/Evidence/g5-<UTC>-<unique>/
  source/                 # URL,branch,SHA,trees,status,patch,config/schema/seed/test hashes
  environment/            # selected toolchain,resolved deps,effective POM,Docker/image/MySQL,isolation/resources
  reports/                # argv,cwd,start/end UTC,exit,Maven log,raw Surefire/Failsafe XML and dumps
  raw/                    # untouched concurrency,NOWAIT,SQL/explain,D context/role records
  analysis/               # testcase inventory,raw-to-round mapping,round sidecars,SQL/DB assertions,summary
  defects/                # original reproduction,diff,focused/impacted/full retest links
  review/                 # recommendations,actual reviewer disposition or PENDING_REVIEW
  SHA256SUMS
```

Separate new attempt/cohort directories for each command/source correction; link a campaign-level index to all attempts. Do not reuse target/surefire-reports across invocations before copying it. Fresh source snapshots must record repository commit/tree/main/test identities and complete patch if any; official clean integrated source has empty patch whose SHA256 is recorded, not the word CLEAN masquerading as a hash. Dirty candidates have explicit patch identity and cannot silently satisfy clean-main gate.

Manifest/config identities include POM/wrapper/CI, application.yml/application-test.yml, schema.sql/seed.sql, generated protocol and test-source inventory hashes. Hash only safe configuration files; environment overrides are redacted and documented, not serialized wholesale. Do not store bearer/JWT values, private keys, DB passwords, Docker credentials or tokens in evidence. Existing historical request/response bodies are immutable; audit new outputs for secrets before publication without editing the originals in place. For sensitive raw evidence, retain in authorized restricted storage and provide sanitized derivatives plus explicit integrity/access disposition.

## Source and per-round schema

Use JSON sidecars or JSONL, with actual types/observations. This is an unfilled template, not fake raw data:

```json
{
  "record_type": "TEMPLATE",
  "status": "NOT_RUN",
  "campaign_id": "PENDING",
  "round_id": "PENDING",
  "attempt_id": "PENDING",
  "source_sha": "PENDING",
  "source_tree": "PENDING",
  "test_source_identity": "PENDING",
  "fixture_identity": "PENDING",
  "initial_stock": null,
  "requested_quantities": null,
  "transaction_ids": "NOT_AVAILABLE",
  "connection_ids": null,
  "holder_lock_acquired_elapsed_ns": null,
  "contender_start_elapsed_ns": null,
  "contender_completion_elapsed_ns": null,
  "holder_release_elapsed_ns": "NOT_AVAILABLE",
  "http_statuses": null,
  "error_codes": null,
  "final_stock": null,
  "final_order_count": null,
  "cart_state": null,
  "rollback_state": null,
  "overlap_classification": "NOT_ASSESSED",
  "invariant_assertions": null,
  "result": "NOT_RUN",
  "failure_reason": null,
  "raw_evidence_refs": [],
  "evidence_checksum": "PENDING",
  "unavailable_fields": {
    "transaction_ids": "Existing harness captures distinct transaction-bound connection IDs and completion callbacks, not database transaction IDs.",
    "holder_release_elapsed_ns": "No exact physical release event; use documented latch ordering and holder completion upper bound; do not invent precision."
  }
}
```

Every NOT_AVAILABLE value needs a reason, proof boundary and quality impact. Source/test/fixture/response/final-DB/essential overlap cannot simply be missing and still PASS. `contender_start` maps to the actual recorded transaction/SQL event boundary, not an invented HTTP timestamp; `contender_completion` maps to ROLLBACK callback when HTTP completion is not recorded. Add boundary fields and raw event indices. Holder TARGET_LOCK_HELD is after actual locking query; holder commit event bounds release. Event elapsed_ns is monotonic within a single scenario; run UTC timestamps are separate. Never replace NOT_AVAILABLE with zero. Sidecar evidence_checksum hashes the referenced raw case bytes; sidecar itself is covered by SHA256SUMS, avoiding self-hash circularity.

Old raw JSON may retain G4 task labels, EXPECTED_BASELINE_RED on a target failure, `application_nowait_acceptance=false`, provisional strings or missing-field fallback UNRECORDED. Preserve bytes. Sidecar records intended G5 task/source/decision basis and actual assertion interpretation; UNRECORDED identity must be repaired from verifiable external provenance or the result stays INCONCLUSIVE. A label is never enough to qualify a round; source/property/fixture/timeline/XML establish scope.

## Fresh database assertions

Use only the fixture's disposable container, after both workers complete; bind actual fixture IDs, do not paste '?' SQL into a shell. Preserve before/after JSON snapshots already emitted by harness, plus assertion results. Read through a fresh connection/transaction so no stale persistence context masks failures.

```sql
SELECT id,stock_quantity,status FROM foods WHERE id IN (?,?);
SELECT id,user_id,status FROM orders WHERE user_id IN (?,?);
SELECT oi.order_id,oi.food_id,oi.quantity,oi.food_name,oi.unit_price
FROM order_items oi JOIN orders o ON o.id=oi.order_id WHERE o.user_id IN (?,?);
SELECT c.user_id,ci.food_id,ci.quantity FROM carts c
LEFT JOIN cart_items ci ON ci.cart_id=c.id WHERE c.user_id IN (?,?);
SELECT oi.id FROM order_items oi LEFT JOIN orders o ON o.id=oi.order_id WHERE o.id IS NULL;
SELECT VERSION(),@@transaction_isolation,@@session.time_zone;
```

C1 final3/order1/quantity7/winner0/loser7; C2 final8/order1/quantity2/cart0 and later EMPTY_CART; C4 exact outcome table in02. Assert no partial header/item/cart/stock change on loser/rollback, correct snapshot/owner/status and no orphan rows. Rollback injection requires full before=after DB comparison; validate-all-before-mutate additionally checks managed unit objects (DB rollback alone cannot establish that discipline).

Existing harness does not emit every desired timestamp or server variable. Read available container metadata/records first; use a read-only command against only the owned live fixture if lifecycle permits. If a critical value cannot be observed, record NOT_AVAILABLE and impact, and open a scoped harness/evidence gap for later work rather than fabricate data or modify production. Image tag alone is not image digest; declared REPEATABLE READ is not a new runtime observation.

## XML reconciliation — future command

After preserving reports, this command emits actual counts/names and failure/skip details; compare to the source inventory in06. A parse failure or no reports is INCONCLUSIVE/FAILED, not empty PASS. Do not double-count copied reports from multiple attempts. Run from execution checkout with `$TASK_RUN` set:

```bash
python3 - "$TASK_RUN" <<'PYXML'
import json, pathlib, sys, xml.etree.ElementTree as E
root = pathlib.Path(sys.argv[1]); rows=[]
for kind in ('surefire-reports','failsafe-reports'):
    for path in sorted((root/'reports'/kind).glob('TEST-*.xml')):
        suite=E.parse(path).getroot()
        cases=[]
        for case in suite.findall('testcase'):
            cases.append({'class':case.get('classname'),'name':case.get('name'),
                'failure':case.find('failure') is not None,'error':case.find('error') is not None,
                'skipped':case.find('skipped') is not None})
        rows.append({'report':str(path.relative_to(root)), 'suite':suite.attrib,
                     'observed_testcases':len(cases),'cases':cases})
if not rows: raise SystemExit('No XML reports: no acceptance evidence')
(root/'analysis').mkdir(exist_ok=True)
with (root/'analysis'/'testcase-inventory.json').open('x') as out:
    json.dump(rows,out,indent=2)
print('suites',len(rows),'invocations',sum(r['observed_testcases'] for r in rows))
PYXML
```

Then reconcile counters, case outcomes and method/provider cardinality; independently map repeated case JSON to XML repetition IDs, validate one-to-one cardinality, fixture and complete overlap for all counted rounds. Store summary total_attempts/eligible_pass/eligible_fail/ineligible/infrastructure/harness/inconclusive and violation counters. This reconciliation requires inspecting actual data, not substituting historical275/45.

## Immutable manifest — future command

After raw collection, analysis and reviewer recommendation are complete, seal package. Never include SHA256SUMS in its own contents. Do not append reviewer decisions after sealing; use a new review supplement with manifest referring to sealed package hash.

```bash
python3 - "$TASK_RUN" <<'PYHASH'
import hashlib,pathlib,sys
root=pathlib.Path(sys.argv[1]).resolve()
files=sorted(p for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS')
if any(p.is_symlink() for p in files): raise SystemExit('Resolve evidence symlinks before sealing')
with (root/'SHA256SUMS').open('x') as out:
    for p in files:
        out.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n')
PYHASH
(cd "$TASK_RUN" && sha256sum -c SHA256SUMS)
```

Preserve logs/XML/failures before any rerun; append new attempts via a new package/index, not edits to sealed raw results. Reproduction handoff includes source retrieval procedure (fresh isolated checkout at exact recorded SHA), selected JDK/wrapper/resolved dependencies/Docker image, container DB isolation, literal commands, protocol/inventory, expected assertions, actual exits, unavailable fields, cleanup and checksum verification. Reproduction authorization is separate from this documentation phase. Human review decisions remain PENDING until actually supplied.
