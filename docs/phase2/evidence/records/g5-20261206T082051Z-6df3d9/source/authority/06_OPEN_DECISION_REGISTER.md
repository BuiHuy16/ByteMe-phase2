# Open decisions và actual dispositions

**Cập nhật OD01/A03:** 04/12/2026 (UTC+07) · `main` tại PR #9 merge SHA `213db40d4ce0defcada211cb69872353cfab3a85`. Các hàng khác giữ nguyên phạm vi/thời điểm ghi nhận riêng, không được cập nhật bằng quyết định OD01/A03.

**Mục đích:** Không nhầm approved constraints với approval thực tế còn thiếu

**Phạm vi / Task IDs:** Ghi quyết định thật của Huy cho OD01/A03; không suy quyết định này thành approval cho OD03…08, B-R01 hoặc DR01.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

| ID | Problem/requirement | Current evidence/state | Options | Decision / recommendation | Required approver | A locking tasks/impact | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| OD01 | Elapsed budget số cho A03 | Corrected Cart/Food/Order contender 276.104/9.679/11.980 ms; holder 3201/3200/3200 ms | Giữ ngưỡng đề xuất hoặc chọn ngưỡng khác có justification/hardware noise | Huy chấp thuận contender **<1.000 ms**, holder giữ lock **>3.000 ms**, giữ ranh giới đo hiện tại: warm connection, timer ngay trước locking repository call; đây là technical verification threshold, không phải API latency SLO | Bùi Công Huy, xác nhận trực tiếp 04/12/2026 | A03 proof acceptance; không đổi ADR-001/no-wait semantics | APPROVED_BY_HUY | [corrected run](Evidence/deferred-20261201T103453Z/A03-measurement-correction.json), [case Cart](Evidence/deferred-20261201T103453Z/A03-measurement-correction-cases/CART-624a7156-068e-41bf-90ef-66deb30c7f51.json), [initial invalid measurement](Evidence/deferred-20261201T103453Z/A03-initial-measurement-limitation.json) |
| OD02 / A03 proof scope | Test-only real repository gateway vs production HTTP stage | A03 repository/Hibernate/MySQL + transactional test adapter/GlobalErrors pass; A08 production mutation-route cases pass | Staged proof A03→A08 hoặc yêu cầu production HTTP proof ngay A03 | Huy chấp thuận **staged proof**: A03 dùng repository/Hibernate/MySQL thật qua test adapter; A08 kiểm production mutation routes. Không gọi test adapter là production route, không miễn A08 | Bùi Công Huy, xác nhận trực tiếp 04/12/2026 | A03 scope disposition, A08 production-route handoff | SCOPE_ACCEPTED_BY_HUY | [A03 test](../../src/test/java/org/example/RepositoryNowaitIntegrationTest.java), [A08 test](../../src/test/java/org/example/OrderConcurrencyIntegrationTest.java), [A08 run](Evidence/deferred-20261201T103453Z/A08-full-regression.json) |
| OD03 | Deterministicoverlap observer | Original proxy kept; adviceindex0; independenttx/connections,45 eligible rounds | Existing test-only observer vs insufficientHTTPbarrier; productionhookout of scope | Keep verified test-onlyinstrumentation, no newproductionhook | Hoàng owner/Huy review | A01 / A08 /G5 03 technical review | LOCAL_VERIFIED; REVIEW_DEFERRED | A08 raw reports/campaign-overlap-audit.json |
| OD04 / B-R01 | Business DB library boundary | CP2 26/26 exact main553e9fc, unchanged rules, repository wrapper | Technical closure verified vs prohibited rule weakening | FIX_CONFIRMED_BY_TEST; technical closure recommended, existing PR7 acceptance separate | Huy owner/Hoàng reviewer | B review; no remaining B-R01 runtime blocker in CP2 scope | TECHNICALLY_VERIFIED | Evidence/cp2-20261202T132446Z/run.json |
| OD05 | Shared Auth ownership/A→B→C→D | Contractapproved; D05 patch tested CD only; C human decision received; final D candidate275PASS, same-source Auth/boundary isolation proof | Method-scoped D setup vs prohibitedwholefileoverwrite/production allow list | Use prepared patch after C ready handoff, verify context isolation | Huy C owner/D reviewer; Hoàng D owner/C reviewer | D05 /06/07, C07 | LOCAL_VERIFIED; D_REVIEW_MERGE_PENDING | PlansC/D, D05 -owned-auth-blocks.patch, CD187 |
| OD06 | Schedule coordination | 02/12A/B merged, C/Dstillpending; no newforecastapproval | Reprioritizeactualgates/review or authority reschedule; nocriteriacut | Record remaining capacity/nextcheckpoint; old55.5–90h notcurrentestimate | Huy coordination+Hoàng; project authority if dates change | Milestonecapacity | NEEDS_COORDINATION | CanonicalROADMAP/current Git |
| OD07 | Exact-source evidence | OldrawmanifestshashOK; new B raw 175 missing; final C/D/G5 missing | Applicable exacthead reports vs unacceptableprose/mixedscope | Collectnewuniquerunsafterintegration; preserve old failures | Ownerdeliverable+reviewer | C06 / D06 /G5/G6 | PARTIALLY_RESOLVED; NEW_EVIDENCE_PENDING | Evidence/reconciliation audit |
| OD08 | Freeze/minimum/claim boundary | No reviewed freeze/official AFTER group | Freeze only after all gates; minimumNOT_METlimitedreport if shortfall | Keep canonical rule, record real freeze/minimum decision later | Huy freeze/run owner/Hoàng review | G507/G6/G7 | CONSTRAINT_RESOLVED; ACTUAL_RECORD_PENDING | ROADMAP/GIT_WORKFLOW, G6 runbook |
| DR01 (discrepancy, not approval) | PR7 merge versus older local tracker | Latest remote245eed6 records B09 DONE with accepted project-owner confirmation; local tracker older | Preserve existing record and source scope | Reconciled from actual published decision; do not extend PR7 exception to C | Huy owner/Hoàng reviewer | B09 predecessor no longer missing on remote | RESOLVED_BY_EXISTING_RECORD | CP3 observed-source/docs/phase2/TASK_TRACKER.md |

**Decision basis OD01/A03:** Bùi Công Huy xác nhận hai nội dung này trực tiếp trong cuộc hội thoại ngày 04/12/2026 và chấp thuận nghiệm thu các task G4-A-01…08 nếu từng acceptance criterion có evidence đầy đủ. [TASK_TRACKER](../phase2/TASK_TRACKER.md) ghi kết quả đối chiếu từng task và M2. Lần đo đầu `0 ns`/connection `0` vẫn là invalid measurement; chỉ corrected run được dùng cho ngưỡng. A08 full run trên A source và PR #9 CI trên integrated source không thay official G5 verification.

Các đoạn lịch sử còn ghi OD01/A03 `PENDING` là trạng thái tại thời điểm cũ, được thay thế bởi decision basis trên. Quyết định này không đổi ADR-001, production code hoặc API contract.



## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

Snapshot lịch sử tại thời điểm ghi; trạng thái hiện hành của G4 và OD01/A03 nằm ở bảng đầu tài liệu và `TASK_TRACKER.md`.

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## CP3 — snapshot trước human decision, SUPERSEDED cho acceptance state

**BLOCKED_EXTERNAL — thiếu reviewer approval/accepted C handoff record; không phải C chưa merge.** Local main và cached origin/main giữ `553e9fc35c6509f7980d8749931a00402bbc375b`; live remote main `245eed60314e270817459235d09be359ea44c758` đã merge PR #8 lúc **2026-12-02T13:40:21Z**, C head `0e8f9d015acd39582e4ac7523132fee6789a3090`. Ancestry A `f81378c` → A+B `553e9fc` → C `0e8f9d0` → remote main `245eed6` được kiểm exit 0 trong isolated bare repository. Không fetch/update refs hoặc checkout trong workspace đang dùng.

Hai CI runs **46892404047 / 46893357420** trên đúng C head đều **193/193 PASS**, 0 failures/errors/skips, BUILD SUCCESS (Architecture7/AuthIntegration8/concurrency61/NOWAIT4/query8; size1/5/20/50 đều3 SELECT/3 statements/0 collection fetch). Đây là **CI-observed C-head evidence**, không new local test run, không D-integrated/G5 evidence, không raw XML package hoặc approval. C01…06 source có đủ commits; latest tracker vẫn TODO; C07 IN_REVIEW dù merge đã có. PR8 reviews=[], comments=[], reviewDecision rỗng; không tìm thấy alternative approval trong latest tracked C06/C07 records. Không suy merge/CI thành acceptance.

Latest tracker trên remote main đã ghi **B09 DONE** với project-owner confirmation Hoàng approved PR7; GitHub review metadata được waived riêng cho PR7 theo record đó. Đây là existing decision, không approval do AI tạo và không áp dụng cho C. CP2 26/26 và B-R01 FIX_CONFIRMED_BY_TEST giữ đúng scope cũ.

D worktree vẫn base `b10fbe6`, dirty terminal denyAll + untracked FailClosedAuthorizationTest; detached CD worktree giữ nguyên. D05 patch SHA256 `19848a4b0d4902c4fde8654ad88ae489603dac54ad43c7f110f7a6bf22a35c3f` đúng provenance, **git apply --check exit0** trên bản sao AuthIntegrationTest từ `245eed6`, **không apply**. C giữ D-owned JSON scope method; sáu A/B shared source/test blobs kiểm tra khớp CP2 source. Đây là static compatibility, chưa D runtime integration.

**Owner actions:** Huy cung cấp/đối soát C05/C06 handoff và actual C reviewer decision (nếu ngoài GitHub, ghi authorized decision basis như policy cho phép), reconcile C07 merge/status qua quy trình chính thức; Hoàng thực hiện review từ exact source/CI và ghi human decision, không để AI tự approve. Sau gate: bảo toàn D changes, dùng đúng `245eed6` hoặc successor đã revalidated; CP4 D05 → CP5 D06/review. Không tự rebase/commit/push/merge. CP6–8 còn chờ D review/merge, official G5, freeze/AFTER và acceptance thật.

Evidence: [source/patch checks](Evidence/cp3-20261202T140351Z/readiness-source-checks.json), [PR8](Evidence/cp3-20261202T140351Z/PR8.json), [CI metadata](Evidence/cp3-20261202T140351Z/CI-46893357420.json), [CI excerpts](Evidence/cp3-20261202T140351Z/CI-46893357420-test-excerpts.json), [latest tracker snapshot](Evidence/cp3-20261202T140351Z/observed-source/docs/phase2/TASK_TRACKER.md), [SHA256SUMS](Evidence/cp3-20261202T140351Z/SHA256SUMS). Các prose/snapshot 8d4dc39/C chưa merge hoặc B09 pending trong phần trước-CP3 dưới đây là **SUPERSEDED**, chỉ còn historical source scope. CP3 không chạy application tests/benchmark, không có source/test/config/schema edits.

## Quy tắc áp dụng

Routine implementation đúng approved scope không cần approval mới từ AI. Actual review/task acceptance phải có người/decisionbasis/date/evidence; recommendation không tạo APPROVED. PR6 exception chỉ chốt A09/B07/B08 theo phạm vi một lần; OD01/A03 được Huy chấp thuận riêng ngày 04/12/2026 ở đầu tài liệu, không suy thành waiver cho C/D/PR7 review. UC18 giữ CUSTOMER+EMPLOYEE nguồn đã duyệt; không đưa AI chọn policy mới. Nếu actual unknown cycle cần cross-owner refactor/security bypass, dừng và mở review ADR thay vì sửa rule.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Open Decision Register — hardening01/12/2026

## Current decisions under user exception

OD01 remains HUMAN_APPROVAL_PENDING, but user explicitly authorizes provisional <1000ms contender/>3000ms holder target and technical successors. Corrected A03 measurement and fullA regression pass; SQL NOWAIT,typed translation,rollback and HTTP proven. OD02 test-only gateway scope locally verified,production Cart/Food/admin/Order conflict verification now also done; official scope acceptance still Huy. OD03 observer technically verified BEFORE and AFTER. OD04 B-R01 unchanged externalHuy action. OD05 D sharedAuth patch tested in detachedC+D,not merged. OD06 scheduleHIGH RISK. None of these creates reviewer approval or edits officialADR/workflow.


> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Execution update:** OD03 test-only feasibility có runtime evidence trong [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md); không cần production hook. Initial advice đặt cuối chain không bắt terminal repository interceptor; sửa đặt index0 và chạy lại đúng một lần, lưu cả hai run. OD01 vẫn NEEDS_APPROVAL; A-03 proof scope cần Huy xác nhận tại exit. B-R01 và schedule vẫn mở. Huy acceptance A-01/D-01 là prerequisite độc lập với approval OD01; không gộp chúng thành một approval.

> Source main b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c. Recommendation AI không phải team approval.
> Không tạo ADR mới, không đổi approved architecture/ownership/deadline. Reviewer mọi quyết định theo vai trò bên dưới, status cần cập nhật bằng record thật.

## Quy tắc

Chỉ bắt approval khi approved plan yêu cầu hoặc lựa chọn vượt scope/architecture; routine implementation trong scope không cần vòng xin phép mới. Dependency DONE/accepted evidence theo workflow không tự suy từ docs/code. Khi không đủ approval, tiếp tục task độc lập, giữ NO-GO cho task bị ảnh hưởng.

| Decision ID / task | Question / approved constraint | Options và trade-offs | Recommendation / rationale | Impact correctness/security | Decision owner / reviewer | Required date / blocking | Status |
|---|---|---|---|---|---|---|---|
|OD01 / A-03,A-04,A-05 |Budget fail-fast cụ thể? Hint0/no-wait đã duyệt nhưng không có elapsed threshold số trong requirements/plan |A: lock-attempt<1s,holder>3s,warm connections; rõ cách phân biệt wait-default. B: budget khác có justification/hardware noise. C: chưa chốt thì không accept A-03 |Đề xuất A: t0 sau connection sẵn sàng ngay trước locking statement; capture end-to-end riêng,holder còn giữ tới contender xong,monotonic timer; không lấy future timeout làm threshold. PF20~125 ms là dữ liệu tham khảo |Tránh false PASS khi DB chờ/holder nhả sớm; quá chặt có false failure CPU/GC |Hoàng đề xuất/Huy reviewer duyệt theo plan |01/12 trước A-03;BLOCKING A-03 exit và A-04/05,không block A-01 |NEEDS_APPROVAL — chưa có sign-off |
|OD02 / A-03 |Nếu dialect/hint thất bại? ADR001 cấm silent native/global-timeout/isolation/retry fallback |A:stop và ADR review (approved). B:đổi native/optimistic/atomic SQL (ngoài scope,phải review ADR). C:chấp nhận chờ default (trái contract) |A,đã là approved failure policy; không cần approval mới để dừng gate |Không che contention500 hoặc atomicity failure |Hoàng phát hiện/Huy review ADR,project decision authority nếu đổi ADR |Ngay khi proof failure;BLOCKING affected gate |RESOLVED_CONSTRAINT; app proof vẫn PENDING |
|OD03 / A-01,A-08,G5-03 |Cách tạo deterministic overlap không production hook? Approved new test-only concurrency suite |A:scoped test-only repository interceptor+TransactionSynchronization/connection IDs; expressive nhưng cần verify proxy preservation. B:chỉ HTTP barrier; đơn giản,không đủ tx overlap. C:production hook;vượt scope |A,blueprint trong A test spec; Spring AOP/test spies đã available,PF20 chứng minh primitive independent connections/latches/rollback. Không gọi component capability là app hook verified |B có false assurance,C có production change risk |Hoàng implement test-only/Huy review; nếu cần C phải có explicit owner/architecture approval |Trước A-01 exit;không block bắt đầu test-only A-01,block nếu phải sửa production |LOCAL_RUNTIME_FEASIBLE trong A01-02; observer preservation PASS, C1/C2/C4 actual overlap proven; Huy review PENDING |
|OD04 / B-04…09;review |B-R01 PageRequest.of trong service vi phạm current ArchUnit;approved P1-05 không nới |A:Huy chuyển PageRequest construction về repository wrapper nhận primitive page/size. B:nới rule (trái boundary). C:full refactor port (ngoài scope) |A,giữ ID pagination/query budget/transaction,không sửa A-owned methods; routine owner fix không cần ADR đổi |Architecture regression chắc chắn PF17-B1 failure; không khẳng định query correctness hỏng |Huy owner/Hoàng reviewer |Trước B integration acceptance;BLOCKING B gate/merge,không block A-01 |OWNER_ACTION_REQUIRED; recommendation chưa là accepted patch |
|OD05 / D-05…07;B/C integration |Shared Order/Auth integration? Method ownership/A→B→C→D đã duyệt |A:giữ method-level diffs,C-05 prerequisite rồi final D sau C merge. B:whole-file overwrite hoặc permissive production matcher (cấm) |A,đã approved;context JSON test-only tách production-boundary suite |Tránh mất locks/query changes/Auth persistence coverage/security bypass |Huy điều phối/cả hai review owned methods |Trước mỗi integration;BLOCKING theo tracker |RESOLVED_CONSTRAINT; merge/report prerequisites PENDING |
|OD06 / A/D critical path,G5–G7 |Lịch02/12 merge có khả thi với55,5–90h estimate còn lại? Không tự đổi official dates |A:Huy ưu tiên B-R01/review A,Hoàng A, D test-only trong thời gian chờ;checkpoint01/12. B:đề xuất reschedule với authority. C:giảm acceptance (cấm) |A ngay+điều phối quyết định B nếu forecast không đủ; bỏ polish/run4–5 trước,nêu limitation |Không đổi evidence validity/correctness để kịp giờ |Huy project coordination/Hoàng review forecast;authority nếu đổi dates |01/12 ngay;BLOCKING cam kết lịch,không block code task đủgate |NEEDS_COORDINATION; deadline chính thức giữ nguyên |
|OD07 / review B/C;G5/G6 |Raw evidence thiếu và context chưa integrated? Chỉ cùng source/JAR/protocol mới dùng acceptance |A:archived snapshot raw reports+provenance rồi rerun impacted gates sau integration. B:dùng prose/historical BEFORE thay current acceptance (cấm) |A;PF17/PF21 đã bổ sung độc lập trên snapshots,không declare main integrated |Giữ source identity,failures và baseline/AFTER scope |Huy owner deliverables/Hoàng review evidence |Trước local acceptance/integration/G5;BLOCKING evidence gates còn thiếu |PARTIALLY_RESOLVED: snapshot verified,integrated evidence PENDING |
|OD08 / G5-07,G6 |Freeze prerequisites? All G5 gates/four merges/no P0/same application SHA-JAR |A:chỉ freeze sau allgates. B:freeze theo ngày hoặc template có sẵn (cấm). C:after thiếuminimum thìNOT_MET/reportlimitation |A và C theo roadmap;không cần approval mới cho rule,freeze sign-off thực tế vẫn cần Huy/Hoàng |Không pool mixed SHA/CPU,không official benchmark trước freeze |Huy freeze owner/Hoàng reviewer |04/12 trước AFTER;BLOCKING G6 prep/runs |RESOLVED_CONSTRAINT; actual freeze PENDING |

## Interpretation checkpoint A-03 (không mở thêm task)

A-03 xảy ra trước wiring mutation routes A-04…06. Blueprint A/06 dùng repository thật và test-only transactional gateway/advice mapping, không giả production HTTP path đã lock. Huy reviewer xác nhận evidence scope khi xét A-03 exit. Nếu yêu cầu production mutation HTTP proof ngay A-03, đó là conflict với dependency order cần clarification trước khi đóng A-03; không tự implement successors hoặc đổi approved order. Actual production-route contention vẫn bắt buộc ở A-06/A-08.

## Câu hỏi cần quyết định thực sự

1. Huy reviewer duyệt OD01 với measurement boundary/threshold nào trước G4-A-03? Chưa chốt không chặn A-01/A-02 khi prerequisites của chúng đạt.
2. Huy điều phối xác nhận OD06 checkpoint/forecast và việc cần trình thay lịch chính thức; bộ docs không tự đổi deadline.
3. Huy xử lý OD04 bằng patch thuộc B và cung cấp new-head ArchUnit/query/page reports. Đây là owner action, không yêu cầu Hoàng tiếp quản.

Không có quyết định nào trong bảng cho phép tự mở A-02/A-03 hoặc G5–G7 khi prerequisite chưa DONE/accepted theo workflow. Nếu unknown cycle/permission/instrumentation cần production change phát sinh, thêm record scope cụ thể trước implementation vượt ranh giới.

</details>
