> **Actual G5 execution 2026-12-06T08:29:30.110918+00:00 — current record:** [Run g5-20261206T082051Z-6df3d9](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md) on clean integrated `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`: G5-01 **275/275 PASS**, G5-03 **45/45 eligible C1 PASS** plus C2/C4/rollback/NOWAIT PASS; G5-06 **NO_FIX_NEEDED for tested scope**. All three **REVIEW_READY / HUY_REVIEW_PENDING**. Preflight **GO** using task-local JDK21 and authorized Docker access. This actual record supersedes earlier NOT_RUN/NO_GO statements below for these three tasks only. No source/test fix, official acceptance, tracker DONE, freeze or benchmark. Huy's independent G5-02/04/05 remain pending. [Raw evidence and checksums](../Evidence/g5-20261206T082051Z-6df3d9/SHA256SUMS), [RTM26](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json).

# G5-06 — rolling defect management and focused retest

06/12/2026 · Hoàng lead, Huy reviewer · **PENDING_EXECUTION**. No G5 incident or NO_FIX_NEEDED conclusion is created here. [Master authority/ownership](00_MASTER_EXECUTION_PLAN.md), [evidence templates](05_EVIDENCE_COLLECTION_SPECIFICATION.md), [acceptance](04_CODE_FREEZE_REVIEW_CHECKLIST.md).

## Workflow and ownership

Detect → preserve original raw evidence → reproduce → establish root cause → assign method/file owner → scoped fix → focused retest → impacted regression → full regression when required → actual review → closure. G5-06 is open to verified blockers as soon as any G5 task detects one; it does not wait for G5-01 and G5-03 to finish. Dependencies are the four G4 merge tasks per tracker.

Preserve original command, UTC, source/test/config/patch identities, HTTP/SQL/DB state, raw logs/XML and worker cleanup condition before reproducing. Classify expected business conflict/intentional injected500 separately from a defect. A green rerun without a documented cause/environment/source change does not close a defect. Infrastructure and harness failures cannot become application PASS.

| Area | Owner / handoff |
|---|---|
| Cart/Food locking, Order create/cancel/confirm/updateStatus/moveTo and concurrency tests | Hoàng, Huy review |
| OrderService.list, OrderRepository page/filter/fetch/count and list/query tests | Huy, Hoàng review; Hoàng supplies reproducer/affected SHA/evidence and proposed impact, does not take over implementation |
| MySqlAccountRepository, Register/Login mapping, repository exceptions, ArchUnit and Auth persistence tests/fixtures | Huy; same handoff rule |
| SecurityConfiguration terminal fallback, FailClosedAuthorizationTest and D-owned Auth scope setup | Hoàng, Huy review; C persistence assertions remain Huy-owned |
| Shared methods or a fix across ownership | Explicit owner agreement and cross review before editing; preserve approved architecture/acceptance |

Fixes are future authorized execution work; this documentation session changes no source/test/config. Future commits/push/merge still require explicit user request and GIT_WORKFLOW; do not commit directly on main or create a branch for every task.

## Severity and gate effect

The official task priority P0 is not a separate defect taxonomy. No more detailed official defect severity ladder was found in the relevant requirements/tracker/plans; use this operational triage mapping without replacing official criteria.

| Severity | Definition / disposition |
|---|---|
| P0 | Critical correctness/security/data-integrity blocker (oversell, lost update, duplicate mutation, authorization bypass); stop affected run and block freeze |
| P1 | Mandatory acceptance failure, including expected suite/contract/inventory failure; required gate remains FAILED/BLOCKED until fixed and retested |
| P2 | Nonblocking maintainability/quality finding; record justification/owner/reviewer disposition; cannot downgrade a mandatory failure to P2 |
| P3 | Documentation/format issue; correct with traceable review; missing essential evidence is not merely formatting |

Official freeze criterion remains no unresolved P0 **and every required G5 gate PASS**. P1 acceptance failures therefore block acceptance even though tracker explicitly calls out P0. P2/P3 deferment must not waive required criteria.

## Defect record template — NOT_RUN

Copy this to a new execution-specific defect record; placeholders are not an actual defect:

```yaml
record_type: TEMPLATE
status: PENDING_EXECUTION
defect_id: PENDING
detection_task: PENDING
detected_utc: PENDING
tested_source_sha: PENDING
source_tree: PENDING
test_tree: PENDING
patch_sha256: PENDING
reproduction_command: PENDING
environment_ref: PENDING
expected_behavior: PENDING
actual_behavior: PENDING
raw_evidence_refs: []
severity: NOT_ASSESSED
root_cause: NOT_ESTABLISHED
hypotheses: []
impacted_adr: []
impacted_invariants: []
affected_gates: []
owner: PENDING
proposed_fix: PENDING
changed_files: []
before_failure_run: PENDING
after_focused_run: PENDING
impacted_regression_run: PENDING
full_regression_run_or_justified_not_required: PENDING
reviewer_decision: PENDING_REVIEW
reviewed_utc: PENDING
closure_status: OPEN_TEMPLATE
cleanup_state: NOT_ASSESSED
residual_risks: []
source_supersession: PENDING
```

Assign actual detection IDs/timestamps, full source/patch and literal reproduction argv/cwd; keep unproven hypotheses separate from evidence-backed root cause. Each raw/ref/run field must resolve to an immutable package and checksum. Record exact impacted ADR/RTM criterion/business invariant and changed methods/files. Focused, impacted and full result records contain exit/XML/assertions and their own source identities; explain explicitly when full rerun is not necessary. Actual human reviewer disposition remains PENDING_REVIEW until supplied; cleanup includes quiescent workers/owned DB and affected prior-source evidence.

## Focused retest selection

Every fix needs BEFORE failure evidence, actual diff, cause explanation, AFTER reproducer and adjacent success/error path on the fixed source, plus impacted regression. Record exact selected methods; do not invent methods or weaken assertions.

| Change | Minimum relevant checks |
|---|---|
| Stock/Cart/Order mutation | Failing method, FoodBatchStockTest/OrderMutationBatchTest as relevant; OrderConcurrencyIntegrationTest C1/C2/C4, rollback/real held-lock cases; RepositoryNowaitIntegrationTest for lock changes; OrderService/Integration/Web affected contract |
| B list/query | OrderServiceTest list methods, OrderQueryCountIntegrationTest sizes1/5/20/50, ArchitectureTest; impacted A methods if shared file wiring changed |
| C boundary/persistence | RepositoryExceptionTest/MySqlAccountRepositoryTest/AuthServiceExceptionMappingTest, AuthWebAndServiceTest/AuthIntegrationTest, ArchitectureTest; D isolation/security if shared Auth setup affected |
| D security/setup | FailClosedAuthorizationTest all82 invocations, AuthIntegrationTest and existing FoodCartSecurityTest/OrderWebTest/Auth regression; ArchitectureTest and C-owned fixtures unchanged |
| Harness/evidence-only | Reproduce failed instrumentation/provenance condition, verify proxies/one delegation/independent real transactions, rerun affected cases/campaign; justify application subtree unchanged |

Use full G5-01 regression after production/shared config/transaction/security changes or changes impacting multiple suites; use same fixed source for all required revalidation before freeze. A purely local report-format correction with unchanged executable/test tree may need only evidence validation, with reason recorded. Do not rerun unrelated suites after adequate checks on unchanged source merely to accumulate green results. Concurrency fix invalidates affected campaign: a new ≥45 eligible campaign on the fixed identity is required; do not pool pre/post fix rounds.

If repair introduces native-lock fallback, retry, changed isolation/schema, matcher wildcard, relaxed ArchUnit or altered business outcomes, stop and seek the appropriate architecture/owner decision; ordinary G5-06 scope does not authorize those changes. Never edit XML/raw outcomes to hide failure.

## Closure and NO_FIX_NEEDED

A defect closes only when its reproducer and affected acceptance gates pass on identified fixed source, evidence/manifests are complete, and actual reviewer disposition is recorded. Report unresolved P0/P1 and missing retest evidence explicitly. Historical B-R01 or D missing-metadata fix is not a newly detected G5 incident.

Template for future no-fix recommendation:

```json
{
  "record_type": "TEMPLATE",
  "status": "PENDING_EXECUTION",
  "conclusion": "NOT_RUN",
  "tested_source_sha": "PENDING",
  "g5_01_run": "PENDING",
  "g5_03_campaign": "PENDING",
  "other_g5_gate_refs": [],
  "defect_register_ref": "PENDING",
  "tested_scope": "PENDING",
  "unresolved_p0_p1": "NOT_ASSESSED",
  "reviewer_decision": "PENDING_REVIEW"
}
```

Set conclusion NO_FIX_NEEDED only after actual G5-01/G5-03 evidence and defect-register reconciliation establish no blocker in tested scope. Reconcile Huy's G5-02/04/05 findings before claiming whole-G5 closure; if these are pending, label only Hoàng's tested scope, leaving G5-06 overall recommendation provisional. If any defect was repaired, retain FIXED_AND_RETESTED records; do not relabel history NO_FIX_NEEDED. No fix records, actual approvals or acceptance results are filled in this phase.


<details>
<summary>Historical documentation before 06/12/2026 — superseded current-state claims</summary>

# Verified defect → scopedfix → evidence → review

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Chuẩn hóa failure handling và retest

**Phạm vi / Task IDs:** Futurefixes only, không production/test edits trong phiên docs · G5-06; cross owner impact.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current record và entry

Chưa có official integrated G5 run nên không ghi no-fix-needed. Historical corrected A03 timer/harness và stale per Food unit assertion có failed/corrected runs; D standalone Auth fixture gap vẫn recorded. B-R01sourcefixed ce68896, runtime pending; không giao lại obsolete sourcefix cho Huy.

## Procedure bắt buộc

1. **Reproduce:** archive original command/environment/source+complete patch/UTC/exit/XML/DB state. Tách expectedbusinessrejection/injectedfault khỏi unexpected5xx; deterministic minimal reproducer, no rerun-until-green.
2. **Root cause:** record hypotheses vsobservations; distinguish application correctness/security/API, infrastructure, harness premise, evidence provenance. Harness timeout/missingoverlap không phải application PASS.
3. **Ownership:** exact method/file and affected criteria; A/Hoàng mutations, B/Huy list query, C/Huy Auth persistence/Arch, D/Hoàng terminal/setup. Cross owner changes require owner review; HoàngleadG5-06 không chiếmB/Cimplementation.
4. **Scoped fix:** only after future authorization/ready dependencies; no silentADR/security/schema/config/benchmark lock change. Unknown cycle/wildcard/native fallback need→stop decision review.
5. **Focused retest:** failing case+adjacentsuccess/error and meaningful regression. A→transactions/rollback/concurrency, B→Arch/page/query/impacted A, C/D→repo/service/Auth/Arch/matrix/probe/isolation.
6. **Regression:** application/shared boundary change requires same-source impacted/full integrated gate before freeze. Sau already PASS /nochange không repeat broad tests vôcớ; reason/source change phải recorded.
7. **Evidence:** preserve before/after patch+reports+UTC, raw failures/skips, ownership diff, DB cleanup status. NoeditingXML/classification toconcealtruefailure.
8. **Review:** actual reviewer disposition +residualrisk/closure criteria. P0closesonlyreproducer/retest/gatesadequate. No issue after all verification→true no-fix-needed record with run refs/reviewer, not templatealone.

## Freeze impact

After freeze appchange→new SHA/JAR, required regression/refreeze, benchmark group same treatment; no old/new pooling. Document-onlychangeexecutabletreeunchangedrecorddocsSHAseparately, does not authorize rawmetricediting. Preserve failed/invalid/in compatible runs; Huyrunownerdecidesfreshsession/rerun per workflow.

## Required incident fields

Finding ID/task/requirement, severity, expected/actual, exact source/harness/patch/command, reproduction attempts(n/Nallretained), raw paths/checksums, root cause/evidence, owner, scoped patch, affected gates, focused/full results, reviewer decision, cleanup/freeze/group impact. Nếu chưa có incident, ghi procedure READY/actualincident PENDING; không bịa log closure.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Fix và focused retest

> **PRE-INTEGRATION VERIFICATION performed:** [A full](../Evidence/deferred-20261201T103453Z/A08-full-regression.json)164PASS; [campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json)45attempts/45eligible/45PASS,0invalid/inconclusive/oversell/lostupdate/targeted5xx; all attempts retained. C2/C4,rollback and finalDB checks pass separately,not claimed as45official rounds. CD compatibility187PASS; D standalone sharedfixture gap preserved. RCA: test-proxy field measurements fixed via getters; stale per-food release unit assertion replaced by exactbatch; no test skipped or rules disabled. Mandatory official G5 rerun on merged A+B+C+D remains; no freeze/JARchecksum approval yet.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G5-06. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Entry và failure classification

G5-06 mở sau bốn G4 merge; xử lý verified blocker ngay từ bất kỳ verification task, không chờ G5 hoàn tất. Chưa có run thì không được ghi “no fix needed”. Hoàng lead, nhưng B/C method/test vẫn Huy sở hữu.

| Class | Ví dụ | Xử lý / acceptance |
|---|---|---|
| Application P0 correctness/security | Oversell, lost update, double order/release, unlisted controller called, current permission drift | Chặn freeze, minimal reproducer và owner fix, regression sau patch |
| Application/API regression | Wrong status/header/snapshot/pagination/cause mapping | Reproducer contract; đúng owner sửa, focused + impacted tests |
| Infrastructure | Docker unavailable, image pull/network, DB port conflict | Lưu diagnostic; khôi phục hạ tầng rồi run có lý do; không sửa expectation/application để né |
| Harness/test defect | Barrier không tạo overlap, fixture chưa commit, mock sai role | Preserve failed run, giải thích invalid proof; owner sửa harness ngoài đợt docs này, chạy lại cả case liên quan |
| Evidence/provenance | Report khác SHA, checksum fail, thiếu XML | Không acceptance; lấy artifact đúng phiên hoặc rerun có record |

## RCA record mẫu — PLANNED chưa có incident thật

Incident ID, task/case/requirement, application/test/harness SHA, command/environment, expected/actual, raw artifact refs, reproduction rate (n/N, không discard), root cause và alternative hypotheses, owner, patch scope, affected gates, residual risk, reviewer, retest/freeze impact.

## Workflow

1. Archive failure/raw state trước cleanup; tạo minimal deterministic reproducer. Tách expected business rejection khỏi unexpected5xx.
2. Chỉ sửa method thuộc owner; chuyển finding B/C cho Huy. Không refactor rộng/đổi approved architecture để vượt test. Proposed code fix phải có explicit file/method và test requirement.
3. Focused retest xác nhận failing case và adjacent error/success path. Transaction/stock/Order changes cần A targeted unit/web/MySQL và concurrent invariants. List/query changes cần B query/page và impacted A. Auth mapping/security changes cần C+D Auth/architecture/matrix/boundary.
4. Full integrated rerun bắt buộc trước freeze sau application changes; broad changes/shared config ảnh hưởng nhiều suites cũng chạy full. Không chạy lặp suite vô cớ sau khi đã pass cùng code, nhưng mỗi source SHA mới phải có evidence applicable.
5. Giữ cả pre-fix failure/post-fix results, patch SHA, review và cleanup. Đóng P0 chỉ khi criteria thật đạt. Nếu không có issue sau verification, log no-fix-needed với run refs, Huy review.

## Sau freeze

Application change → SHA/JAR mới, required regressions, freeze lại; official AFTER group phải cùng new application SHA/JAR, không pool old/new. Document-only correction ghi provenance riêng nếu executable tree không đổi, để Huy quyết định treatment identity theo workflow. Không sửa/xóa failed evidence để tiết kiệm reruns.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — reproducible incident scope

Mỗi proposedfix phải chỉ existingfile/method,expected/actual,relatedTask/requirement,testID,reproducerSHA/working treediff và severity. B-R01 thuộcHuy,không Hoàng sửa hộ. No approvedarchitecture/permission/schema/benchmarklock changes trongfix thường;vượtconstraint phải đưa decision register và NO-GO affectedgate.

Baseline current90 pass không là no-fix-neededG5 record;G5chưaentry. BEFORE B/C expectedRED không là infrastructureflakiness,branchB latestArchfailure là defect thật. Rerun cần reason/source/environment change hoặcdiagnosis,archivepre-fixresult. Afterfreeze apppatch phải regression/newSHA/JAR/refreeze và same-treatmentgroup rerun theo workflow;document-onlycorrectionkhông cho sửa rawmetrics.

</details>

</details>
