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
