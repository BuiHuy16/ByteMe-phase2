# Final acceptance và requirements audit

## Provisional acceptance audit — not final sign-off

|Area|Actual audit|Official closure|
|---|---|---|
|A source/correctness|164fulltestsPASS;45eligibleC1;C2/C4/rollback/NOWAIT/real409|Huy review/OD01/proofscope/integration pending|
|D source/security|79casesPASS;CD187fullPASS|Dsharedpatch/Cintegration and final A+B+C+D pending|
|Ownership/provenance|A/BmethodchecksPASS;completepatches includeuntrackedtests;oldmanifestsunchanged|Review/commit/PR/merge notperformed|
|B/C dependencies|CachedCcompatibility proven;B-R01 stillpresent|Ownerfix and official integrationrequired|
|Freeze/performance|No officialfreeze/JARminimumAFTERgate|PENDING/INCONCLUSIVE,notPASS|
|Package/submission|No approvedfinalpackage,receipt orincidentclosure|PENDING;no submissionmade|

Current artifacts: [completion](../Evidence/deferred-20261201T103453Z/completion-final.json),[ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Any reviewer change triggers dependenttaskimpactanalysis and re-verification before closure. Coverage means traceability,not official taskcompletion.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-09; reviewer G7-11/G7-12. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Entry và phân biệt completion

Chờ G7-06 README/docs, G7-07 reproduction guide và G7-08 demo/Q&A. Hoàng primary acceptance audit, Huy review; Huy owner final package/submission và Hoàng reviewer. Đợt này chưa đủ entry, không tạo signed checklist hoặc receipt.

| Nhóm kiểm | Bằng chứng bắt buộc | Result hiện tại |
|---|---|---|
|Assignment P1/P2 |18 endpoints/JSON/OpenAPI/layers/auth/Docker/Git; cải tiến dựa assessment và evaluation một hardware group |PENDING final audit |
|Ownership/ADR |Four ADRs accepted, plans, method ownership và A→B→C→D merge records |G3 artifacts có; G4 pending |
|G4/G5 correctness |A locks/NO_WAIT/rollback/C1≥45;B query/page;C architecture/Auth;D18/probe;full/black-box/Docker/cleanup |PENDING integrated |
|Freeze/provenance |Full app SHA/JAR checksum/build/report/locks đúng; after group same treatment |PENDING |
|G6 |Final PASS/NOT_MET minimum,validity/comparability,raw metrics/resources,limitations/four-ADR ledger |PENDING |
|Reports |Architecture/experimental/quality/traceability/diagrams nhất quán; no unsupported acceptance claim |Pre-drafts, final pending |
|Reproduction |Reviewer theo guide build/deploy/test/benchmark inputs/locks,known prerequisites/cleanup |PENDING Huy G7-07 |
|Demo/Q&A |Rehearsal hoặc evidence fallback hoạt động, claims traceable |PENDING G7-08/G7-10 |
|Package |Files mở được,index/links/checksums đầy đủ,no secrets/untracked deliverable bỏ sót |PENDING Huy G7-11 |
|Submission |Approved package đúng deadline09/12,receipt/link verify cả hai |PENDING G7-12/G7-13 |

## Audit procedure

Đọc [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md) từng criterion; thiếu evidence ghi PENDING/INCONCLUSIVE; unmet criterion ghi FAIL, không đổi thành PASS vì deadline. Requirements limitation cần decision/acceptance thật ghi người có thẩm quyền/date/rationale; không chế chữ ký. Minimum NOT_MET không chặn nghĩa vụ báo cáo/nộp nhưng không đạt performance acceptance.

Kiểm link/source/test names trên frozen branch, raw reports/hash, unchanged BEFORE và config locks, no ignored result. Package checksum lúc reviewer kiểm phải trùng artifact submit; ghi timestamp/operator/receipt. Closeout có outstanding risks/accepted limitations và cả hai xác minh. Chỉ thay final acceptance checkboxes khi có record thật ngoài đợt docs này.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.
