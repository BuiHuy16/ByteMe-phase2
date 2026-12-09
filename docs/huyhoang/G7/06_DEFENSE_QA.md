# Defense Q&A — current G7-08 evidence-backed answers

Prepared 2026-12-09T11:00:09.246270+00:00; part of the REVIEW_READY runbook document, **not an actual rehearsal**. Pending acceptance is not hidden. The old questions/answers below are historical snapshots.

| Question | Current answer and evidence scope |
|---|---|
| What is frozen? |Application source780193d and owner-attested JAR75cb655; publication14e5d0f and benchmark repository72a8add are different identities. No new JAR measurement here. |
| Why pessimistic NOWAIT? |Serialize protected stock/cart/order writes with immediate typed conflicts; G5 supplies real overlap/rollback and officialC4 improves37/45→0/45. Finite tests do not prove all interleavings. |
| Did C1 improve100%? |Not from official data: BEFORE/AFTER official0/45; targeted BEFORE6/15uses a different protocol. G5 separately has45eligibleoverlaprounds with0violations. |
| Does checkout get faster? |No. Groupmedianp95/p99increase6.08%/8.23%; rate falls7.43%. Approvedmedian guard still passes; Run3is slower and remains valid. |
| Are409/deadlocks defects? |8/5/11cart-add conflicts are retained; typed409/no5xx is expected handling. No exact deadlock graph or new mandatory defect is established; Huy disposition is pending. |
| Does every DB cost improve? |No. TargetedSELECTdrops4/8/23/53→3/3/3/3, and order-listp95improves24.23%, but fetch-join rows examined increase in two runs. Digest22→3at page20is separate instrumentation. |
| What did ADR-003 measure? |Onecycle/tworeverseimports before; zero after under default architecture rules and preserved Auth tests. Maintenance-time productivity was not measured. |
| Why denial plus controller counter? |403alone could be a missing route. The registered probe and production-controller spies prove invocation0;72matrixcases plus boundary/context checks yield82invocations,81rawJSONrecords. |
| Is default deny total security? |No. It preserves18-operationpolicy and rejects unmatched routes; broader security concerns remain outside this ADR. |
| Why retain AMD and raw C4 labels? |AMD is structurally measured but incompatible with Intel; preserve it outside the group. C4supplementary actor/DB interpretation does not rewrite raw harness labels. |
| What do missing I/O and three runs mean? |MissingI/Ostaysnull with sidecars, not zero. Three runs meet minimum; limited sample/variance does not support strong causal or universal claims. |
| Are20/20ADRcriteria officially accepted? |They are candidate technical PASS in published G6-12. Huy acceptance and owner workflow reconciliation remain pending; no taskDONE is invented. |
| Why can G7-02 proceed now? |Its direct prerequisite is G5-07/M4, alreadyDONE. It is a traceability draft with labelled pending final claims; G6-13is not an added dependency. |
| What remains before submission? |OwnerG6reconciliation/G6-11decision/G6-08/12acceptance→G6-13; G7finalreport+experiment/quality→docs/guide/demoacceptance→G7-09→rehearsal/package→actualsubmissionreceipt. No rehearsal or submission is claimed here. |

See [architecture report](01_ARCHITECTURE_IMPROVEMENT_REPORT.md), [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md), [correctness evidence](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/02_CORRECTNESS_EVALUATION.md) and [remaining reviewer checkpoint](../Reviews/G6-11_G6-13_REVIEW_READINESS.md).

<details>
<summary>Previous preparation snapshots — preserved verbatim</summary>

# G7-08 defense Q&A — current evidence-bound answers

Updated 2026-12-06T16:44:59.450801+00:00. **PERMITTED_PRE_DRAFT_COMPLETE / NOT_REHEARSED / HUMAN_REVIEW_PENDING**. Use with [demo script](05_DEMO_SCRIPT.md) and [architecture pre-draft](01_ARCHITECTURE_IMPROVEMENT_REPORT.md). Current integrated reference2e1d54b; actual G5 package337 verified. Final AFTER numbers/frozen source/rehearsal remain external inputs.

| Question | Prepared evidence-bound answer |
|---|---|
| Why pessimistic locking? | Approved narrow fix serializes current Cart/Food/Order decisions without schema/version migration. Outer transaction retains atomicity. Lock contention causes visible409 and must be evaluated with committed throughput; no claim optimal for all workloads. |
| Does @Transactional alone solve oversell? | No. Stale concurrent reads can both commit logical overconsumption. Real row locks plus same-writer protocol and fresh DB assertions matter. Current C1 stock10/two carts7 yields one order/stock3,45 eligible schedules pass. |
| What proves real overlap? | Distinct transaction-bound JDBC/Hibernate connection IDs; holder after locking query, contender actual NOWAIT SQL and rollback before holder commit; latches and monotonic events. HTTP barrier or sleep alone is insufficient. Exact physical unlock/DB transaction IDs remain unavailable and documented. |
| Actual NOWAIT? | Actual MySQL FOR UPDATE NOWAIT/vendor3572/typed Spring cause, marker rollback/409 CONCURRENT_UPDATE/no-store/no Retry-After; Cart/Food/Order contender4.191/3.516/3.016ms with holders>3200ms. Approved<1000/>3000 threshold is warm repository-call verification, not API SLO. |
| Same cart and admin update? | C2 one order/quantity2/stock8, loser409 and sequentialEMPTY_CART400. C4 absolute assignment permits serial17/20 when both commit; observed scheduled admin commit20/checkout conflict/order0/cart3. Never apply C1 conservation across admin absolute assignment. |
| Rollback versus validate-all-before-mutate? | Unit managed-row tests check no partial mutation before all validation; DB fault tests independently check outer rollback of header/items/stock/cart. A named injected500 is expected rollback proof, not an unexpected concurrency5xx. |
| Does sorted locking forbid every deadlock? | No. Application graph Cart/Order→Food IDs ASC avoids inverse in-scope order, but FK/flush/physical locks can still deadlock. Typed conflict rollback is required. Concurrent CartCRUD/first-cart/distributed coordination are out of approved scope. |
| Why no automatic retry? | No approved idempotency/retry contract; retry could change semantics or hide failure. Current source and event audit finds one contender Food SQL attempt per C1 round. Client can reread then issue a new request. |
| What did two-step fetching prove? | Only ID query paginates; distinct left fetch includes zero-item roots; deterministic reassembly and count preserve scope/page/DTO. Sizes1/5/20/50 each3 SELECT, captured3≤4 and0 lazy collection fetch. This is query efficiency, not measured response-time improvement. |
| Is B-R01 still open? | No: PageRequest construction moved to repository wrapper; business-layer rule unchanged. CP2 and current integrated G5 confirm it. Do not reopen from obsolete prose. |
| What did boundary cleanup change? | Repository-local exceptions preserve causes; Register/Login map to outward service contracts. Current Arch7 has0 reverse dependency/0 cycles; duplicate409/general generic error behavior preserved. No claim whole application became hexagonal or productivity was measured. |
| What does fail-closed mean here? | Existing18 explicit permissions remain; terminaldenyAll blocks unmatched routes. Current D82 includes72 role cases and registered unlisted handler with counter0, anonymous401/valid roles403; invalid bearer401. |
| Why test-only security isolation? | Auth JSON/error fixture needs narrow test-only paths, but the boundary suite must use only production chains. Current context assertion excludes scopeFixturePolicy; no production allow-list was added for probe. |
| Can live403 prove controller was not called? | Not alone. Huy black-box4 unlisted responses demonstrate live denial; separate registered D handler/counter test proves0 invocation. Cite both scopes explicitly. |
| Who may list orders? | Approved source/OpenAPI: CUSTOMER own-scoped and EMPLOYEE; ADMIN has no implicit access. Employee-only README prose is a known documentation issue, not permission to change policy. |
| Is G5 accepted or frozen? | No. Actual local275 tests and45 campaign pass;01/03/06 are REVIEW_READY/NO_FIX_NEEDED tested scope.02/04 technical review recommends approval. Actual human decisions/publication/G5-05/freeze are separate pending gates. |
| What AFTER improvement can be claimed? | No official AFTER metrics yet. Locked BEFORE has3 Intel runs; require compatible runtime/hardware/config/workload/dataset and frozen treatment. Compare per-run statistics, no mixed CPU/SHA or pooled samples. Actual final NOT_MET still requires honest limited reports. |
| How do we recover a demo failure? | Preserve current failed output/source, explain classification and use exact-source sealed evidence fallback. Do not alter expected outcome, edit raw evidence, or repeatedly run until green. |

G7-01/08 preparation is complete on available data; Huy-owned quantitative/reproduction inputs and real rehearsal/approval records are pending. This text is prepared answers, not a transcript or successful rehearsal.

<details>
<summary>Historical pre-draft before independent completion06/12/2026 — superseded current-state claims</summary>

# Defense Q&A bám actual source/evidence

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Có thể trả lời rationale/cơchế/tradeoffs/limitations

**Phạm vi / Task IDs:** Preparedanswersnotrehearsalrecord · G7-08; review G7-10.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Cách bảo vệ kết luận

Mỗi câu trả lời nêu cơ chế, actual source/evidence và giới hạn. Local PASS không official acceptance; source fixed không runtime verified; reportkhôngbịa metric/approval. Referenceschi tiết: [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md), [Aproof](../G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md), [Dcontract](../G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md), [ADRledger](../G6/03_ADR_ACCEPTANCE_MATRIX.md).

## 1. Tại sao chọn Pessimistic Locking?

Race ở cùng Cart/Food/Order cần serialize current-state decisions trong caller transaction; existing MySQL/JPA row locks/hint0 tránh thêm version column và giữ scope migration nhỏ. A đã hiện thực lock graph và actual NOWAIT/rollback proof; trade-off là contention409 và cần đo successful throughput/latency.

## 2. Tại sao không Optimistic Locking?

@Version có thể phát hiện lost update nhưng cần version/schema và conflict timing/retry semantics khác, trong khi approved ADR001 chọn locking. Không khẳng định optimistic kém tuyệt đối; quyết định dựa scope, conflict behavior và evidence của bài toán này.

## 3. NOWAIT thực tế hoạt động thế nào?

Repository PESSIMISTIC_WRITE /hint0 generate FOR UPDATE NOWAIT trên MySQL 8.4.13 trong recorded tests; heldlock contender khác connection nhận vendor 3572, Hibernate/Spring typed failure, outer rollback và409. Annotation đơn lẻ không proof. Corrected A03 elapsed và holder duration có raw JSON; numeric budget vẫn provisionalOD01.

## 4. Vì sao lock ordering cần thiết?

Mọi checkout Cart→Food AS C, cancel Order→Food AS C, admin Food; không application Food→Cart/Order edge trong scope. Input sort phải đi cùng query ORDER BY/generated SQL/plan/observed contention; FK/flush implicit locks vẫn có thể deadlock, không absolute guarantee.

## 5. Tại sao phải khóa Admin mutation?

Admin absolute assignment cạnh tranh checkoutincrement/decrement cùng stock; nếu không cùng Food lock protocol có thể cả hai success nhưng final 7 thay vìserial17/20 trong fixture 10/set20/q3. Current update/delete lock before decision/mutation.

## 6. Validate-all-before-mutate bảo vệ gì?

Batch reserve/release xác minh positive quantity/missing/active/stock/overflow cho mọi row trước thaymanagedstate, tránh partial managedmutation khi later row fail. DB rollback vẫn là layer riêng cho failure sau write/flush/clear; hai proof bổ sung nhau.

## 7. Transaction rollback bảo vệ dữ liệu thế nào?

Unchecked typed failure phải propagate ra Spring outer transaction; saveOrder/items/stock/cart bị rollback cùng nhau. SQLNOWAIT có thể chỉ fail statement, nên test marker write before conflict/fresh DB after rollback cần thiết để chứng minh apptransactionrollback.

## 8. Vì sao409 thay500?

Expectedcontention là conflict với current state, không genericserverdefect. Existing GlobalErrors.lockConflict maps Spring PessimisticLockingFailureException →409 CONCURRENT_UPDATE /no-store/genericmessage. Không map mọi RuntimeException thành 409 hoặc leak DB cause.

## 9. Vì sao không automatic retry?

Noapprovedidempotency/retrycontract, retry có thể đổi actor outcome/sideeffect/snapshot vàchecontention. Client đọc lại committed state rồi request mới. TestmethodwordRetryable không có nghĩa serverretryloop.

## 10. Fail-open và fail-closed khác nhau ở đây?

Authenticated fallback cho mọi valid role vào route mới chưa policy: maintenanceexposure. denyAll mặc định từchối unmatchedroute, yêu cầu explicit reviewed policy; không phải chặn toàn bộ 18 existing operations.

## 11. Tại sao terminal denyAll?

Giữ original matcher order/public roles rồi denyunmatched, production diff nhỏ và executableguard registered probe/counter 0. PermanentADR004decision, không temporaryplaceholderđợiCpermissionAPI.

## 12. Tại sao test-only security policy phải isolation?

LegacyJSON/global error fixture cần 200/500 ngoài Auth nhưng nằm ngoài production matchers. Narrow ScopeSecuritySetup chỉ hai fixture paths trong AuthIntegrationTest giữ test purpose; nếu lọt boundary suite có thể false proof. Unlistedprobe suite dùng actual production chains và registered handler/counter 0.

## 13. Local tests có thay official integration không?

Không: A patch/D patch/C-only/CD different SHA và C/D chưa main. Even 13 published A hash matches, main 3 shared files change dB. Final combined source/gates/real review/merge freeze là additionalcriteria, không cộng isolated PASS counts.

## 14. 45 rounds chứng minh gì?

45 retained eligible attempts cóactualoverlap/distinct transactions/connections/fresh DB và0violations trong recorded fixture/protocol. Không thống kêmọiinterleavings, deadlockimpossibility hay benchmarkimprovement. Fail attempt đủ premise phải giữ trong denominator, không gọiINVALID đểloại.

## 15. B-R01 đã sửa chưa?

Sourcefixyes: ce68896 moves PageRequest construction to repository primitive wrapper; service không Spring Data import vàArchrulekhông đổi. SOURCE_FIX_VERIFIED — RUNTIME_RETEST_PENDING độc lập new head; B08 records 135/175 nhưng raw exacthead 175 chưa có trong inspection. Main B đã merge, review/CI official record separate.

## 16. Shared Auth cần C cung cấp API permission mới không?

Không. AuthenticatedUser /Role/ TokenIssuer /JWT chains có trước C, diff C giữ nguyên. C exception boundary/Auth fixture/Archgates và integrated base là prerequisites D05 / D06; không tạo Permission Service để by pass denyAll.

## 17. Có giảmquery thì latency chắc giảm không?

Không. Two-stepfetchboundsroundtrips và giữ API, nhưng latency/resources/conflicts/hardware cần≥3 valid same-treatmentIntelfrozenAFTER. ADR002queryefficiency khác response-timeimprovementthreshold; 409fastrejectcũngcầnsuccessfulthroughputcontext.

## 18. C cleanup có biến app thành hexagonal không?

Không. Chỉ removehai reverse exception imports/cycle, add repo-local types/service mapping+gates; DTO/entity/layercoupling remains deferred. No measured change-coststudy.

## 19. UC18 CUSTOMER hay chỉ EMPLOYEE?

Approved source/OpenAPI/ADR004choCUSTOMER+EMPLOYEEGETorders, CUSTOMER own-only tại service, noADMINinheritance. Historical employee-onlyprose làdiscrepancy; không tự đổi quyền đểhòaquyết.

## 20. Nếu AFTER thiếu minimum hoặc guard fail?

Preserve invalid/in compatible runs, noCPU/SHApooling; minimumNOT_MET→limited report/performance INCONCLUSIVE vàvẫnbáocáo/nộpđúnghạn. Verified criterion failure ghi FAIL /trade-off, không rewrite threshold.

## 21. Limitations/future work nào còn?

ConcurrentCartCRUD/first-cart, JWTrotation/revocation/deploymenthardening, broad DTO/port ref actor, Foodsearch/index/cache đều ngoài approved scope. Final integration/coverage/approval/performance/package/receipt cần actual inputs; no fake conclusion.

## Finalization / rehearsal

G7-08preparedQ&A complete; finalclaimsreconcileactualG5/G6/frozen inputs, HuyG7-10rehearsalrecordandHoàngreview. No rehearsalwasexecuted/marked PASS in documentation phase. Missingmetricansweris INCONCLUSIVE with exact required input, notinventednumber.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Câu hỏi vấn đáp và câu trả lời có căn cứ

## Questions answered by actual implementation

- Why no waiting human review between tasks? User authorized provisional local successors; every technical prerequisite was checked. Official review/acceptance/merge unchanged and still pending.
- How prove NOWAIT rather than annotation presence? Real Cart/Food/Order repository SQL FOR UPDATE NOWAIT,independentconnections,holder>3.2s,typedMySQL3572→Springfailure,rollbackmarker and real advice409. Initial zero timer was a proxy-observation defect,retained and corrected via getters. Threshold remains provisional.
- Why trust45 rounds? Each retained attempt records actual transaction start/end,distinctconnectionIDs and overlap plus freshDB invariants. None discarded; source patch fixed perrun. This is pre-integration deterministicverification,not officialbenchmark.
- Does denyAll break existingroutes?72approvedoperation/rolecases pass. An old sharedAuth testfixture did rely on fallback; D-owned narrow test-only policy fixes only thatfixture on actualCsnapshot,187fulltestsPASS. The failing Dstandalone result is retained until authorized integration.
- Is all architecture improved? AexistingArchUnit5PASS and C+D7PASS; B-R01 still owneraction. No valid final A+B+C+D claim yet.
- Has performance improved? INCONCLUSIVE without freeze/comparableofficialAFTER/minimum gate; localtest timing is not benchmarkmetrics.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-08; reviewer G7-10. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Vì sao không microservices?

Một nhà hàng, một deployable, hai thành viên; evidence tập trung row consistency/query amplification/exception boundary/security fallback. ADR giữ topology để giảm change surface và isolate treatment. Không có nhu cầu scale-out đã được chứng minh.

## Có transaction rồi vì sao vẫn oversell?

Atomic rollback không serialize hai đọc cùng stock. Stock10, hai request cùng đọc10 và bán7 có thể cả hai ghi3; stock không âm nhưng sum committed14. Cần conservation final DB chứ không chỉ stock≥0. Xem A problem analysis và G2.3 raw evidence.

## @Lock và hint0 có đủ chứng minh NOWAIT?

Không. Provider/dialect có thể xử lý khác. Phải T1 giữ row, T2 transaction/connection riêng, SQL/elapsed/typed exception và HTTP409 khi holder vẫn giữ. Current snapshot chưa proof; nếu ignore hint phải review ADR001, không tự native SQL.

## Food IDs tăng dần có loại mọi deadlock?

Giảm application lock-order inversion; FK/flush/DB implicit locks vẫn có thể deadlock. Typed failure rollback409, no auto-retry. Graph không có Food→Cart/Order và reversed-food tests là gate, không hứa tuyệt đối.

## C1 official BEFORE0/45 thì cải tiến gì?

G2.3 đã tái hiện6/15 ở protocol khác. Official0/45 là observation, không phủ định race. AFTER phải có≥45 overlapping rounds và nêu protocol equivalence; không gọi giảm100% bằng cách so hai denominator/protocol không tương đương.

## Vì sao admin/checkout final20 cũng hợp lệ?

Nếu checkout10−3 commit7 trước rồi admin set tuyệt đối20, final20. Ngược lại admin20 trước checkout thì17. Cả hai success mà final7 là mất admin update. Khi một transaction conflict, phải tính state theo actor đã commit, không áp17/20 máy móc.

## Vì sao không paginate fetch join collection?

Join nhân root theo items có thể làm page sai/in-memory pagination. ADR002 page IDs trước, fetch items không paginate, reorder IDs và count cùng transaction snapshot. Query≤4 là gate; giảm latency10% là claim riêng, không suy từ SQL count.

## Repository exception mapping có thành hexagonal không?

Không. ADR003 chỉ bỏ hai reverse imports/cycle và thêm gates; service vẫn phụ thuộc repository interface/DTO/entity-backed models. Muốn tuyên bố giảm change cost cần evidence khác, hiện không có.

## ADMIN có mọi quyền không? UC18 CUSTOMER được không?

Không role hierarchy. Source/OpenAPI/ADR004 cho CUSTOMER/EMPLOYEE GET orders; CUSTOMER own-only tại service. README/UC18 prose còn EMPLOYEE-only là discrepancy cần reconcile, không dùng để đổi permission trong D.

## denyAll có chặn public Food/Auth không?

Rule terminal chỉ unmatched; matchers hiện hữu giữ. Auth chain path-specific permitAll không có resource-server như protected chain; malformed bearer nuance public Auth/Food có thể khác, regression phải giữ. Public Food wildcard không được thu hẹp trong D.

## Vì sao counter 0 quan trọng?

403 đơn lẻ không chứng minh registered controller bị chặn. Test phải assert handler tồn tại, production chains thật, counter tăng khi handler được gọi và vẫn0 cho anonymous/3 valid roles dưới target policy. Test-only permissive setup JSON suite phải tách context.

## Khi benchmark thiếu Intel runs hoặc cải tiến không đạt?

Giữ evidence/failed attempts; không pool AMD hoặc mixed app SHA. Cuối buffer minimum NOT_MET thì limited report/performance INCONCLUSIVE và vẫn nộp đúng hạn. Guard fail ghi FAIL và trade-offs, không đổi threshold hồi tố.

## Điều chưa giải quyết?

Concurrent cart CRUD/first-cart race, broad clean architecture, food search/index, JWT rotation/revocation và toàn deployment security vẫn deferred. Current AFTER conclusions PENDING. Mọi câu trả lời định lượng cuối phải chỉ đúng source/test/evidence ở RTM.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.

</details>

</details>

</details>
