# D plan và actual task record

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Preserveoriginalapprovedplanvàremainingintegration

**Phạm vi / Task IDs:** No new authorization architecture · D01 …07.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Current state và source scope

Main 553e9fc có A+B, protectedApi vẫn `.anyRequest().authenticated()`. D work tree `/home/hoang/ByteMe-phase2-worktrees/g4-d` ở b10fbe6 có dirty one-line`.denyAll()` và untracked FailClosedAuthorizationTest;2 source hashes match archived D provenance. D01 …04 local verified, không cần viết lại. [D selectedrun](../Evidence/deferred-20261201T103453Z/D02-D04-authorization.json):79D+32 regression=111 PASS. [Dstandalonefull](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json):168 PASS /1 FAIL. [DetachedCDfull](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187/187 PASS trên C 8d4dc39 +patch 468c85 …, không A+B+C+D accepted. C05 / C06 handoff/ C07 integration còn external; all official D rows TODO.
| Task | Original planned change | Actualimplementation | Local verification | Canonical dependencies | Remaining integration/action | Acceptance unchanged | Official status/acceptance |
|---|---|---|---|---|---|---|---|
| G4-D-01 | Lưu source-level BEFORE; tạo skeleton 18-endpoint role matrix và synthetic-unlisted-route proof trước implementation | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G3-04 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy | TODO / NOT_REVIEWED — Huy |
| G4-D-02 | Đổi terminal rule trong `SecurityConfiguration.protectedApi` từ authenticated fallback sang `denyAll` | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-01 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production | TODO / NOT_REVIEWED — Huy |
| G4-D-03 | Data-driven regression cho anonymous, CUSTOMER, EMPLOYEE, ADMIN trên đủ 18 endpoint patterns | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-01, G4-D-02 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn | TODO / NOT_REVIEWED — Huy |
| G4-D-04 | Xác minh unlisted test route fail closed và 401/403/no-store/WWW-Authenticate giữ nguyên | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-02 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list | TODO / NOT_REVIEWED — Huy |
| G4-D-05 | Sau C-05, cập nhật đúng `OtherModuleController`/`scope-check` blocks hoặc test-only security setup; không sửa persistence cases | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-04, G4-C-05 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi | TODO / NOT_REVIEWED — Huy |
| G4-D-06 | Chạy D matrix/boundary tests, existing security/web/Auth regression và impacted C gates trên branch cập nhật | LOCAL_VERIFIED | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift | TODO / NOT_REVIEWED — Huy |
| G4-D-07 | Sau C merge, rebase D lên integrated A+B+C, rerun gates, review và merge cuối | REVIEW_READY | PASS —275/275 same candidate base245eed6 + final patch; D82/Arch7/Auth8/A61/NOWAIT4/B8 | G4-D-06, G4-C-07 | Huy reviews final candidate, authorized D publication/merge; CP6 after prerequisites | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved | TODO / NOT_REVIEWED — Huy |

## Implementation exit

D production diff only terminal; preserve explicit policies/principal/handlers/services/repositories/schema/config. D05 only shared Auth D-owned setup after C05 handoff; final D07 base after C07 merge. D06 same-source gate notCD187substitute. Review/update D-ownedspeccoverageonlyifactualgap, no broadeningkeyrotation/revocation/audit/BOLA. Originalpersonalplan retained be low; canonicalDplanunmodified. [PlaybookCP4/5](../07_CODING_EXECUTION_PLAYBOOK.md).


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
