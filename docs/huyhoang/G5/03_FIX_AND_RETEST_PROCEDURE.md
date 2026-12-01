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
