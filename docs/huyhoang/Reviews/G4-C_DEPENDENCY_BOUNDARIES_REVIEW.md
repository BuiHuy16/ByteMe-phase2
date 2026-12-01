# Review G4-C — dependency boundaries

> Technical task reviews02…06 now also prepared: [task-level checks/findings](../Evidence/deferred-20261201T103453Z/cross-workstream-technical-review.json). Independent existing same-SHA evidence reused,CD full187 tested anew. All local review packages REVIEW_READY,official acceptance REVIEW_DEFERRED;B04/B06 architecture blocker remains.

> **Current cached refs rechecked:** B=eaf259781062a8ef1be1ce08cf1f7f027bb6e677,C=8d4dc396650f660e146fa557a70c9606e6368292; not fetched/live-remote verification. B-R01 still PageRequest.of at OrderService.list line88; ownerHuy action. C+D full187PASS on detachedCbase with scopedDpatch,not official Cacceptance or A+B+C+D integration. A/Bmethodownership [checks](../Evidence/deferred-20261201T103453Z/ownership-check.json)PASS; no ownercode takeover.

**Current reviewer package:** [review-handoff](../Evidence/implementation-20261201T080424Z/review-handoff.json) kiểm lại cached C không đổi,không fetch. C01 BEFORE `be286edba09372261d483f0dbe585d920d976a0a`7 rules/2 Expected RED (reverse repository→service/cycle); independent raw hardening reports đã có. Current C `8d4dc396650f660e146fa557a70c9606e6368292`:39 selected PASS. Đã đọc source ArchitectureTest hiện tại qua EX05;7 rules giữ boundary/cycle constraints. Local C01 review package REVIEW_READY; official owner publication/PR provenance PENDING. Không dùng isolated39PASS thay integrated C05/C06/C07 acceptance hoặc mở D05 shared Auth gate; không Huy ownership takeover.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · snapshot main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Hoàng reviewer; Huy primary owner. Task: G4-C-01, G4-C-02, G4-C-03, G4-C-04, G4-C-05, G4-C-06, G4-C-07. OBSERVED static review; runtime/approval PENDING.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [workflow](../../phase2/GIT_WORKFLOW.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Snapshot và actual implementation

Cached ref `origin/feature/g4-c-dependency-boundaries` tại `8d4dc396650f660e146fa557a70c9606e6368292`, chưa main. Repository exceptions `AccountRepositoryException`, `DuplicateAccountRecordException` đã có trên branch. MySqlAccountRepository bỏ hai service imports, giữ MySQL 1062/uq_users_email/uq_users_phone detection và throw wrappers giữ cause. RegisterService.register map duplicate/general failures ở precheck và create; LoginService.login map lookup failure. `duplicateAccount` helper giữ cause bằng initCause vào existing service exception.

ArchitectureTest trên branch có `repositoriesDoNotDependOnServices` và `topLevelPackagesAreFreeOfCycles` bên cạnh5 rules gốc. New branch test classes `org.example.repository.RepositoryExceptionTest`, `MySqlAccountRepositoryTest`, `org.example.service.AuthServiceExceptionMappingTest` tồn tại. `AuthIntegrationTest`/`AuthWebAndServiceTest` có persistence changes riêng. Không copy source sang main hay thực hiện C implementation trong khảo sát30/11.

## Evidence posture

Branch tracker ghi BEFORE7 tests/2 failures, later7/7 architecture và targeted Auth/unit/MySQL gate counts. Đó là existing record, chưa raw XML/log cùng commit được independently verify trong khảo sát30/11. Mark NEEDS_REVIEW cho C-01…06; C-07 còn chờ B merge và rebase. Không dùng branch prose để khai báo C-05/C-06 DONE trên main hoặc mở D shared gate không theo workflow.

## Review từng task

| Task | Acceptance phải đối chiếu | Reviewer action |
|---|---|---|
| G4-C-01 | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-02 | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-03 | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-04 | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-05 | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-06 | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | Đối chiếu source đúng branch SHA + raw report; không suy runtime PASS từ tracker prose. |
| G4-C-07 | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | Đối chiếu source đúng branch SHA + raw report; chờ B merge/rebase trước integration acceptance. |

## Boundary và behavior checklist

- [ ] Repository exceptions unchecked, giữ cause, không HTTP/service/controller imports.
- [ ] Adapter0 service import; vendor1062 chỉ email/phone constraint đúng, general failure giữ original cause; mapping/entity/transaction behavior không đổi.
- [ ] Duplicate precheck và unique-race đều existing DuplicateAccountException/409 ACCOUNT_CONFLICT/no-store; generic persistence500 INTERNAL_ERROR/no-store không leak DB message.
- [ ] Validation/password/hash/token/login inactive/invalid behavior giữ, exception mapping không bắt hasher failure như repository failure.
- [ ] ArchUnit import tất cả production packages;0 repository→service,0 top-level cycle, không allow-list/exclude để xanh.
- [ ] C không sửa OrderService/OrderRepository/Cart/Food/security fallback/DTO/schema; D-owned scope-check block giữ nguyên cho D tích hợp.
- [ ] Raw BEFORE failures có đúng offending path, AFTER reports cùng actual SHA; source0 imports không tự chứng minh architecture suite pass.
- [ ] Sau B merge rebase integrated A+B; rerun C/Auth+impacted A/B; Hoàng review, merge C trước D, cung cấp merge SHA/evidence cho D.

## D handoff

Huy cung cấp C-05/C-06 accepted evidence, shared Auth fixture/method diff và C merge SHA. Hoàng sửa đúng scope-check/test-only setup sau prerequisite, không overwrite persistence assertions; D rerun C gates sau final rebase. Nếu cycle khác phát hiện, đưa ADR003 review, không nới rule hoặc refactor rộng trong conflict resolution.

## Reviewer closure

- [ ] Findings được owner xử lý và raw reports/evidence cùng head SHA đã kiểm.
- [ ] Gate sau rebase/integration đủ, không giảm acceptance hoặc đổi ownership.
- [ ] Chỉ ghi sign-off khi reviewer thực sự approve; đợt docs chưa approve.

## Hardening 01/12 — BEFORE/AFTER snapshot evidence độc lập

PF21-C01 tạibe286ed chạy7architecture tests với2expectedfailures: repository→service và top-levelcycle. PF17-C tại8d4dc396650f660e146fa557a70c9606e6368292 chạy39 selectedtests pass:ArchUnit7,AuthMySQL8,Authweb10,repositoryexception/adapter8,service mapping6. Đã archive sanitizedXML/logs với fullSHA/extractionhash,không chỉnh source hoặc actual branch.

Kết luận hẹp: selected C source boundaries/Auth mapping regression VERIFIED trên snapshot độc lập;không main integratedA+B+C acceptance,không C-07 merge/sign-off hoặc tự đổi C-01…06TODO. Huy vẫn cần integratedraw reports sau B merge,rebasepreserve A/B và review thật. Đừng dùng C39 pass để che B-R01 hoặc bỏ C checks sau Dcontextintegration. Source/testreferences còn đúng;không phát hiện reverse dependency mới ở C snapshot trong gates đã chạy.

[Actual preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) là source kết quả mới;BEFOREfailures/AFTERpass khác codeSHA có provenance,không rerun-until-green cùng code. Matrixsharedownership dưới cross-phase giữ contractC/D.
