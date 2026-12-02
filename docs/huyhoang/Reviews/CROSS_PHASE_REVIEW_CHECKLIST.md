# Cross-phase reviewer contract

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Exact shared ownership/required gates and owner handoff

**Phạm vi / Task IDs:** Không thay Huy implementation hoặc official review · 39 reviewer tasks +A/D coordination.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

| Shared file | A/Hoàng | B/Huy | C/Huy | D/Hoàng | Required integration review/gates |
|---|---|---|---|---|---|
| OrderService.java | create/cancel/confirm/ updateStatus / moveTo /mutation helpers | list/ assemblePageContent | Noedit | Noedit | Preserve A locks/B pagination; Arch+A concurrency+B query |
| OrderRepository.java | findByIdForUpdate lock/hint | FILTER/page IDs/fetch/count/primitive wrapper | Noedit | Noedit | Bothmethodsets preserved; SQL/no-wait/query budget |
| OrderServiceTest.java | Mutation/concurrency assertions | List/page/assertions | Noedit | Noedit | Minimal shared setup/imports, no otherowner mocksweakening |
| AuthIntegrationTest.java | Noedit | Noedit | Duplicate/persistence/race/seed/repository fixture | OtherModuleController /scope-check/test setup | C05 handoff→ D05; Auth JSON/persistence+boundary isolation |
| ArchitectureTest.java | No ownership | No ownership | Existing+reverse/cycle rules | Noedit/weakening | Full production imports/0 reverse/0 cycle after C/D |
| SecurityConfiguration.java | Noedit | Noedit | Noedit | Protected Api terminal fallback only | 18 policy/registered probe/JWT/errors; no allow list |

##39 reviewer task deliverables

| Task | Primary owner | Reviewdeliverable | UnmodifiedAC | Current review action |
|---|---|---|---|---|
| G3-01 | Bùi Công Huy | Decision record cho 4 ADR | Quyết định dự án ghi rõ bốn phương án được chấp thuận, cơ sở và ngày quyết định; không tạo review cá nhân giả | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G3-03 | Bùi Công Huy | Recorded coordination decision | Quyết định ngày 28/11/2026 giữ nguyên owners/reviewers, method ownership, acceptance và merge order A→B→C→D | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G4-B-01 | Bùi Công Huy | Failing query-count test suite | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-02 | Bùi Công Huy | Repository page-ID method | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-03 | Bùi Công Huy | Fetch-with-items method | Zero-item Order còn tồn tại; không lazy item query/order | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-04 | Bùi Công Huy | Updated `OrderService.list` | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-05 | Bùi Công Huy | Unit/MySQL contract tests | Không duplicate/missing; item/root order, total, fields và scopes đúng | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-06 | Bùi Công Huy | Query-count report | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-07 | Bùi Công Huy | G4-A PR review | B locking findings resolved; approval recorded without editing A-owned methods | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-08 | Bùi Công Huy | Rebasing/integration evidence | A locks preserved; A+B targeted/impacted regression pass; no scope drift | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-09 | Bùi Công Huy | Merged G4-B PR | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-C-01 | Bùi Công Huy | Failing architecture-test evidence | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-02 | Bùi Công Huy | Repository exception types | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-03 | Bùi Công Huy | Clean repository adapter | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-04 | Bùi Công Huy | Service exception mapping | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-05 | Bùi Công Huy | Auth regression evidence | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-06 | Bùi Công Huy | Architecture/Auth gate report | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-07 | Bùi Công Huy | Merged G4-C PR | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G5-02 | Bùi Công Huy | Black-box result + role-matrix evidence + cleanup | 18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-04 | Bùi Công Huy | Data-access verification report | Captured SELECT ≤4; contract/page assertions pass | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-05 | Bùi Công Huy | Docker/contract evidence | Deploy/smoke/cleanup pass; explicit public/protected routes hoạt động; no config/secret drift | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-07 | Bùi Công Huy | Code Freeze manifest/SHA | All G5 gates including C architecture/Auth và D role-matrix/fail-closed pass; full SHA/JAR checksum recorded; M4 approved | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G6-01 | Bùi Công Huy | AFTER bundle + provenance | Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-02 | Bùi Công Huy | Compatibility report | All allowed fields match BEFORE group; only approved application treatment differs | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-03 | Bùi Công Huy | Smoke evidence | W1/W2/W3 harness, resets, telemetry, cleanup and secret scan pass | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-04 | Bùi Công Huy | Run-1 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-05 | Bùi Công Huy | Run-2 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-06 | Bùi Công Huy | Run-3 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-07 | Bùi Công Huy | Pre-buffer validity/gap report | Mọi run được classified; `<3` valid được phép và phải tạo explicit rerun requirement cho 08/12/2026 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-09 | Bùi Công Huy | Additional evidence + final minimum-group decision | `PASS` iff ≥3 valid Intel runs same SHA; nếu thiếu ghi `NOT_MET`; no AMD/SHA mixing; failures retained | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-10 | Bùi Công Huy | AFTER aggregate MD/JSON hoặc limited-evidence summary | Samples không pooled; provenance/missing telemetry đúng; artifact nêu rõ `PASS` hay `NOT_MET` | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-11 | Bùi Công Huy | Evaluation tables/charts hoặc limited evaluation | Same locks/group; criteria chính xác; minimum status và mức độ kết luận được phân biệt rõ | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-13 | Bùi Công Huy | G6 evaluation report/evidence index | Report hoàn thành đúng hạn trong cả hai trường hợp; không biến `NOT_MET` thành minimum-gate PASS | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G7-04 | Bùi Công Huy | Final experimental report/charts | Metrics reproducible, labels/units/group/variance correct; no cherry-pick | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-06 | Bùi Công Huy | Final README/docs | No stale status/broken links; approved architecture represented accurately | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-07 | Bùi Công Huy | Reproduction/deployment guide | Another reviewer can follow inputs/locks/steps; secrets excluded | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-10 | Bùi Công Huy | Rehearsal record + corrected artifacts | Demo succeeds or fallback works; answers trace evidence; links/numbers rechecked | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-11 | Bùi Công Huy | Final submission package/checksums | Package complete, opens cleanly, SHA/checksums recorded, secret scan pass | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-12 | Bùi Công Huy | Submission receipt/link | Correct package submitted on time; receipt verified by both | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |

## Reject và owner actions

Rejectmixedsource/evidence, missing raw reports/unknown skips, false approval/receipt/metrics, wholefileoverwrite, source cross-ownereditunreviewed, security matcher/Archruleweakening. B-R01 static fixed/runtime pending, not old unresolved source claim. Huy provides C integrated handoff/actualPRrecords and D review; HoàngpreparesDfixture/combined gate and reviews C/B; bothresolveactualsharedblockquestions. Exact commands/source/evidence/decisions at[unifiedhandoff](../FINAL_REVIEW_AND_INTEGRATION_HANDOFF.md), not generic“wait Huy”.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
