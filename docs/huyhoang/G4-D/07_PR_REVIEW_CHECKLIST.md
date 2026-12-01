# PR review D

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-07; G4-D-06. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Checklist gate

- [ ] D-06 và C-07 đủ dependencies, code rebased integrated A+B+C.
- [ ] Production diff chỉ terminal `.denyAll()` trong protectedApi, explicit matchers/publicAuth/handlers không đổi.
- [ ]18/18 patterns được reconcile source/OpenAPI/approved ADR; UC18 CUSTOMER/EMPLOYEE giữ scope.
- [ ] Anonymous protected401, wrong role403; no-store và WWW-Authenticate policy giữ nguyên.
- [ ] Synthetic controller registered, outside all matchers,3 valid roles403/counter 0, anonymous 401/counter 0.
- [ ] Test-only permissive setup không lọt vào boundary context hoặc production.
- [ ] JSON/global-error test giữ mục đích, C-owned duplicate/persistence fixtures/assertions không đổi.
- [ ] C architecture/Auth gates và existing security/web tests pass sau rebase cùng SHA, không hide failure/skips.
- [ ] Không sửa endpoint/DTO/API payload/service/repository/schema/benchmark locks hoặc BEFORE evidence.
- [ ] Huy reviewer approval thật, merge D cuối sau C, record merge SHA theo workflow khi được yêu cầu.

## Reviewer package và limitations

Cung cấp scoped diff,18-row machine-readable outcomes hoặc report, synthetic counter evidence, raw reports/checksums và context isolation explanation. Chưa có runtime AFTER ở snapshot, chưa có sign-off; bộ này không tạo PR hoặc approval.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — review evidence bắt buộc

- [ ] 72 security invocations có expected body/header và positive/negative invocation assertions, không chỉ status.
- [ ] Normalized18 operations khớp controllers/OpenAPI; matcher ordering/path vs method semantics/public bearer nuance giữ nguyên.
- [ ] Probe thật registered, outside wildcard, production chain active; no permissive test setup leakage.
- [ ] Baseline main90 pass/C snapshot39 pass được dùng đúng phạm vi; D AFTER/app evidence vẫn PENDING.
- [ ] D shared block chỉ mở sau approved prerequisites; raw C+D reports trên rebased integrated source vẫn bắt buộc.

Readiness/approvals ở [gate](../05_IMPLEMENTATION_READINESS_GATE.md), không coi checklist được viết là sign-off.


## Concrete PR/commit proposal — chưa publish

**PR title:** Deny unlisted routes while preserving approved endpoint policies.

**Proposed body:** The protected security chain allowed any authenticated role onto a newly registered route without an explicit matcher. Replace only its terminal authenticated fallback with denyAll. Existing publicroutes,rolepermissions,JWT/entrypoint/deniedhandlers and serviceownership remain unchanged. The registered test-only route is now denied before its controller for allfourcaller categories.

Validation:79authorizationcases and32targetedregressioncases pass; full detachedC+D snapshot187/187pass with D-owned narrowly-scoped Authfixture testpolicy. D standalone fullsuite has168PASS/1knownfailure because the legacy scope-check fixture still relies on authenticated fallback; this failure is retained. The separate D05Authpatch is prepared/tested for the correct C integrationbase and must not broaden productionallowlists or change C-ownedfixtures. Final integrated A+B+C+D regression and C07/D07review/merge acceptance remainpending; merge D last.

**Planned commit slices:** test-first boundary[ G4-D-01 ], one-line terminalfallback[ G4-D-02 ], matrix/probeverification[ G4-D-03/G4-D-04 ], scopedAuthfixture integration[ G4-D-05 ] only on the appropriate Cbase, then reviewable evidencepackage[ G4-D-06 ]. Use ConventionalCommits+TaskID per officialworkflow when publishing is explicitlyauthorized. No PR,commit,approval or merge was performed here.
