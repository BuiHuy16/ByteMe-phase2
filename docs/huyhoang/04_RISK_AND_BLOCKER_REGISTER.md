# Risk, blocker và discrepancy register

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Execution update 01/12/2026:** source base vẫn `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; branch A `feature/g4-a-pessimistic-locking`, D branch/worktree riêng. A-01: 8 tests,5 PASS/3 Expected RED,0 errors/skips sau một lần sửa observer test-only; lần đầu có harness defects vẫn được giữ. D-01:79 cases,76 PASS/3 Expected RED,0 errors/skips. Local state **REVIEW_READY**, Huy review PENDING. Xem [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md). Không mở A-02/D-02; dependency graph/merge order A→B→C→D không đổi.
>
> Schedule: hôm nay 01/12, mốc merge chính thức 02/12/2026 còn một ngày. Vì chưa có A/D acceptance và B-R01 vẫn tồn tại trên cached B ref, forecast là **HIGH RISK**, không cam kết hoàn tất mốc merge. Đề nghị Huy review hai test-first slices trước; owner B sửa architecture boundary song song; chốt OD01/proof scope trước A-03. Không giảm acceptance hoặc sửa deadline.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: G4-A, G4-D, G5–G7 và review B/C.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Quy ước

BLOCKED của assessment nghĩa prerequisite chưa có tại snapshot; không ghi đè status TODO chính thức. Rủi ro không mặc định là lỗi đã tái hiện. Mỗi mục cần owner theo dõi; next review đề xuất 01/12/2026, hoặc ngay khi có evidence mới.

| ID | Quan sát / trigger | Tác động | Owner xử lý | Hành động / điều kiện đóng |
|---|---|---|---|---|
| R01 P0 | Main chưa có A/D, merge hạn 02/12 | Chặn B/C/D final integration và G5 | Hoàng, Huy điều phối | A tests/NO_WAIT trước; checkpoint 01/12; báo lịch thực tế, không giảm gate |
| R02 P0 | Hint no-wait chưa có runtime proof | ADR-001 có thể không khả thi theo dialect | Hoàng; Huy review | T1 giữ row, T2 đo SQL/elapsed/typed error; fail thì mở lại ADR, không native fallback |
| R03 P0 | Barrier HTTP không bảo đảm transaction overlap | C1 0 violation có thể false assurance | Hoàng | Test-only observation hook/latches và timeline transaction; 45 rounds có overlap evidence |
| R04 P0 | Raw B/C run reports chưa được xác minh độc lập | Không đủ review, D shared gate chưa mở trên main | Huy cung cấp, Hoàng review | Export immutable Surefire/logs cùng branch SHA; targeted integration sau rebase |
| R05 High | Shared Order/Auth imports/setup | Merge làm mất locks hoặc persistence tests | Cả hai theo method owner | Small diff, review theo method, prior-workstream impacted gates |
| R06 P0 | Không có G5 integrated report/freeze | Official AFTER chưa được phép bắt đầu | Huy freeze, Hoàng verification | Bốn merge + zero P0 + reports + application SHA/JAR checksum |
| R07 High | Kaggle có thể ra AMD hoặc thiếu telemetry/reset | Không đủ comparable Intel group | Huy; Hoàng incident support | Classify từng attempt, retain failures, fresh session/buffer 08/12 |
| R08 P0 | Code đổi sau freeze | Evidence khác SHA không gộp được | Huy điều phối, Hoàng review | SHA mới, regression/freeze và rerun treatment group theo workflow |
| R09 High | 409 tăng, latency giảm do reject nhanh | Performance claim gây hiểu sai | Hoàng correctness, Huy benchmark | Báo conflict/error rate, committed throughput, latency riêng; không chỉ p95 |
| R10 Medium | Cart CRUD concurrent checkout, C5, distributed coordination ngoài scope | Dễ tuyên bố consistency quá rộng | Hoàng | Nêu limitations trong report/demo; không mở implementation scope |

## Discrepancy cần giải thích, không tự sửa nguồn

| ID | Nguồn khác nhau | Phân tích và hướng xử lý |
|---|---|---|
| D01 | ADR/plans cuối checklist còn `[ ]` G3 publication; tracker/roadmap G3-04 DONE | Git xác nhận publication commit và ancestry. Dùng tracker + Git cho gate; checklist cũ là stale. Đề xuất owner sửa nguồn ở change được phép sau này |
| D02 | README/UC18 trong Project KTPM nêu EMPLOYEE; SecurityConfiguration, OrderController, OpenAPI, ADR-004 cho CUSTOMER/EMPLOYEE | Current route policy phải giữ cả hai role; CUSTOMER scoped tại service. Không tự thu hẹp quyền theo README. Huy review reconciliation prose sau này |
| D03 | G1/early G2 nói chưa CI/baseline/runtime; `.github/workflows/ci.yml` và G2 evidence xuất hiện sau | Các assessment là lịch sử có ngày, không phải state hiện tại. CI source tồn tại chưa chứng minh CI run ở snapshot |
| D04 | Main tracker TODO cho B/C; remote branches có code và local gate records | Branch chưa merge, status và evidence khác nhau hợp lệ; không tự DONE hoặc chép branch tracker đè main |
| D05 | Plan D gọi test `sharedJsonRulesAndGlobalErrorsApplyOutsideAuth`; main thực tế `strictJsonIsLimitedToAuthButErrorBodyIsShared` | Dùng tên source thật khi chuẩn bị D-05; không tạo reference tới test không tồn tại |
| D06 | G4 development ghi từ 25/11, approval publish 28/11 | Window bị nén; không ghi rằng implementation trước 28/11 được mở gate bởi quyết định sau đó |
| D07 | Workflow mục 3 cấm rewrite shared history, ví dụ rebase có force-with-lease | Chỉ thao tác theo điều kiện nhánh cá nhân đã phối hợp; đợt docs không rebase/commit/push. Nếu nhánh shared phải chốt cách tích hợp với owner |

## Open decisions

Budget fail-fast NO_WAIT cụ thể phải được team/reviewer duyệt trước runtime test (plan chưa cho số ms); có thể đề xuất 1 giây khi holder còn khóa >3 giây, nhưng đây chưa phải approved threshold. Nếu runtime không hỗ trợ, chỉ lập đề xuất ADR review. Lịch bù cần điều phối quyết định; không sửa deadline trong bộ docs này.

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Finding bổ sung B-R01 — High / OBSERVED

Cached B branch OrderService import/call PageRequest trong Spring Data, trái rule existing ArchitectureTest cấm service→org.springframework.data. Đây là static conflict chưa chạy test. Huy owner xử lý bằng repository wrapper page/size primitive, giữ query shape và rule, chạy ArchUnit+query/page gates; Hoàng review. Xem [review chi tiết](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md). Chặn acceptance B integration cho đến khi có fix/evidence.

## Hardening01/12 — risk disposition mới

| Risk | Kết quả xác minh lại | Còn chặn gì / owner |
|---|---|---|
|Java/toolchain |Default17,tìm được image21 sẵn;task-localexport21/compile90 testpass |Revalidate JDKpath/Docker khi coding;không đổi global;Hoàng |
|Baseline/MySQL readiness |Main90/90actualpass,3MySQLsuites,dynamicdatasourceisolated |Không còn là environmentblocker G4dev hiện tại;không freeze/AFTERproof |
|NO_WAITcompatibility |MySQL8.4.13 raw SQL3572,~125 ms khiholder~3.5s;manualHibernate/Springconversion typed |Apphint/query/outerrollback/HTTP stillpendingA-03;OD01elapsedapprovalHuy |
|Deterministicharness |Scopedtest-onlyinterceptorblueprint,primitiveconnections/latches/rollback verifiedPF20 |Actualrepositoryobserver chưaimplement;A-01 kiểm;productionhook necessity→approvalstop |
|B-R01 |RuntimeArchUnitfail xác nhậnPageRequest.of tạiOrderService.list:88 |Huy fix wrapper,Hoàngrerun/review trướcBacceptance;không blockA-01 |
|B/Cevidence |BEFORE expectedRED+B 26/1 failure+C39 pass cóindependentraw reports |Integratedpostrebaseevidence/sign-off vẫnpending theoowner |
|Sharedfiles |Method-levelmatrix bổ sung trongcross-phasereview |Actualmerges/contextregressions vẫnneedsverification;C/Downership unchanged |
|Schedule |Ngày01/12,merge02/12 so với55,5–90h estimate |Highrisk/coordinationOD06 ngay,Huy owner;không giảmacceptance |

[Hardeningfindings](DOCUMENTATION_HARDENING_REPORT.md) làfindingregister đầy đủseverity/document/source/impact/resolution/approval;[opendecisions](06_OPEN_DECISION_REGISTER.md) làapprovedvsrecommendedstatus. Không biến capability/preflightPASS thànhapplicationacceptancePASS.
