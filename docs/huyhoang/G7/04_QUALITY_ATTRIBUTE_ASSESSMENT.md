# Quality attributes — assessment có giới hạn

## Evidence-based provisional findings

|Attribute|Observed result|Limit / final conclusion|
|---|---|---|
|Consistency|A full164PASS;45actual-overlapC1 rounds0violations/5xx;C2/C4,rollback,cancelrelease testsPASS|LOCAL_VERIFIED deterministicscope; integrated/official protocol pending|
|Performance|BatchFoodlocking query recorded; NOWAIT fail-fast measured|No official AFTER latency/throughput/conflict-rate results;INCONCLUSIVE|
|Security|D79casesPASS;unlistedallrolesdenied/counter0;real JWT Authregression passes inCD|LOCAL_VERIFIED boundary; Dsharedfixture/integration pending; not vulnerability-free claim|
|Maintainability|Business layer uses repository methods,not persistence imports;AexistingArchUnit5PASS,CD7PASS|BPageRequest conflict remains; no measured change-cost/whole-system integrated claim|
|Modifiability|Test-only new registeredroute failsclosed without matcher;explicit policy remains inspectable|Guard behavior verified; no measured feature-development time improvement|

Evidence and patch identities: [completion](../Evidence/deferred-20261201T103453Z/completion-final.json),[campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Review/freeze/benchmark remain pending; no PASS for unmeasured performancecriterion.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-05; G6-12. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Phương pháp

Mỗi kết luận cần requirement/QAS→ADR→test/evidence; không dùng số file tài liệu hay presence annotation làm proof chất lượng. G7-05 chờ G7-03 và Huy G7-04; hiện chỉ assessment methodology/pre-draft.

| Attribute | Baseline và tactic | Response measure / evidence | Snapshot conclusion |
|---|---|---|---|
|Consistency |AF-01/02/04; ADR001 locks/atomic boundary |C1≥45 overlap0 violations, C2/C4 official0/45, no5xx, rollback/final DB |PENDING implementation/runtime |
|Performance |AF-03; ADR002 bounded round trips; ADR001 contention budget |SELECT≤4,size1/5/20/50; W1/W2 median guards; CPU/RSS/GC/DB; successful throughput/conflict |INCONCLUSIVE, AFTER minimum absent |
|Maintainability |AF-07; ADR003 removes reverse exceptions dependency |0 repository→service,0 cycles; default ArchUnit gate, Auth preserved |C branch OBSERVED; integrated result PENDING |
|Security |AF-10; ADR004 fail-safe defaults |18 policies preserved;unlisted3 roles 403,anonymous 401,counter 0;401/403 headers/error |PENDING; không claim tổng thể vulnerability-free |
|Modifiability |ADR003 executable boundary + ADR004 new-route guard |Synthetic change route được deny trước controller; cycles/reverse deps rejected by gate |PENDING runtime/static test results; không có measured change-cost study |

## Phân biệt kết luận

Query efficiency có thể được xác nhận khi SQL counts đủ, kể cả endpoint latency không giảm10%; response-time improvement phải đạt threshold riêng ADR002. Fail-closed mặc định giảm exposure khi thêm route quên matcher, không giải quyết token revocation/role-change lifecycle. Cycle0 chỉ chứng minh direction trong graph được import, không chứng minh toàn kiến trúc tối ưu hoặc thời gian sửa feature giảm.

Nếu AFTER minimum NOT_MET, performance INCONCLUSIVE và báo valid observations/limitations; không tạo official aggregate giả. Nếu một local correctness gate đủ evidence thì nêu pass trong phạm vi protocol/source đó, tách khỏi overall official acceptance.

## Trade-off đánh giá bắt buộc

Locks vs reject/latency; two-step fetch vs memory/root multiplication; exception mapping vs added types; explicit deny vs maintenance effort khi thêm routes. Final report ghi unmet criteria/residual risks và link evidence thay vì mô tả chung “nhanh/an toàn/dễ bảo trì hơn”.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.
