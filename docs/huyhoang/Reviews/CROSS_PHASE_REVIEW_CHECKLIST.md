# Cross-phase review checklist

> **Current handoff:** [consolidated backlog](../IMPLEMENTATION_EXECUTION_LOG.md) separates A164PASS,D79PASS,CD187PASS,Dstandalone fixturegap and B-R01 externalaction. No humanapproval fabricated. ReviewA then ownerBfix/integration/C/D; applyD05only on properCbase and rerun mandatory officialG5/freezegates. Historical reviewer responsibilities remain pertracker.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · snapshot main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Hoàng reviewer; Huy primary owner. Task: G3-01/G3-03; G5-02/04/05/07; G6-01…07/09/10/11/13; G7-04/06/07/10/11/12. OBSERVED static review; runtime/approval PENDING.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [workflow](../../phase2/GIT_WORKFLOW.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Quy tắc review

Hoàng review39 tasks theo [ownership matrix](../01_TASK_OWNERSHIP_MATRIX.md); G4-B/C có runbook riêng, bảng dưới giữ đầy đủ trách nhiệm cross-phase còn lại. Owner vẫn Huy, không review thay implementation. Bất kỳ decision/sign-off phải có reviewer/date/source/evidence thật.

| Task | Dependencies | Deliverable / acceptance review | Hướng dẫn / trạng thái |
|---|---|---|---|
| G3-01 | — | Decision record cho 4 ADR; Quyết định dự án ghi rõ bốn phương án được chấp thuận, cơ sở và ngày quyết định; không tạo review cá nhân giả | [Runbook](../G3/ARCHITECTURE_DECISION_REVIEW.md); VERIFIED decision record nội bộ, không individual approval |
| G3-03 | G3-01, G3-02 | Recorded coordination decision; Quyết định ngày 28/11/2026 giữ nguyên owners/reviewers, method ownership, acceptance và merge order A→B→C→D | [Runbook](../G3/ARCHITECTURE_DECISION_REVIEW.md); VERIFIED decision record nội bộ, không individual approval |
| G5-02 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Black-box result + role-matrix evidence + cleanup; 18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass | [Runbook](../G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G5-04 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Data-access verification report; Captured SELECT ≤4; contract/page assertions pass | [Runbook](../G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G5-05 | G5-01, G5-02 | Docker/contract evidence; Deploy/smoke/cleanup pass; explicit public/protected routes hoạt động; no config/secret drift | [Runbook](../G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G5-07 | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | Code Freeze manifest/SHA; All G5 gates including C architecture/Auth và D role-matrix/fail-closed pass; full SHA/JAR checksum recorded; M4 approved | [Runbook](../G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G6-01 | G5-07 | AFTER bundle + provenance; Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-02 | G6-01 | Compatibility report; All allowed fields match BEFORE group; only approved application treatment differs | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-03 | G6-02 | Smoke evidence; W1/W2/W3 harness, resets, telemetry, cleanup and secret scan pass | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-04 | G6-03 | Run-1 evidence ZIP and classification; Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-05 | G6-03 | Run-2 evidence ZIP and classification; Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-06 | G6-03 | Run-3 evidence ZIP and classification; Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-07 | G6-04, G6-05, G6-06 | Pre-buffer validity/gap report; Mọi run được classified; `<3` valid được phép và phải tạo explicit rerun requirement cho 08/12/2026 | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-09 | G6-07 | Additional evidence + final minimum-group decision; `PASS` iff ≥3 valid Intel runs same SHA; nếu thiếu ghi `NOT_MET`; no AMD/SHA mixing; failures retained | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-10 | G6-09 | AFTER aggregate MD/JSON hoặc limited-evidence summary; Samples không pooled; provenance/missing telemetry đúng; artifact nêu rõ `PASS` hay `NOT_MET` | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-11 | G6-10 | Evaluation tables/charts hoặc limited evaluation; Same locks/group; criteria chính xác; minimum status và mức độ kết luận được phân biệt rõ | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G6-13 | G6-11, G6-12 | G6 evaluation report/evidence index; Report hoàn thành đúng hạn trong cả hai trường hợp; không biến `NOT_MET` thành minimum-gate PASS | [Runbook](../G6/01_BENCHMARK_INCIDENT_PROCEDURE.md); BLOCKED dependencies tại snapshot |
| G7-04 | G6-13 | Final experimental report/charts; Metrics reproducible, labels/units/group/variance correct; no cherry-pick | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G7-06 | G7-05 | Final README/docs; No stale status/broken links; approved architecture represented accurately | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G7-07 | G6-13 | Reproduction/deployment guide; Another reviewer can follow inputs/locks/steps; secrets excluded | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G7-10 | G7-09 | Rehearsal record + corrected artifacts; Demo succeeds or fallback works; answers trace evidence; links/numbers rechecked | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G7-11 | G7-09, G7-10 | Final submission package/checksums; Package complete, opens cleanly, SHA/checksums recorded, secret scan pass | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |
| G7-12 | G7-11 | Submission receipt/link; Correct package submitted on time; receipt verified by both | [Runbook](../G7/07_FINAL_ACCEPTANCE_CHECKLIST.md); BLOCKED dependencies tại snapshot |

## Cross-phase reject checklist

Sai source/JAR, missing raw evidence, gate skip không giải thích, configuration/hardware mismatch, failures bị loại, threshold rewrite, secret leakage, whole-file conflict overwrite hoặc cross-owner change không review → request changes. B-R01 Spring Data import ở service là finding cần Huy sửa, không nới ArchUnit.

G6 attempts done không đồng nghĩa valid minimum; G7 package/report complete không đồng nghĩa performance acceptance PASS. Public GitHub accessibility/actual live PR approvals/receipt phải xác minh khi task đó thực hiện, không suy từ local Git metadata.

## Reviewer closure

- [ ] Findings được owner xử lý và raw reports/evidence cùng head SHA đã kiểm.
- [ ] Gate sau rebase/integration đủ, không giảm acceptance hoặc đổi ownership.
- [ ] Chỉ ghi sign-off khi reviewer thực sự approve; đợt docs chưa approve.

## Hardening 01/12 — shared method-level integration matrix

| Shared file | A / Hoàng | B / Huy | C / Huy | D / Hoàng | Conflict / integration / required gates |
|---|---|---|---|---|---|
|OrderService.java |create,cancel,confirm,updateStatus,moveTo+mutationhelpers |list,assemblePageContent/helperlist;B-R01fix |Không sửa |Không sửa |Imports/setup nhỏ;A→B preserve locks/tx;ArchUnit+Aconcurrency+Bquery/page |
|OrderRepository.java |newfindByIdForUpdate annotations/hint |FILTER,findPageIds,fetchitems,count,primitivepagewrapper |Không sửa |Không sửa |Không wholefileoverwrite;preserve bothmethodsets;SQL/query count/NO_WAIT |
|OrderServiceTest.java |checkout/stock/cancel/status |list cases13 tests branchlatest tổngclass,sharedsetupmin |Không sửa |Không sửa |Không mock method owner khác để xanh;unit+MySQL impacted |
|AuthIntegrationTest.java |Không sửa |Không sửa |duplicateEmailAndPhoneAre409,databaseUniqueProtectsConcurrentInserts,persistencecases/fixture |OtherModuleController,strictJsonIsLimitedToAuthButErrorBodyIsShared,scoped testsecuritysetup |C-05 trướcD-05;finalDrebase sauCmerge;AuthMySQL+Carchitecture+Dmatrix/probe,contextisolation |
|AuthWebAndServiceTest.java |Không sửa |Không sửa |duplicate/persistenceweb/unitmethods |Không sửa |D không rewritesharedAuthfixture;Cweb/servicemappinggates |
|ArchitectureTest.java |Không nớirules |B-R01fix phải satisfy rules |repository→service/cycle rules+existinggates |Không sửa/làm yếu |C sauB;full importproduction,noexcludes;all architecturegates |
|SecurityConfiguration.java |Không sửa |Không sửa |Không sửa |Chỉ protectedApiterminalfallback |Giữroles/public/path-methodordering;18matrix+probe+headers |

Có thể chuẩn bị đọc source/review diffs/song song independent test files. Không thểintegrateB trướcAmerge,C trướcB,Dshared/final trướcC prerequisites. Baseline PF14 90 pass,PF17-B1architecturefailure,PF17-C39 pass chỉ applicable snapshots;phải rerun required gates sau actualintegration. Sharedimport/setup change chỉminimal;cross-owner change cần explicit reviewer coordination. Đợthardening này không checkout/rebase/merge hoặc tạo sign-off.
