> **Current verified publication — 2026-12-07T13:29:09.045897+00:00:** [PR #11](https://github.com/BuiHuy16/ByteMe-phase2/pull/11), payload commit `c75371012edc51282ef03512fb2184808457b497`; remote413/413 blob bytes and sealed G5 337/CP2 23/CP45 404/preparation28/v2 7/decision5 manifests verified. Final receipt extends scope to417 paths (406+11). G5-02/04 human **APPROVE** by Nguyễn Văn Huy Hoàng on07/12/2026, exact scope/findings preserved. Publication **PUBLISHED**, integration/official acceptance pending. Current responsibility classes **A36/B5/C0/D2/F26=69**; primary A18/B3/D2/F7=30, reviewer A18/B2/F19=39. Official36, technical41, human review/disposition obligations20;33 formally unfinished. No independent technical task remains currently permitted. [Publication receipt](../Evidence/closure-20261207-publication-receipt/publication-receipt.md). Older snapshots below retain historical states. Huy G5-01/03/06 acceptance, G5-05/07 and freeze/AFTER/G6/G7 remain external; do not repeat completed reviews/tests.

# G5-02 — actual human decision APPROVE

Reviewer **Nguyễn Văn Huy Hoàng** explicitly confirmed **APPROVE** on **2026-12-07** (Asia/Ho_Chi_Minh); recorded 2026-12-07T13:25:29.520679+00:00. Reviewed head **5579c9c392f11e09af4f499491f7cf8b8fef289f**, backend/integrated source **2e1d54b1daedc2babb0fef9b64d557f4df8852cb**, owner-tested source **2e1d54b1daedc2babb0fef9b64d557f4df8852cb**. Scope: 18/18 API contracts, 72 role cases, 4 unlisted HTTP denials, duplicate ACCOUNT_CONFLICT and measured fixture cleanup; 272 assertions.

Limitations retained: REV-502-01 P2: runtime source owner-declared, image/JAR provenance incomplete. REV-502-02 P3: owner stale publication wording. Live denial is not registered-controller-counter proof. The reviewer accepts these P2/P3 limitations conditional on no violation of mandatory criteria. Approval does not extend to unverified scope, runtime image/JAR attestation, whole-G5 acceptance, freeze or benchmark. [Decision record](../Evidence/closure-20261207-approvals/human-decisions.json). No GitHub approval was submitted and official tracker is unchanged.

The technical review, findings and formerly pending draft below are preserved as historical review preparation; this current human record supersedes only their pending-decision statements.

# G5-02 technical review — Hoàng decision pending

Reviewed 2026-12-06T16:44:59.450801+00:00. Status **TECHNICAL_REVIEW_COMPLETE_PENDING_HUMAN_DECISION**. Technical recommendation **RECOMMEND_APPROVAL** for the exact task scope. Primary owner Bùi Công Huy; required human reviewer Nguyễn Văn Huy Hoàng. This is an agent-prepared technical review, not human APPROVED/ACCEPTED, not a posted GitHub review, and not whole-G5 acceptance.

## Exact authority and source provenance

[Official main tracker](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/TASK_TRACKER.md), [Git workflow](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/GIT_WORKFLOW.md). Dependencies G4-A-09/G4-B-09/G4-C-07/G4-D-07 are recorded DONE in main. Official main task status remains TODO; owner branch task status IN_PROGRESS. Neither changed here.

Reviewed branch `test/huy-g5`, exact head **5579c9c392f11e09af4f499491f7cf8b8fef289f**, base **2e1d54b1daedc2babb0fef9b64d557f4df8852cb** (ahead2, behind0). Commit e330be6a1aee43aa60df0ad6696b89a93e164ec2 contains G5-02 harness/evidence;5579c9c contains G5-04 evidence. Relevant branch changes: scripts/test-endpoints.py, the two owner evidence directories and branch-local tracker; no production/test/POM/CI/config/schema change. Production subtree **2f000eb414c4c45ebfb005a3cccbec3402535811**, test subtree **167368709a9d6fe477ff49284044a46ac8fc46b6**, both equal integrated main. All nine canonical owner files matched their actual Git blob SHA1; the UTF-16 console log was retrieved through the Git blob API because the contents response text-converted it (initial retrieval preserved separately); SHA256 additionally recorded. [Provenance checks](../Evidence/independent-20261206T163633Z-e393f3/analysis/source-provenance.json), [compare](../Evidence/independent-20261206T163633Z-e393f3/compare.json).

No open PR or human reviewer decision observed. Check-runs on this head=0; current CI triggers feature/** pushes and main PRs, so test/** without PR has no expected run. Main/D CI green is supporting history, not CI on this branch. No application tests/benchmark/rehearsal run during this review; source/AST/JSON/XML/hash reconciliation only.

## Exact task and evidence

Task title: **Black-box API and authorization verification**. Deliverable: **Black-box result + role-matrix evidence + cleanup**. Acceptance: **18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass**.

Owner reports source2e1d54b and run `api_test_d8eb2a78be0c`, timestamp2026-12-04T00:59:53.017372+07:00; isolated Compose project `byteme-g502-20261204`, backend127.0.0.1:18082/MySQL13382. Command `python -X utf8 scripts/test-endpoints.py` with COMPOSE_PROJECT_NAME/BYTEME_BASE_URL/BYTEME_SOURCE_SHA set by owner. [Published summary](https://github.com/BuiHuy16/ByteMe-phase2/blob/5579c9c392f11e09af4f499491f7cf8b8fef289f/docs/phase2/evidence/G5-02/SUMMARY.md), [raw272 JSON](https://github.com/BuiHuy16/ByteMe-phase2/blob/5579c9c392f11e09af4f499491f7cf8b8fef289f/docs/phase2/evidence/G5-02/black-box-results.json), [console](https://github.com/BuiHuy16/ByteMe-phase2/blob/5579c9c392f11e09af4f499491f7cf8b8fef289f/docs/phase2/evidence/G5-02/black-box-run.log), [actual harness](https://github.com/BuiHuy16/ByteMe-phase2/blob/5579c9c392f11e09af4f499491f7cf8b8fef289f/scripts/test-endpoints.py).

Read-only reconciliation:272 JSON records all pass,272 matching console PASS lines in the same order, failed0/fatal=null/cleanupVerified=true. Groups: Infrastructure3/Auth32/Food45/Cart27/Order65/Checkout-failures12/Auth-rate-limit11 =195; matrix72+unlisted4+cleanup1 =77; total272. No claim272 independent test methods. [Detailed checks and72-case mapping](../Evidence/independent-20261206T163633Z-e393f3/analysis/g5-02-review-checks.json).

| Acceptance criterion | Implementation / test assertion | Raw evidence / corroboration | Finding / recommendation |
|---|---|---|---|
| 18/18 behavior unchanged | Existing harness exercises real register/login/FoodCRUD/CartCRUD/Order checkout/read/cancel/confirm/status/list success+error, snapshots/owner/totals/rollback; verify_g5_02_role_matrix enumerates UC01…18×4 callers |195 original assertions +72 matrix records, console1:1; immutable reviewed harness | No contract defect found; RECOMMEND_APPROVAL for scoped behavior |
| Public/role boundaries | Roles exactly public Auth/FoodGET; adminFoodwrite; customerCart/create/cancel; customer+employeeOrderread/list; employeeconfirm/status. Denial asserts status/code/path/no-store and401 Bearer |72 distinct UC/caller rows agree with production SecurityConfiguration; permitted probe may use400/404/409 business rejection, while success covered by earlier harness | No broadened production matcher or ownership change; allowed probe response is not represented as successful mutation |
| Unlisted route denied | Live GET /phase2-unlisted/probe for anonymous/customer/employee/admin; assert401/403, code/path/no-store/Bearer |4 raw records; current integrated FailClosedAuthorizationTest separately proves registered handler/counter0 | HTTP proof scope explicit; no inference of registration from403; no missing mandatory G5-02 HTTP assertion |
| G4-C Auth/duplicate contract | duplicate email/phone use ACCOUNT_CONFLICT; register/customer defaults, invalid credentials/inactive/malformed/rate-limit unchanged | Raw Auth32/rate11; duplicate409 records; current sealed AuthIntegration/AuthWebAndService XML supports cause/no-vendor-message/no-store semantics | Pass within combined scopes; black-box record does not claim DB cause visibility |
| Cleanup pass | state() records seven table counts +total stock before/after; targeted cleanup SQL in owned Compose namespace | Cleanup raw expected=actual, all0; cleanupVerified=true; owner summary says stack removed | Fixture cleanup assertion complete; container teardown is owner-declared, distinct from measured row/stock equality |
| Integrated compatibility | Production/test trees unchanged vs four-ADR main; no source merge conflict or B/C method edits | Git tree equality +local G5 current275/D82/Auth8 (support, not extra black-box invocations) | Applicable current scope; not Docker artifact attestation or freeze |

## Findings and severity

Use operational defect ladder from [G5-06 procedure](../G5/03_FIX_AND_RETEST_PROCEDURE.md), without changing official task priorities. No separate official severity ladder found; no P0/P1 application or mandatory-contract failure identified.

| ID | Severity / scope | Observation | Follow-up / acceptance effect |
|---|---|---|---|
| REV-502-01 | P2 provenance limitation | Runtime sourceSha is owner-declared BYTEME_SOURCE_SHA; published payload does not contain image/JAR digest or full build/env envelope. Git assures published harness identity, not cryptographic binding of running image | Retain limitation; Huy provides existing image/build/source envelope with G5-05/07. Does not add a new G5-02 contract criterion or assert nonexistent digest |
| REV-502-02 | P3 publication wording | Summary still says local/uncommitted, though e330be6/5579c9c are pushed | Huy corrects stale prose during authorized publication; no test rerun |
| REV-502-03 | Scope note, not defect | Unlisted live HTTP path may have no production handler; registered handler/counter proof belongs to D82 | Cite current D XML alongside live records; never claim live403 proves counter0 |

Technical recommendation: **RECOMMEND_APPROVAL** for published G5-02 contracts/role matrix/cleanup, with these explicit source/scope limits. Mandatory source consistency is supported by owner run declaration, immutable branch source and unchanged main/test trees plus independent current integrated tests. No basis to invent a new full-suite rerun. Huy still owes distinct G5-05 Docker/build/contract evidence; this recommendation neither supplies it nor closes freeze.

## Draft reviewer comment — NOT_SENT / NOT_CONFIRMED

> Tôi đã đối chiếu G5-02 trên branch head5579c9c, backend source được owner ghi nhận2e1d54b. Raw JSON và console khớp272/272;18×4 role cases,4 unlisted denials, duplicate409 ACCOUNT_CONFLICT và cleanup đều đạt. Tôi đề nghị chấp thuận kỹ thuật trong phạm vi G5-02; giữ rõ live HTTP denial khác registered-controller proof và image/JAR build provenance còn thuộc G5-05/07. Đây là dự thảo để Nguyễn Văn Huy Hoàng đọc/xác nhận, chưa phải human approval hoặc review đã đăng.

## Next decision

Hoàng reads findings and confirms a real decision, or requests precise changes. Publish this technical review through authorized workflow with exact owner head. No automatic GitHub submission, official tracker DONE or Huy-owner implementation edit.
