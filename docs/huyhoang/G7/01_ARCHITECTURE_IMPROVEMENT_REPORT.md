# Báo cáo cải tiến kiến trúc

## Actual implementation report — local pre-final draft

AF01/AF02/AF04 are addressed on A feature: checkout locks Cart before materializing its item snapshot; Food IDs are sorted and loaded once using PESSIMISTIC_WRITE/hint0; validate every Food before mutation. Reservation/release use one caller transaction. Cancel/confirm/status lock Order; cancellation groups duplicate Food quantities with overflow-safe addition. Admin update/delete use the same Food lock protocol. Success DTO snapshots and role/ownership semantics remain unchanged. GlobalErrors already mapped actual translated failures to409 CONCURRENT_UPDATE/no-store; no broad exception mapping or retry was added. OpenAPI removes obsolete Phase1 no-lock statement.

AF10 is addressed on separate D branch by one terminal rule change.18×4 rolecases preserve policy; registered unlisted route denies anonymous401 and each authenticatedrole403 with controller0. No new productionroute/permission/schema/isolation/dependency.

Evidence: [A full164PASS](../Evidence/deferred-20261201T103453Z/A08-full-regression.json),[45overlapC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[D/CD results](../Evidence/deferred-20261201T103453Z/completion-final.json). Actual same-cart baseline500 is replaced by409 while laterrequest retains400 EMPTY_CART; admin20/checkout3 no longer produces invalid-success final7 in deterministicC4. These observations are scoped to recorded tests,not proof of everyinterleaving.

Trade-offs: exclusive locks create contention rejection; latency/conflict rate under officialload not measured. CartCRUD/first-cart races remain outofscope. Batch queryplan observed PRIMARY/range/no-filesort on fixtures,not a universal optimizer guarantee. Local architecture tests pass,while B-R01 still blocks valid integrated acceptance. DsharedAuth fixture patch tested only in CD. Freeze/benchmark/review pending; topology remains layeredmonolith.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-01, G7-03; G6-12. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Mục tiêu và bối cảnh

ByteMe phục vụ một nhà hàng, Java 21/Spring Boot3.5.16/MySQL8.4, layered monolith. Phase2 cải tiến thuộc tính chất lượng dựa trên evidence và so sánh một cấu hình phần cứng theo P2-01…04. Không có evidence cần microservices, broker hoặc distributed cache. Bản này có phân tích rationale/implementation gap thật, chưa là final report được nghiệm thu.

## As-Is quan sát tại snapshot

Controller→service→repository/entity; service giữ transaction; JWT/roles ở hai security chains. Checkout đọc cart, reserve từng Food theo read–modify–write, save OrderItem snapshot, clear cart. `@Transactional` giữ atomicity nhưng không serialize competing writers. Order list root page rồi mapper chạm lazy items, phù hợp N+1 observed BEFORE. Auth adapter import hai service exceptions tạo reverse boundary. Security unmatched routes chỉ cần authenticated. Source baseline executable tree không diff với application SHA510f641… trên src/POM/Docker/Compose/scripts trong Git diff đã chạy; đó là code identity, không current runtime pass.

## Evidence khiến chọn bốn lát thay đổi

- Consistency: G2.3 C1oversell6/15 và admin12/15; official Intel admin37/45. Same-cart dữ liệu đúng nhưng server-error1/45 là guard. Hai protocol C1 khác nhau, không xóa hoặc pool observations.
- Data access: G2.3 capturedSELECT4/8/23/53 cho1/5/20/50 Orders; latency đơn request diagnostic không là official benchmark.
- Maintainability: Auth adapter hai reverse imports, một service↔repository cycle; main ArchUnit chưa chặn hướng này/cycles.
- Security/modifiability: authenticated fallback khiến route mới quên matcher được mọi valid role qua; không khẳng định production exploit hoặc18 endpoint hiện tại sai quyền.

Nguồn: [G2.3 concurrency](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md), [query](../../phase2/evidence/g2.3/2026-11-19/query/summary.md), [Intel BEFORE](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md), ADR findings AF-01/02/03/07/10.

## To-Be đã duyệt và implementation trace

| ADR | Tactic và rationale | Actual snapshot / bước còn thiếu |
|---|---|---|
|001 |Pessimistic row locks, Cart/Order→FoodASC, no-wait0; ít migration hơn optimistic version, snapshot nhất quán hơn custom atomic SQL riêng |Main chưa locks/batch; Hoàng A thực hiện và chứng minh MySQL hint/rollback/409 |
|002 |ID page → nonpaginated left-fetch items → deterministic reorder → count cùng read-only transaction; không paginate collection join |B branch đã có methods/list assembly và tests; chưa main, raw evidence/rebase/merge pending |
|003 |Repository-local exceptions rồi service mapping, ArchUnit direction/cycle; giữ narrow scope thay refactor ports/models rộng |C branch có code/tests; main vẫn reverse imports; raw review/integrated gate pending |
|004 |Terminal denyAll, explicit roles/public không đổi; route mới fail-safe |Main vẫn authenticated fallback; Hoàng D test matrix/probe/Auth shared integration pending |

Chi tiết source/task/test/evidence ở [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md); diagrams tách rõ observed/planned ở [architecture diagrams](02_ARCHITECTURE_DIAGRAMS.md).

## Correctness và evaluation method

A kiểm serial outcomes/stock conservation/order-cart atomicity và no-wait typed409, C1≥45 overlapping rounds. B kiểm query≤4 và page/owner/items/total không đổi. C kiểm0 reverse/cycle và Auth error contract. D kiểm18/18 policies, unlisted3 roles 403/anonymous 401/counter 0. Official W1/W2/W3 trên≥3 valid Intel same-treatment runs mới so latency/query/resource trade-offs. [Acceptance ledger](../G6/03_ADR_ACCEPTANCE_MATRIX.md) giữ thresholds; current AFTER results đều PENDING/INCONCLUSIVE.

## Trade-offs và technical debt còn lại

Locks tăng contention/conflicts, không có idempotency/retry contract; phải đọc committed throughput và conflict rate cùng latency. Two-step fetch thêm queries/helpers và root multiplication theo item cardinality; memory/rows telemetry vẫn cần. Repository exceptions thêm mapping nhưng không biến toàn hệ thống thành hexagonal. DenyAll cần developer khai báo matcher/test khi thêm route; wildcard public Food/Auth path semantics giữ nguyên theo scope.

Deferred: concurrent cart edits/first-cart race, DTO/entity coupling/OrderService hotspot, full schema migration lifecycle, food search/index optimization, JWT rotation/revocation và deployment hardening khác. Không suy kết quả boundary nhỏ thành bảo đảm production security hoặc mọi interleaving.

## Finalization sau evidence — PENDING

Điền bốn merge SHAs, frozen application/JAR, G5 reports, G6 minimum PASS/NOT_MET, per-ADR criterion results, W1/W2 resource/latency/conflict/throughput comparisons, limitations và reviewer decision. G7-03 chờ G7-01/G7-02/G6-12; không kết luận “cải thiện đã đạt” tại snapshot này.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.
