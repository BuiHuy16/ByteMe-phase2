# Kịch bản demo và fallback

## Local automated rehearsal completed; integrated rehearsal pending

Actual component rehearsal is the recorded A164PASS and D79PASS/CD187PASS,not an interactive integrated-site demonstration. Reproduce using selectedJDK21,isolatedMySQLTestcontainers and unique evidence directory. Never point tests at sharedDB.

```bash
TASK_JDK=/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21
# A worktree: show two carts stock10/q7,one201/one409,stock3,oneorder.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw '-Dtest=OrderConcurrencyIntegrationTest#c1DistinctCartsCannotCommitMoreUnitsThanInitialStock' test
# A worktree: real Cart/Food/admin/Order held-lock HTTP409 and rollback.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw '-Dtest=OrderConcurrencyIntegrationTest#realMutationRoutesMapHeldLocksTo409AndRollback' test
# D worktree:72matrixcases+4registeredunlisted+3invalidBearer.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw -Dtest=FailClosedAuthorizationTest test
```

Expected outcomes above come from [actual recorded run](../Evidence/deferred-20261201T103453Z/completion-final.json). Demo fixtures are committed beforeworkers,barrier/latches prove DB overlap,not simultaneousrequeststart alone. Show stock/order/cart snapshots and SQL/timelineJSON instead of secrets/tokens. Failure fallback: retain original failedrun,identify environment/harness/application cause; use immutable recorded evidence labelled recorded,never claim live success. If actualintegrateddemo unavailable,explain separatebranchscope and requiredfutureintegratedrehearsal.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-08; reviewer G7-10. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Preconditions / ownership

Sau bốn G4 merge, isolated demo DB, known application/JAR/source, seed/fixture do runbook quản lý, token tạm không xuất hiện slide/log. Huy trình query/benchmark và Auth boundaries; Hoàng trình concurrency/security/correctness. Đây là đề xuất phân vai theo ownership, chưa là rehearsal record. Final claims chỉ sau G6 evidence.

| Bước | Thao tác demo | Điều cần chỉ ra | Fallback evidence |
|---|---|---|---|
|1 Context |Hiển thị diagram As-Is/To-Be, four ADR rationale |Giữ layered monolith, scope nhỏ theo findings |Source/G3 decision records |
|2 C1 |Hai CUSTOMER cartq7 stock10; release synchronized checkout trong DB demo |≤1 order, stock3, loser cart intact, expected409/no5xx; final DB thật |Recorded raw rounds/test reports đã verify; không nói live thành công nếu live fail |
|3 C4 |Admin absolute20 và checkoutq3 stock10 |Both success chỉ17/20; conflict thì state đúng committed actor |Raw timeline + final DB + original BEFORE summary |
|4 Rollback/Order |Show forced failure report và same-order cancel/status |Không partial stock/header/items/cart; release once |MySQL integration reports cùng SHA |
|5 Query |Huy list size1/5/20/50 với items, inspect counts/page |BoundedSELECT≤4,3 appSELECT nonempty; output/order/owner unchanged |SQL capture/query-count tests, không dùng demo latency làm benchmark |
|6 Architecture |Huy show reverse imports BEFORE, gate AFTER |0 direction/cycle violations; Auth409 ACCOUNT_CONFLICT preserved |ArchUnit/Auth raw reports |
|7 Security |Hoàng chạy matrix và test-only registered unlisted probe |18/18 policy;3 roles 403/anonymous 401,counter 0 |Surefire + invocation/assertion evidence; synthetic route không deploy production |
|8 Evaluation |Đọc locked BEFORE/AFTER group/status |Same hardware/config/application group; metrics/limits/trade-offs |Nếu NOT_MET nói thiếu minimum, show limited-evidence report |

## Timing và cleanup

Đề xuất10–15 phút, tập trung verified evidence; không chạy official benchmark trong buổi demo. Chạy checks trước, snapshot fixture, cleanup chỉ namespace demo sau buổi; không reset official evidence DB. Nếu live request fail: giữ error, giải thích classification, chuyển recorded evidence cùng frozen SHA; không sửa số liệu hoặc lặp tới xanh trước hội đồng.

## Rehearsal record cần bổ sung

Date/operators/source/JAR, scenario outcomes, elapsed thực tế, fallback used, incident/cleanup, corrections và reviewer. Huy owner G7-10; Hoàng reviewer, không ghi rehearsal pass trước chạy.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.
