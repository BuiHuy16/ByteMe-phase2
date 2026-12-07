# D-05/D-06 — Shared Auth integration contract

**Cập nhật hiện hành:** 2026-12-02T14:07:12.511296+00:00 · local main `553e9fc`; observed remote main `245eed60314e270817459235d09be359ea44c758`.

**Mục đích:** Cung cấp đủ input, thao tác, gate và closure để tiếp tục ngay khi C integration sẵn sàng

**Phạm vi / Task IDs:** Chỉ hướng dẫn phiên implementation tiếp theo; không thực thi Git/tests trong phiên documentation · G4-D-05, G4-D-06, G4-D-07; G4-C-05…07.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.



## CP3–CP5 — actual execution 2026-12-02T14:58:54.981679+00:00

**CP3 đủ điều kiện local execution; CP4/D05 và CP5/D06 LOCAL_VERIFIED. D07 REVIEW_READY, chờ Bùi Công Huy review và quyền publish/integration.** Hoàng đã trực tiếp chấp thuận technical content của C head `0e8f9d015acd39582e4ac7523132fee6789a3090` / merged main `245eed60314e270817459235d09be359ea44c758` trong cuộc hội thoại này. [Human decision nguyên văn](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json) là post-merge decision, không GitHub approval và không approval thay Huy. C05/C06 source/CI/ownership handoff đã được review và được Hoàng chấp thuận; canonical tracker chưa sửa/publish.

Tested candidate = base **245eed60314e270817459235d09be359ea44c758 + complete D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**, không có D commit SHA mới. Candidate tại `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`; dirty D branch/worktree b10fbe6 và root main553e9fc giữ nguyên. Chỉ production terminal fallback `.denyAll()`, D-owned Auth @Import/test-only scope setup, và D-owned FailClosedAuthorizationTest thay đổi. C-owned assertions/fixtures giữ byte-equivalent sau khi loại đúng D additions; không sửa A/B/C production hoặc rules.

**Final full Maven verify: 275/275 PASS,0 failures/errors/skips, exit0** trên corrected patch, UTC 2026-12-02T14:55:07.590689+00:00 → 2026-12-02T14:58:28.189436+00:00. D82 = matrix72 + registered unlisted4 + invalid bearer3 + context isolation1 + public health/docs2. Boundary context chỉ có publicAuth/protectedApi, không scopeFixturePolicy; Auth scope echo200/error500/JSON400 PASS. Arch7/Auth8/concurrency61/NOWAIT4/query8 và toàn bộ21 suites PASS; B page1/5/20/50 đều3SELECT/3captured/0collection fetch. Đây là local assembled A+B+C+D candidate, **không merged D, official G5, freeze hoặc benchmark acceptance**.

Evidence: [final run](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch), [ownership](../Evidence/cp45-20261202T145015Z/final-ownership-and-results.json), [manifest](../Evidence/cp45-20261202T145015Z/SHA256SUMS). First verify275PASS cũng được giữ nguyên; hai infrastructure invocation fields của first run không measurement-grade do constant. [D-owned correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json) thêm actual counter/reset/assertion; full verify được chạy lại trên patch mới, không che failure hoặc rewrite raw evidence.

Các current-state claims trước block này được supersede theo đúng source/time; historical failures và old164/187/193 proofs giữ nguyên scope. **Next gate:** Huy review exact final patch/raw XML/security cases; authorized publication/safe D source transition/D merge sau approval. CP6 chờ D merge + required official gates; CP7 chờ freeze/JAR/official AFTER inputs; CP8 final acceptance chờ actual G5/G6. Không tự commit/push/merge/rebase hoặc tạo human approvals.

## CP3 — snapshot trước human decision, SUPERSEDED cho acceptance state

**BLOCKED_EXTERNAL — thiếu reviewer approval/accepted C handoff record; không phải C chưa merge.** Local main và cached origin/main giữ `553e9fc35c6509f7980d8749931a00402bbc375b`; live remote main `245eed60314e270817459235d09be359ea44c758` đã merge PR #8 lúc **2026-12-02T13:40:21Z**, C head `0e8f9d015acd39582e4ac7523132fee6789a3090`. Ancestry A `f81378c` → A+B `553e9fc` → C `0e8f9d0` → remote main `245eed6` được kiểm exit 0 trong isolated bare repository. Không fetch/update refs hoặc checkout trong workspace đang dùng.

Hai CI runs **46892404047 / 46893357420** trên đúng C head đều **193/193 PASS**, 0 failures/errors/skips, BUILD SUCCESS (Architecture7/AuthIntegration8/concurrency61/NOWAIT4/query8; size1/5/20/50 đều3 SELECT/3 statements/0 collection fetch). Đây là **CI-observed C-head evidence**, không new local test run, không D-integrated/G5 evidence, không raw XML package hoặc approval. C01…06 source có đủ commits; latest tracker vẫn TODO; C07 IN_REVIEW dù merge đã có. PR8 reviews=[], comments=[], reviewDecision rỗng; không tìm thấy alternative approval trong latest tracked C06/C07 records. Không suy merge/CI thành acceptance.

Latest tracker trên remote main đã ghi **B09 DONE** với project-owner confirmation Hoàng approved PR7; GitHub review metadata được waived riêng cho PR7 theo record đó. Đây là existing decision, không approval do AI tạo và không áp dụng cho C. CP2 26/26 và B-R01 FIX_CONFIRMED_BY_TEST giữ đúng scope cũ.

D worktree vẫn base `b10fbe6`, dirty terminal denyAll + untracked FailClosedAuthorizationTest; detached CD worktree giữ nguyên. D05 patch SHA256 `19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f` đúng provenance, **git apply --check exit0** trên bản sao AuthIntegrationTest từ `245eed6`, **không apply**. C giữ D-owned JSON scope method; sáu A/B shared source/test blobs kiểm tra khớp CP2 source. Đây là static compatibility, chưa D runtime integration.

**Owner actions:** Huy cung cấp/đối soát C05/C06 handoff và actual C reviewer decision (nếu ngoài GitHub, ghi authorized decision basis như policy cho phép), reconcile C07 merge/status qua quy trình chính thức; Hoàng thực hiện review từ exact source/CI và ghi human decision, không để AI tự approve. Sau gate: bảo toàn D changes, dùng đúng `245eed6` hoặc successor đã revalidated; CP4 D05 → CP5 D06/review. Không tự rebase/commit/push/merge. CP6–8 còn chờ D review/merge, official G5, freeze/AFTER và acceptance thật.

Evidence: [source/patch checks](../Evidence/cp3-20261202T140351Z/readiness-source-checks.json), [PR8](../Evidence/cp3-20261202T140351Z/PR8.json), [CI metadata](../Evidence/cp3-20261202T140351Z/CI-46893357420.json), [CI excerpts](../Evidence/cp3-20261202T140351Z/CI-46893357420-test-excerpts.json), [latest tracker snapshot](../Evidence/cp3-20261202T140351Z/observed-source/docs/phase2/TASK_TRACKER.md), [SHA256SUMS](../Evidence/cp3-20261202T140351Z/SHA256SUMS). Các prose/snapshot 8d4dc39/C chưa merge hoặc B09 pending trong phần trước-CP3 dưới đây là **SUPERSEDED**, chỉ còn historical source scope. CP3 không chạy application tests/benchmark, không có source/test/config/schema edits.

## Source snapshot trước CP3 — SUPERSEDED cho C integration state

Main `553e9fc` đã có A+B, chưa có C/D. C ở `8d4dc39`, vẫn dựa trên `b10fbe6`. D worktree ở `b10fbe6` có thay đổi chưa commit: terminal denyAll và FailClosedAuthorizationTest mới. Patch D-05 đã được thử trên detached C+D; chưa được tích hợp vào D feature/main. D standalone có168PASS/1FAIL, detached C+D có187/187PASS trên source khác. Cả hai không phải official A+B+C+D acceptance.

## 1. Actual C prerequisite

Huy phải cung cấp deliverables C-05/C-06 trên candidate đã cập nhật theo A+B: Auth persistence/race/cause/error regression, hai architecture gates, và impacted A/B checks cùng source. Hoàng review đúng ownership. Canonical C rows vẫn TODO; local C39/CD187 không tự mở official gate.

## 2. Expected integrated A+B+C base

Final D base phải chứa actual C-07 merge và main A+B `553e9fc`. CP3 đã xác minh source base `245eed60314e270817459235d09be359ea44c758` qua PR8; reviewer/handoff acceptance vẫn PENDING. Không dùng `8d4dc39` hoặc `553e9fc` thay base này. Có thể chuẩn bị D-owned patch sau accepted C-05 handoff; final rebase/gate/merge vẫn chờ C-07 theo workflow.

## 3. D branch/base và bảo toàn worktree

`/home/hoang/ByteMe-phase2-worktrees/g4-d`, branch `feature/g4-d-fail-closed-authorization`, HEAD `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`. Hai file D source khớp archived provenance. Không rebase khi dirty hoặc bỏ untracked test; phải bảo toàn/publish changes theo Git authorization riêng của phiên tiếp theo. Không reset/stash/checkout whole file tự động. A đã trong main nên không copy toàn bộ A patch vào D.

## 4. Shared Auth file và method ownership

File `src/test/java/org/example/AuthIntegrationTest.java`:

| Owner | Blocks | Yêu cầu |
|---|---|---|
| C/Huy | duplicateEmailAndPhoneAre409; databaseUniqueProtectsConcurrentInserts; persistence cases; seed/repository/DB fixtures | Không sửa trong D; giữ current C exception types, cause chain, race assertions và no-leak contracts |
| D/Hoàng | OtherModuleController; strictJsonIsLimitedToAuthButErrorBodyIsShared; scope-check setup và @Import liên quan | Giữ mục đích JSON/error coverage; chỉ thêm policy test-only cần thiết |
| C/Huy | ArchitectureTest | Không nới direction/cycle rules hoặc excludes |
| D/Hoàng | SecurityConfiguration.protectedApi terminal fallback; FailClosedAuthorizationTest | Production chỉ one-line denyAll, boundary suite dùng production chains thật |

## 5. Root cause của /scope-check/echo failure

Legacy controller nằm ngoài production matchers và trước đây dựa vào authenticated fallback để echo200 và generic error500. denyAll từ chối request trước controller nên standalone assertion expected200 nhận403. Đây là khoảng trống test fixture reachability; không sửa production policy hoặc đổi expected200/500 thành403 để làm suite xanh.

## 6. D-owned patch location

[Exact D05-only patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch). Patch chỉ thêm @Import và nested ScopeSecuritySetup; không rewrite C-owned fixtures hoặc assertions. Actual test method là `strictJsonIsLimitedToAuthButErrorBodyIsShared`, khác tên mô tả cũ trong plan.

## 7. Checksum và provenance

D05-only SHA256: `19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f`. Complete C+D patch SHA256: `468c8588eb6ba805a65217a590a5d3a0c5e5af879920f730d784bef8ca9f33bb`. Base `8d4dc39`; [targeted104](../Evidence/deferred-20261201T103453Z/D05-CD-compatibility.json) và [full187](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json) ghi actual commands, Java, UTC, exits, XML. [Standalone169](../Evidence/deferred-20261201T103453Z/D06-standalone-full.json) dùng base `b10fbe6`+D patch `b13ed4…`, có1failure được giữ nguyên. In-memory source identity audit khớp3/3 C+D file hiện tại, không phải runtime mới.

## 8. Test-only policy scope và isolation

Nested @TestConfiguration(proxyBeanMethods=false) tạo @Bean/@Order(0) scopeFixturePolicy(HttpSecurity), match chính xác `/scope-check/echo` và `/scope-check/error`, authenticated JWT trong AuthIntegrationTest context. Không broad permitAll/prefix exception hoặc production matcher. Default JWT converter của fixture đủ cho controller không consume AuthenticatedUser, nhưng không chứng minh production principal contract.

FailClosedAuthorizationTest chỉ import actual SecurityConfiguration và UnlistedProbe, không import/discover ScopeSecuritySetup. Probe `/phase2-unlisted/probe` phải registered, ngoài tất cả existing wildcards và fixture paths. Review actual context beans/discovery sau integration; nested class placement đơn lẻ không đủ proof.

## 9. Assertions phải bảo toàn

Giữ echo200 với outside-Auth JSON coercion/unknown field; generic500 INTERNAL_ERROR từ OtherModuleController; trailing Auth JSON400. C-owned duplicate409 ACCOUNT_CONFLICT/no-store/no DB vendor details; generic persistence500/no-store; concurrent unique race chỉ một create success, loser repository duplicate giữ cause MySQL1062. Không thay fixtures, seed, service mappings hoặc AuthErrors trong D.

## 10. Conflict resolution procedure

Audit head/status và accepted handoff trước. Sau khi dirty D đã được bảo toàn và Git integration được authorize, rebase trên actual C-integrated main theo workflow. Hash/review C-owned blocks trước khi sửa D setup. Chạy patch check; nếu context/import thay đổi, inspect hunk và adapt tối thiểu đúng D-owned blocks, không overwrite whole file từ experiment. Nếu patch đã có, inspect rồi bỏ qua apply lần hai. Bất kỳ cross-owner edit cần Huy xử lý/review rõ ràng.

## 11. Exact future integration commands

Commands dưới **chưa chạy**. Chỉ dùng sau actual C merge, dirty work đã được bảo toàn, working tree sạch và explicit Git authorization. Không chạy rebase trực tiếp trên D hiện tại.

```bash
git -C /home/hoang/ByteMe-phase2-worktrees/g4-d status --short
sha256sum /home/hoang/ByteMe-phase2/docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch
# Future only, after the gates above:
git fetch origin
git -C /home/hoang/ByteMe-phase2-worktrees/g4-d rebase origin/main
git -C /home/hoang/ByteMe-phase2-worktrees/g4-d apply --check /home/hoang/ByteMe-phase2/docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch
git -C /home/hoang/ByteMe-phase2-worktrees/g4-d apply /home/hoang/ByteMe-phase2/docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch
```

## 12. Required architecture/security/Auth regression

Từ ready D worktree, dùng Java21 per invocation và actual unique evidence/source/complete-patch properties. [CP5](../07_CODING_EXECUTION_PLAYBOOK.md) có D/C gate và impacted A/B commands đầy đủ. D-05 focused gate:

```bash
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=AuthIntegrationTest,AuthWebAndServiceTest,FailClosedAuthorizationTest,FoodCartSecurityTest,OrderWebTest,ArchitectureTest,org.example.repository.RepositoryExceptionTest,org.example.repository.MySqlAccountRepositoryTest,org.example.service.AuthServiceExceptionMappingTest' test
```

D-06 phải thêm existing adapter/limiter/security và impacted A locking/rollback/concurrency, B query/page gates trên cùng source. Full regression chạy khi plan/change/failure yêu cầu; official G5 full gate sau bốn merge vẫn bắt buộc. Không hardcode expected175/187: inventory từ actual combined source.

## 13. Expected results

72 operation/role cases giữ approved policy và positive/negative delegation; registered unlisted3validroles403, anonymous401, counter0;3invalid-bearer401. Preserve401 Bearer/no-store và403 ApiError/no-store, public Auth/Food nuances. Auth fixture200/500/400 còn meaningful; C contracts và toàn bộ ArchUnit rules pass,0reverse dependency/0cycle. A lock/transaction/error/rollback và B query3nonempty/≤4captured/page semantics được giữ. Assess public infrastructure/precedence/exact body coverage trước claiming full contract preservation.

## 14. Failure handling / stop conditions

Probe invocation hoặc role drift/context bypass là securityFAIL, không D merge. Echo403 sau patch cần inspect setup/context, không sửa production matcher. C Arch/Auth failure chuyển finding đúng owner; A/B regression chuyển owner và impact analysis. Infra/missing premise là BLOCKED/INCONCLUSIVE, không PASS. Giữ failed XML/log/source và chỉ retest với lý do/fix xác định, không rerun-until-green hoặc skip/exclude gate.

## 15. Evidence collection

Record actual C merge/base/D head; complete tracked+untracked patch hash; D05 patch hash, scoped Auth diff và C-block before/after hashes; command/JVM/UTC/exit/inventory/failures/skips; raw XML/caseJSON/counters/context isolation/SQL và cleanup. Copy reports trước command kế tiếp, unique run IDs; không sửa old CD187/standalone manifests. Không lưu authorization headers/tokens/passwords/private keys/DB connection secrets. [Collection guide](../Evidence/EVIDENCE_COLLECTION_GUIDE.md) định nghĩa schema và redaction.

## 16. Reviewer approval

Hoàng chuẩn bị exact source diff/test evidence/known limitations, Huy review D-owned setup và terminal policy. Actual reviewer decision/CI/publication record riêng với local tests; không suy từ187PASS hoặc merge A/B. D05 exit cần fixture purpose restored trên ready C base, C assertions unchanged và isolation proof; D06 exit cần same-source mandatory gates/no scope drift/review packet.

## 17. D-07 entry / next step

D06 và C07 canonical prerequisites đủ; actual Huy review/CI, authorized publication/merge D cuối, record actual mergeSHA theo workflow. Sau đó official G5→reviewed freeze→Huy AFTER/evaluation→final G7 theo CP6–8. Không thiếu một PermissionService/Principal API mới: C dependency là Auth test ownership, architecture/Auth compatibility và integrated base. Tài liệu này đủ procedure; missing actual inputs vẫn là external gates, không được tự approve.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Auth regression và tích hợp C/D

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-05, G4-D-06, G4-D-07; review G4-C-05/G4-C-06/G4-C-07. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Shared test contract

C owner duplicate/persistence/concurrent-insert methods, repository fixture, ArchUnit. D owner OtherModuleController/scope-check/test-only setup. Hiện C code trên cached remote branch, chưa main và không có independent raw report review trong khảo sát30/11; không mở D-05 chỉ từ prose “C-05 pass” nếu prerequisite chưa được công nhận theo workflow.

## Integration procedure PLANNED

1. Huy cung cấp C-05 deliverable/evidence và scoped diff; Hoàng review riêng persistence behavior, cause chain và no-store/ACCOUNT_CONFLICT, giữ D blocks.
2. Sau C-05 có thể chuẩn bị D-owned patch. Với `strictJsonIsLimitedToAuthButErrorBodyIsShared`, giữ assertions200 echo và generic500 từ controller trong **context test-only được phép riêng**, hoặc tách test-only setup phục vụ mục đích JSON/error nhưng không sửa production matcher. Không đơn giản đổi toàn bộ expected200/500 thành403.
3. Nếu thêm chain test-only cho `/scope-check/**`, scope import chỉ JSON/Auth regression context; tuyệt đối không import vào FailClosedAuthorizationTest. Synthetic unlisted probe phải khác path, không nằm trong test-only permit matcher. Cùng suite boundary vẫn dùng production policy thuần.
4. Sau C merge, rebase D trên integrated A+B+C theo workflow, resolve tối thiểu imports/setup D sở hữu; không overwrite C persistence fixture/assertions. Nếu cần sửa C block, chuyển finding cho Huy/cross-owner review, không tự tiếp quản.
5. Rerun D matrix/boundary, existing FoodCart/Order web, Auth web/integration và C repository/service/architecture gates hiện có ở integrated branch. So sánh diff không làm yếu boundary hoặc prior locks/query plan.

## Acceptance record — PENDING

C-05/C-06 evidence ref, integrated A+B+C SHA, D head/base, diff blocks, context isolation proof, report paths/counts/failures/skips, reviewer decision, merge SHA. Mỗi ref phải là artifact đã tồn tại; placeholder không là evidence. Nếu policy drift cần wildcard production exception, dừng review ADR-004, không mở allow-list.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — C evidence và integration boundary

PF17 snapshot C tại8d4dc396650f660e146fa557a70c9606e6368292 đã independently chạy39 tests pass, gồm ArchUnit7 và Auth MySQL8; đây là branch-snapshot verification, không C integrated A+B merge hoặc reviewer sign-off. Raw XML/log xem [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Vì main tracker C-05/C-06 cònTODO, D-05/D-06 không tự mở gate chỉ từ run này.

Shared-file matrix ở [cross-phase review](../Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) ghi method owner và gates sau integration. Test-only setup cần được Huy review đúng C/D-owned blocks, scope isolated. Recovery khi conflict: giữ cả diffs và failing reports, nhờ owner resolve method; không whole-file overwrite, không drop tests/imports để xanh, không tự rebase/merge ở đợt hardening này.

</details>
