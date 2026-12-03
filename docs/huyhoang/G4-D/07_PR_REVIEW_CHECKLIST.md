# D reviewer package và final gate check list

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Bàn giao precise source/evidence/acceptance cho Huy

**Phạm vi / Task IDs:** No signed review/merge claim · D06 /07; D01 …05.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## CP3–CP5 — actual execution 2026-12-02T14:58:54.981679+00:00

**CP3 đủ điều kiện local execution; CP4/D05 và CP5/D06 LOCAL_VERIFIED. D07 REVIEW_READY, chờ Bùi Công Huy review và quyền publish/integration.** Hoàng đã trực tiếp chấp thuận technical content của C head `0e8f9d015acd39582e4ac7523132fee6789a3090` / merged main `245eed60314e270817459235d09be359ea44c758` trong cuộc hội thoại này. [Human decision nguyên văn](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json) là post-merge decision, không GitHub approval và không approval thay Huy. C05/C06 source/CI/ownership handoff đã được review và được Hoàng chấp thuận; canonical tracker chưa sửa/publish.

Tested candidate = base **245eed60314e270817459235d09be359ea44c758 + complete D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**, không có D commit SHA mới. Candidate tại `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`; dirty D branch/worktree b10fbe6 và root main553e9fc giữ nguyên. Chỉ production terminal fallback `.denyAll()`, D-owned Auth @Import/test-only scope setup, và D-owned FailClosedAuthorizationTest thay đổi. C-owned assertions/fixtures giữ byte-equivalent sau khi loại đúng D additions; không sửa A/B/C production hoặc rules.

**Final full Maven verify: 275/275 PASS,0 failures/errors/skips, exit0** trên corrected patch, UTC 2026-12-02T14:55:07.590689+00:00 → 2026-12-02T14:58:28.189436+00:00. D82 = matrix72 + registered unlisted4 + invalid bearer3 + context isolation1 + public health/docs2. Boundary context chỉ có publicAuth/protectedApi, không scopeFixturePolicy; Auth scope echo200/error500/JSON400 PASS. Arch7/Auth8/concurrency61/NOWAIT4/query8 và toàn bộ21 suites PASS; B page1/5/20/50 đều3SELECT/3captured/0collection fetch. Đây là local assembled A+B+C+D candidate, **không merged D, official G5, freeze hoặc benchmark acceptance**.

Evidence: [final run](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch), [ownership](../Evidence/cp45-20261202T145015Z/final-ownership-and-results.json), [manifest](../Evidence/cp45-20261202T145015Z/SHA256SUMS). First verify275PASS cũng được giữ nguyên; hai infrastructure invocation fields của first run không measurement-grade do constant. [D-owned correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json) thêm actual counter/reset/assertion; full verify được chạy lại trên patch mới, không che failure hoặc rewrite raw evidence.

Các current-state claims trước block này được supersede theo đúng source/time; historical failures và old164/187/193 proofs giữ nguyên scope. **Next gate:** Huy review exact final patch/raw XML/security cases; authorized publication/safe D source transition/D merge sau approval. CP6 chờ D merge + required official gates; CP7 chờ freeze/JAR/official AFTER inputs; CP8 final acceptance chờ actual G5/G6. Không tự commit/push/merge/rebase hoặc tạo human approvals.

## Snapshot trước CP4/CP5 — current state đã supersede ở đầu

Main 553e9fc có A+B, protectedApi vẫn `.anyRequest().authenticated()`. D work tree `/home/hoang/ByteMe-phase2-worktrees/g4-d` ở b10fbe6 có dirty one-line`.denyAll()` và untracked FailClosedAuthorizationTest;2 source hashes match archived D provenance. D01 …04 local verified, không cần viết lại. [D selectedrun](../Evidence/deferred-20261201T103453Z/D02-D04-authorization.json):79D+32 regression=111 PASS. [Dstandalonefull](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json):168 PASS /1 FAIL. [DetachedCDfull](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187/187 PASS trên C 8d4dc39 +patch 468c85 …, không A+B+C+D accepted. C05 / C06 handoff/ C07 integration còn external; all official D rows TODO.

## Mandatory result distinction

- D standalone:169 tests=168 PASS /1 FAIL (`strictJsonIsLimitedToAuthButErrorBodyIsShared`, expected 200 got 403) trên b10fbe6 +D patch b13ed4 …; known failure retained.
- DetachedC+D:187/187 PASS trên 8d4dc39 +complete patch 468c85 …including D05 scope policy. Không A/B integrated, not official C/D acceptance.
- D targeted:79 matrix/boundary+32 regression 111 PASS. New integrated test inventory dynamic; don'tpromise187finalcount.

## Review packet / source checks

- [ ] Actual C merge+Dhead/base+dirty complete patch/raw reports/CI identified; official D06 / C07 prerequisitesmet.
- [ ] Production diff only protectedApi terminal denyAll; publicAuth path-only/existing wildcards/roles/converter/handlers unchanged.
- [ ] All 18 operations×4 callers correct positive/negative invocation; UC18 CUSTOMER+EMPLOYEE preserved, noADMINhierarchy.
- [ ] Registeredunlistedrouteoutsideallmatchers,3 roles 403/an on 401/counter 0; invalid bearer 401; ApiError /no-store/WWW-Authenticatecontractsmaintained.
- [ ] Auth JSON scope policy only exact 2 fixture paths/context; no import/discovery in FailClosedAuthorizationTest; original 200/500/400 purpose kept.
- [ ] C persistence/race/fixture/causeassertionsandArchrulesunchanged; C/Auth+impacted A/Bsame-source gates pass.
- [ ] Publicinfra/precedence/exactbodycoverageexamined; mock JWT does not claim crypto proof.
- [ ] Known failed standalone report retained; no new endpoint/schema/config/business/JWT lifecycle change.
- [ ] Huy real review/CI/authorized D merge after C; record actual SHA, no fake approval.

## Reproduction / proposed PR description

 CP4 /5 and[sharedAuthrunbook](06_AUTH_REGRESSION_AND_INTEGRATION.md)containexactcommands/evidence. Proposedproblemstatement: authenticatedterminalfallbackletnewunmatchedroutespassforanyvalidrole; replace only terminal with denyAll, prove 18 existing policies and registered route counter 0, preservelegacyJSONpurposeusingisolatedtestsetup. Validation section must use actual new head raw results when run; until then state old 111/CD187/standalone 168+1 scopes and final gate pending. ExistingPRproposalnotpublicationorapproval.


## D07 exact reviewer package — Huy

Review base245eed6 + patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14` tại [final complete diff](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Paths: SecurityConfiguration.protectedApi chỉ terminalfallback; AuthIntegrationTest chỉ @Import/nestedScopeSecuritySetup; FailClosedAuthorizationTest new D-owned file incl measured counters/context assertion. Không whole-file C replacement. [Source and ownership proof](../Evidence/cp45-20261202T145015Z/final-ownership-and-results.json), [full raw XML](../Evidence/cp45-20261202T145015Z/attempt-02/surefire-reports/TEST-org.example.FailClosedAuthorizationTest.xml), [Auth XML](../Evidence/cp45-20261202T145015Z/attempt-02/surefire-reports/TEST-org.example.AuthIntegrationTest.xml), [run command/tool/source](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [SHA256 manifest](../Evidence/cp45-20261202T145015Z/SHA256SUMS).

Reproduce trong exact candidate trên Java21/Testcontainers: lấy nguyên argv từ run.json (unique evidence directory nếu chạy lại), chạy Maven verify; không đổi test selectors/excludes. Expected inventory lần này21 suites/275 invocations, nhưng source drift phải rediscover inventory; không hardcode future counts. Review C persistence blocks/fixtures byte-preservation, production matchers/order/error handlers unchanged, test policy chỉ2fixturepaths; boundarycontext publicAuth+protectedApi.

- [x] Local candidate mandatory gates/raw reports/checksums prepared.
- [x] Original dirtyD/untracked test preserved; complete patch can replay on approved base.
- [ ] **Huy** actual D reviewer decision; không dùng C approval của Hoàng thay D approval.
- [ ] Authorized safe D source transition/publication/CI/merge theo workflow; root/branch hiện chưa chuyển base.
- [ ] Official tracker task closure và D merge SHA; sau đó mới official G5.

PR draft title: `Deny unmatched routes and isolate Auth test policy [G4-D-07]`. Body: terminal denyAll preserves18operation permissions; scoped test-only Auth policy restoresJSON200/error500 and keeps C persistence assertions; final local verify275PASS on recorded base+patch, D82 cases plus all A/B/C gates. First measurement limitation and correction retained. D reviewer approval/publication/merge and official G5 remain pending. Không tạo PR trong phiên này.

## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
