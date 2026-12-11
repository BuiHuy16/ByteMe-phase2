# G6 prerequisite review — 09/12/2026

**HUMAN_APPROVED_PENDING_OWNER_WORKFLOW_RECONCILIATION.** Prepared for reviewer Nguyễn Văn Huy Hoàng. Technical recommendations remain distinct from the actual human approvals recorded below; owner task acceptance/reconciliation is still separate. G6-08/G6-12 remain `PUBLISHED_PENDING_WORKFLOW_RECONCILIATION` until their prerequisite workflow is reconciled. Huy owns every prerequisite below; Hoàng is the assigned reviewer. G5-01/02 and G5-07/M4 are already `DONE` in the official tracker and are not reopened.

## Reviewed scope and immutable references

- Main/PR19: `3db2a574525613d8b4a2a9e37427e84c219e52d2` / head `627f6770f66ba8ede72ffcd970fd15a373dc4cda`.
- PR20 head: `aedee49f024ee8248b5ed1cd674bfbfdbc57f9a1`; merge `cb8fc657c630be6e0acf2cd84742f87f30e400a9` targets `test/g6-benchmark-after`, not main.
- PR21 draft head: `7f8571106825d72d71e02e975380afe538b12362`, base `test/g6-official-runs`.
- [Existing G6-01/02/03 joint technical review](../../phase2/evidence/G6-03/JOINT_TECHNICAL_REVIEW_G601_G603.md) is reused, not retrospectively represented as a Hoàng approval on 08/12; the actual new decision is recorded on 2026-12-09. This document adds the missing reviewer recommendation, official-run/aggregate cross-check and approval record.
- [Exact reviewed tracker](https://github.com/BuiHuy16/ByteMe-phase2/blob/7f8571106825d72d71e02e975380afe538b12362/docs/phase2/TASK_TRACKER.md), [Git workflow](../../phase2/GIT_WORKFLOW.md), [freeze acceptance](../../phase2/evidence/G5-07/FREEZE_ACCEPTANCE_DECISION.json).
- Application source `780193d86361833453c771c74174de83f9b55c0b`; JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. Neither publication head nor benchmark repository SHA `72a8addab67774dc2eba07e44765fe7a01f2cd20` replaces this treatment identity.

## Criterion-level review and approval record

Nguyễn Văn Huy Hoàng explicitly issued **APPROVE for all nine rows on 2026-12-09** in this conversation, retaining the findings below. [Authoritative human decisions](../Evidence/g6-review-20261209/human-approvals.json) records full SHAs, exact titles and acceptance criteria, scope, real decision date and recording time. No GitHub APPROVED event is fabricated. Approval does not change the owner tracker or merge state.

| Task / reviewed SHA | Mandatory acceptance | Technical result / finding | Actual human decision |
|---|---|---|---|
| G6-01 / `627f677…` | Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | Existing review confirms 21-file bundle, 18 unchanged protocol/schema files, approved frozen bytes/provenance; runtime dataset subsequently verified in official archives. External JAR bytes are not newly attested here. | Hoàng: APPROVE, 2026-12-09 |
| G6-02 / `627f677…`, runtime supplement `aedee49…` | Required BEFORE group fields match; only approved application treatment differs | Accepted repository comparator; nine BEFORE×AFTER Intel comparisons match. Smoke fixture is intentionally not standard-comparable; AMD excluded. | Hoàng: APPROVE, 2026-12-09 |
| G6-03 / `627f677…` | W1/W2/W3 harness, reset, telemetry, cleanup and secret scan pass | Existing 42-checksum smoke evidence, frozen treatment, six W1/eight W2 checks; raw C4 label retained and supplementary interpretation applies. Does not replace official W3 coverage. | Hoàng: APPROVE, 2026-12-09 |
| G6-04 / `aedee49…` | Attempt executed, archived and classified, regardless of whether valid | Run1 archive/integrity/protocol accepted as Intel VALID; eight cart-add409 retained, zero W2 server errors. | Hoàng: APPROVE, 2026-12-09 |
| G6-05 / `aedee49…` | Attempt executed, archived and classified | Run2 Intel VALID, five cart-add409 retained; original archive preserved after owner path relocation. | Hoàng: APPROVE, 2026-12-09 |
| G6-06 / `aedee49…` | Attempt executed, archived and classified | AMD INCOMPATIBLE and separate Intel replacement VALID both preserved; no group mixing. Intel Run3 latency observation retained. | Hoàng: APPROVE, 2026-12-09 |
| G6-07 / `aedee49…` | Every attempt classified; missing Intel count documented | Four archives accounted for; three Intel VALID, zero missing runs; AMD compatibility failure does not become application failure. | Hoàng: APPROVE, 2026-12-09 |
| G6-09 / `aedee49…` | PASS iff ≥3 valid Intel runs with one SHA; retain failures, no AMD/SHA mixing | Owner decision PASS has exact three-run basis; no additional buffer needed, no stretch4–5 by Huy decision. This review does not create a new minimum decision. | Hoàng: APPROVE, 2026-12-09 |
| G6-10 / `7f85711…` | No pooled samples; provenance/missing telemetry accurate; artifact states PASS/NOT_MET | Six aggregate metric sections independently reconciled to archived inputs: operations, W3, resources, GC, MySQL status and digests. AFTER candidate metadata, exclusions and null policy explicit. | Hoàng: APPROVE, 2026-12-09 |

## Retained limitations

1. Application/source/test/build identities match; same-source G5 proof is not a new execution of the external frozen JAR. Bundle/JAR preservation records remain the source-to-artifact attestation.
2. W2 cart-add409/deadlocks8/5/11 are observable application outcomes, also present in BEFORE. Response bodies and exact deadlock graphs are unavailable in raw W2; no new defect or exact graph is inferred.
3. Run3 checkout p95/p99 68.685/99.404ms exceed the individual observation guard, while approved median-of-runs remains within52.591/76.844ms. Cause is unconfirmed; retaining the run is mandatory.
4. C4 smoke/AMD stock labels are false positives only after actor responses and complete DB state are reconciled under the pre-official supplementary rule. Raw labels stay unchanged.
5. Process I/O is unavailable with sidecar evidence; CPU/RSS coverage is mandatory and present. Missing I/O remains null. No live Hikari-gauge acceptance is invented.
6. Smoke validator's recorded comparator SHA-256 `92c9f7bb…` describes a Windows CRLF representation. Git/LF bytes hash to `ec3da075…`; Git blob is still the approved `b46b9e38481a9f4d69e1038abe7df6a889985f1c`. The recorded BEFORE paths also use Windows separators. Review uses a temporary CRLF comparator and a temporary baseline JSON with POSIX path separators to exercise the existing validator. No repository comparator, validator, locked harness or raw archive is edited. This is a reproduction-portability finding, not evidence of a changed benchmark treatment.
7. PR20/21 do not supply new CI PASS records; PR21 remains draft. PR19 CI is historical supporting evidence, not CI for the later heads.

## Gate handling

- G6-08 direct dependency G6-03: **PENDING_OWNER_WORKFLOW_RECONCILIATION**.
- G6-12 direct dependencies G5-01/02: PASS; G6-10: **PENDING_OWNER_WORKFLOW_RECONCILIATION**.
- G6-11 is supporting evidence, not an added prerequisite. Existing exceptions for Huy's earlier transitions do not authorize these new tasks automatically.
- Following the actual Hoàng APPROVE decisions dated 2026-12-09, Huy reconciles the exact reviewed evidence/tracker and stacked publication route. No official tracker is modified in this package. Approval alone is not silently relabelled integrated-main publication.
- Huy must later review G6-08/G6-12. No Huy acceptance is supplied here.

## Reproducible review evidence

[Offline reviewer JSON](../Evidence/g6-review-20261209/offline-review.json) records exact archive hashes, source identities, nine cross-group comparisons, six aggregate comparisons, independent statistics, C4 outcomes, C1/C2 state checks and B5 digest attribution. [Verifier](../Evidence/g6-review-20261209/verify_evidence.py) reads published archives without running workloads; use a temporary source/evidence directory containing PR21 files as `--after-root`. The reviewed archives were fetched to `/tmp`, checked against their Git blob identities, and were not copied into this publication package. JSON is reviewer-derived evidence, not a replacement G6-10 aggregate.

Validation completed: 16-path package; 87 new local Markdown links resolve; all 20 criterion paragraphs match approved G3.2 verbatim; all 11 changed pre-existing documents retain their original content verbatim in historical sections. New reviewer evidence has a separate three-file SHA-256 manifest. G5 XML reconciliation is 21 suites / 275 tests / 0 failures, errors or skips. The security proof has 72 matrix records, four unlisted counter records and three invalid-bearer records; the 82 test invocations also include context-isolation coverage in XML, so the 81 raw JSON case records are not relabelled as 82 files. Added-content secret-pattern scan and `git diff --check` pass. This is document/evidence validation, not a new test campaign.


## Owner workflow reconciliation still required

G6-03 is merged into main via PR19 and now has actual Hoàng approval, but its official row remains IN_PROGRESS. G6-10 is committed/pushed and approved for S21, but its owner tracker remains IN_PROGRESS and PR21 is draft/unmerged. Git workflow §3 and AGENTS dependency guidance require the predecessor's actual workflow completion to be reconciled; this publication does not edit the owner tracker or invent an exception. Both primary deliverables remain PUBLISHED_PENDING_WORKFLOW_RECONCILIATION, with Huy acceptance separate.

New PR22 (head cb8fc657c630be6e0acf2cd84742f87f30e400a9, base main) supplies the existing PR20 integration route. The supplied approvals are for S20 evidence, not a fabricated blanket PR22 GitHub approval. This Hoàng-only documentation PR can safely target main using immutable evidence references; it neither includes nor merges Huy's benchmark changes. PR22 integration is now complete; Huy must reconcile the PR21-to-integration route and accepted owner statuses. G6-11 is not an additional prerequisite for G6-12.

## Post-publication upstream refresh — 09/12/2026

Observed 2026-12-09T10:24:04.206297+00:00: PR22 merged the retained official-run evidence into remote main `b24b03c95cdb27ee887c6a71b5ea692d54bbe576`. PR21 head advanced to `eaaa8145de6c0ffc6a22462b0d62679c5542e9aa`, but its entire Git tree `81d5f98a12f27c4e894f49e4b306ffa95663507d` equals the explicitly approved S21 tree. No source, archive, aggregate, report or acceptance criterion changed; no new approval is required, and the actual decisions remain pinned to S19/S20/S21. This is a metadata refresh, not another technical review. G6-03 remains IN_PROGRESS on main; G6-10 remains TODO on main / IN_PROGRESS on its owner branch, so both mandatory workflow gates still require Huy reconciliation. Official completion remains43/69. The PR description/remote receipt carries actual transport and CI state; no self-referential receipt commit is created.
