# Kế hoạch triển khai D

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Executed test-first D-01:** 79 cases:76 PASS/3 Expected RED,0 errors/skips; local REVIEW_READY, reviewer Huy PENDING. Production untouched, successors remain blocked. Source/commands/raw artifacts/rollback/review checklist/resume tại [execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Các method/signature PLANNED của successors vẫn chưa tồn tại; không đổi chúng thành existing implementation.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-01, G4-D-02, G4-D-03, G4-D-04, G4-D-05, G4-D-06, G4-D-07. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Entry và branch

M1 DONE; thực hiện application change khi có yêu cầu riêng trên `feature/g4-d-fail-closed-authorization`. Đây là runbook, đợt docs không sửa production/tests.

| Task | File/khối và hành động | Gate/DoD |
|---|---|---|
| G4-D-01 | Capture SecurityConfiguration.protectedApi và actual scope-check test; tạo PLANNED `src/test/java/org/example/FailClosedAuthorizationTest.java` | BEFORE source và failing synthetic proof + 18-row skeleton trước implementation |
| G4-D-02 | Chỉ terminal protectedApi đổi denyAll | Public routes/explicit matchers giữ nguyên, no production endpoint mới |
| G4-D-03 | Test mới theo [matrix](03_ENDPOINT_ROLE_MATRIX.md) |18/18 rows × anonymous/3roles; allowed thật tới mocked boundary |
| G4-D-04 | Test-only unlisted probe + error contract |Anonymous401/Bearer/no-store;3 roles 403/no-store; invocation0 |
| G4-D-05 | Sau D-04/C-05 chuẩn bị đúng OtherModuleController/scope-check/test-only setup |Global JSON/error mục đích giữ nguyên, persistence fixtures/assertions C không đổi; final integrate sau C merge |
| G4-D-06 | Sau D-03/04/05,C-06 chạy security/web/Auth/ArchUnit + impacted gates |C architecture/Auth và D matrix/boundary pass trên branch cập nhật |
| G4-D-07 | Sau C-07 rebase integrated A+B+C; review diff và rerun gates |Huy approval thật, merge cuối, record merge SHA |

## Source references và ownership

Existing [AuthIntegrationTest](../../../src/test/java/org/example/AuthIntegrationTest.java): D chỉ nested OtherModuleController, `strictJsonIsLimitedToAuthButErrorBodyIsShared`, test-only security setup tối thiểu. Không dùng tên test trong plan cũ không tồn tại để tìm/sửa. C giữ `duplicateEmailAndPhoneAre409`, `databaseUniqueProtectsConcurrentInserts` và repository fixtures. Không đổi AuthWebAndServiceTest persistence methods, ArchitectureTest, ApiError/GlobalErrors/OpenAPI/controllers/services.

## Review checkpoints

D-01 test design phải chứng minh synthetic endpoint có đăng ký; D-02 diff chỉ một terminal rule; D-03 matrix reconcile UC18 discrepancy; D-05 owner C review shared diff; D-06 evidence cùng SHA; D-07 preserve A/B/C và merge order. Definition of Done từng task giữ nguyên [gap cards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md), không chỉ xanh test mới.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — task execution contract

D-01 đủ prerequisite G3-04 và có non-Docker security baseline; chỉ new test/context file, chưa đổi fallback hoặc shared Auth source. D-02 chỉ sau D-01 acceptance, đổi một terminal rule. D-03 và D-04 có thể lập fixture/spec song song sau predecessors nhưng implementation đúng task gate; D-05 đợi D-04+C-05 và final integrate sau C merge, không sửa persistence fixtures. D-06 đợi D-03/04/05+C-06; D-07 đợi D-06+C-07.

[Playbook checkpoint D](../07_CODING_EXECUTION_PLAYBOOK.md) chứa exact prompts/commands và recovery. Metadata/DoD gốc ở gap cards; [readiness](../05_IMPLEMENTATION_READINESS_GATE.md) tách trạng thái chính thức. Source paths/methods chính xác đã nêu ở plan, không tạo production controller/helper hoặc thay schema. Side effects production thay đổi chỉ unmatched authorization decision, không business DB mutation. NO-GO nếu cần policy mới/ownership khác/allow-list synthetic; record finding, chuyển Huy review ADR004, không tự sửa acceptance.
