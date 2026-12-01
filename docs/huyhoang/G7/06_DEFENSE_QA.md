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
