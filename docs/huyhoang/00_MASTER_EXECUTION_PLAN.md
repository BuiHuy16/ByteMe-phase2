# Kế hoạch thực thi tổng thể

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Execution update 01/12/2026:** source base vẫn `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; branch A `feature/g4-a-pessimistic-locking`, D branch/worktree riêng. A-01: 8 tests,5 PASS/3 Expected RED,0 errors/skips sau một lần sửa observer test-only; lần đầu có harness defects vẫn được giữ. D-01:79 cases,76 PASS/3 Expected RED,0 errors/skips. Local state **REVIEW_READY**, Huy review PENDING. Xem [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md). Không mở A-02/D-02; dependency graph/merge order A→B→C→D không đổi.
>
> Schedule: hôm nay 01/12, mốc merge chính thức 02/12/2026 còn một ngày. Vì chưa có A/D acceptance và B-R01 vẫn tồn tại trên cached B ref, forecast là **HIGH RISK**, không cam kết hoàn tất mốc merge. Đề nghị Huy review hai test-first slices trước; owner B sửa architecture boundary song song; chốt OD01/proof scope trước A-03. Không giảm acceptance hoặc sửa deadline.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: 30 primary + 39 reviewer.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Mục đích và phạm vi

Hoàn thiện nhiệm vụ của Hoàng theo dependency và acceptance đã duyệt; khảo sát30/11 chỉ viết tài liệu, chưa triển khai application hay chạy benchmark/test. Nguồn quyền hạn: [AGENTS](../../AGENTS.md), [tracker](../phase2/TASK_TRACKER.md), [workflow](../phase2/GIT_WORKFLOW.md), [ADR/G3.2–G3.5](../phase2/03_ARCHITECTURE_DECISIONS.md). Yêu cầu đợt này cho phép khảo sát rộng hơn quy tắc đọc tối thiểu của AGENTS, nhưng chỉ ghi `docs/huyhoang/`.

## WBS và thứ tự thực hiện

| Gói việc | Task | Hoạt động và checkpoint | Effort dự kiến của Hoàng |
|---|---|---|---|
| Đối chiếu G3 | G3-02, G3-04 | Xác nhận approval/publication từ Git; không làm lại công việc DONE | 0,5–1 giờ |
| A tests và khóa | G4-A-01…03 | Failing MySQL tests → repository locks → NO_WAIT proof; Huy review budget và typed exception | 8–12 giờ |
| A nghiệp vụ | G4-A-04…06 | Locked snapshot → batch reserve/release → mutation integration; unit + rollback assertions | 10–16 giờ |
| A gate/merge | G4-A-07…09 | Contract, targeted và full existing regression theo plan A; Huy cross-review G4-B-07; merge A đầu tiên | 5–8 giờ |
| D độc lập | G4-D-01…04 | BEFORE source/test → denyAll → 18×4 policy cases → unlisted route | 5–8 giờ |
| Review B/C | G4-B-01…09, G4-C-01…07 | Review branch code đã có; đòi raw evidence, preserve A, kiểm gate sau rebase | 4–7 giờ |
| D integration | G4-D-05…07 | Chờ C-05/C merge, giữ shared ownership, chạy C+D, merge cuối | 3–5 giờ |
| G5 | G5-01,03,06; review 02,04,05,07 | Full integrated regression + ≥45 C1 overlapping rounds; phân loại/sửa blocker; freeze | 8–14 giờ + thời gian fix chưa biết |
| G6 | G6-08,12 + review | Hỗ trợ incident; đánh giá bốn ADR theo evidence; Huy chạy official benchmark | 4–7 giờ, incident phát sinh riêng |
| G7 | G7-01,02,03,05,08,09,13 + review | Hoàn thiện pre-draft theo evidence, demo, nghiệm thu và hỗ trợ nộp | 8–12 giờ |

Ước lượng là engineering estimate, không phải cam kết lịch hoặc số giờ đã làm; khoảng 55,5–90 giờ và thời gian chờ/incident. Không tính thời gian official sessions do Huy vận hành. Không cộng song song hai việc cùng cần Hoàng như hai người độc lập.

## Lịch, critical path và phối hợp

Ngày hiện tại 30/11: A-01…05 và D-01…03 đã qua hạn kế hoạch nhưng ở main vẫn TODO/chưa có implementation tương ứng. Approval chỉ publish 28/11 dù lịch bắt đầu G4 25/11. Còn khoảng hai ngày đến mốc bốn merge 02/12; lịch rất rủi ro so với effort trên. Không có cơ sở cam kết kịp hoặc tự đổi deadline.

Đề xuất: ưu tiên A-01→02→03 ngay; đặt NO_WAIT proof là quyết định go/no-go đầu tiên. Hoàng làm D test độc lập trong khoảng chờ review/môi trường A, Huy giữ B/C và review A. Ngày 01/12 đối chiếu gates thật; nếu chưa đạt, báo điều phối ảnh hưởng M2→M4→G6, giảm polish/run 4–5, bảo toàn tests và acceptance. Ngày 02/12 merge tuần tự A→B→C→D khi đủ evidence; không merge theo đồng hồ. Giữ freeze 04/12 chỉ khi đủ G5. Nếu thiếu ≥3 valid Intel AFTER runs sau buffer 08/12, ghi NOT_MET và hoàn thành báo cáo giới hạn/nộp 09/12.

## Chiến lược test-first và evidence

1. G4-A lưu failure chứng minh race/thiếu lock trước implementation; dùng hai transaction/connection thật, latch/barrier, final DB reads từ transaction mới. Xem [test specification](G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md).
2. Chứng minh hint `0` trước orchestration; nếu bỏ qua hint, mở lại ADR-001, không tự native SQL hoặc thay timeout DB.
3. G4-D lưu source BEFORE và fail synthetic proof; sửa duy nhất fallback, rồi chứng minh 18×4 policy cases; không sửa persistence tests thuộc C.
4. Gate A unit/web/MySQL rồi regression theo plan; gate D security/Auth/ArchUnit; gate B/C do Huy cung cấp và Hoàng review. G5 full suite dùng SHA chứa đủ bốn merge.
5. G6 dùng frozen application/JAR, exact benchmark locks và comparable Intel group; source tests không thay thế runtime evidence. G7 kết luận chỉ khi các evidence slots có thật.

## Definition of Done và documentation order

DoD từng task = deliverable + toàn bộ acceptance gốc + dependencies đủ + source/test/evidence cùng SHA + review/decision basis hợp lệ + merge nếu task yêu cầu. [Gap cards](02_CURRENT_STATE_AND_GAP_ANALYSIS.md) giữ acceptance nguyên văn để tránh bỏ gate. Documentation coverage không tương đương DoD.

Thứ tự đọc/duy trì: discovery → ownership → gap → dependency/risk → A/D runbooks → cross-review → G5 → G6 → G7 → evidence index/RTM. Sau mỗi review cập nhật evidence pointer và limitations; không sửa nguồn chính thức trong khảo sát30/11.

## Công việc chờ người khác

A-09 chờ Huy G4-B-07. D-05 chờ C-05; D-06 chờ C-06; D-07 chờ C-07. G5 chờ bốn merge; freeze do Huy owner. G6-12 chờ Huy G6-10, G5-02 và G5-01. G7-05 chờ báo cáo thực nghiệm G7-04; G7-09 chờ README/guide/demo; hỗ trợ nộp chờ G7-11. Không tiếp quản implementation B/C.

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Checkpoint mới từ branch review

B-R01: branch B đưa PageRequest vào service, trái existing ArchUnit boundary. Huy cần chuyển PageRequest construction về repository wrapper, rerun ArchUnit/query/page tests trước acceptance B. Xem [finding](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md); Hoàng không sửa code B trong đợt tài liệu.

## Hardening01/12 — plan cập nhật và checkpoint thực thi

Preflight đã hoàn thành:compile/test-compile exit0,main 90/90 pass vớiisolatedMySQL;B 26/1architecturefailure,C39 pass,BEFOREtestREDđãcapture. EnvironmentG4dev sẵn sàng khi chọn task-localJDK21;default Java17không dùng. Đọc [readiness](05_IMPLEMENTATION_READINESS_GATE.md) trước mỗi task;A-01 vàD-01READYtest-only,B 01/C01review-only cóconditions,cácsuccessorsblocked đúngtracker. Không có overallREADY cho69 tasks.

Critical path hiện tại:preflight→A-01→A-02→A-03 actualappNO_WAIT+OD01approval→A-04/A-05→A-06→A-07→A-08→HuyB-07 review→Amerge→HuyB-R01fix/rebase/gates/merge→Crebase/gates/merge→Dsharedcontext+gates/merge→G5/freeze→G6→G7. D-01…04 mớitest/fallback có thể làm trên file riêng khi gate mỗi bước đủ;D-05 không bắt đầu trước C-05,finalD vẫn sauCmerge.

Ngày01/12,officialtargetmerge02/12 là ngàymai;A/Dsource chưa có,55,5–90h estimatedHoàng còn vượt availability thông thường1–2ngày. Không có cơ sở cam kết lịch cũ;Huyđiều phối ngay B-R01/reviewA,Hoàngưu tiênA-01/02/03;Dtest-only tận dụng chờ review/runtime nhưngkhông giảparallelcapacity hai người cho Hoàng. Checkpoint cuối01/12:actualA-03 status/budget/requiredremainingeffort +B-R01patch/Cevidence;forecastM2→M4→G6/09-12submission và trình authority nếu cần thay dates. Không tự đổi deadline/cắtC1 rounds/security/query/regression hoặcminimum3runs;polish/run4–5 là ưu tiên giảm trước.

[Playbook](07_CODING_EXECUTION_PLAYBOOK.md) chứa8codingprompts không tựexecute;taskG5–G7 cóinput/output/recovery rõ. [Decisionregister](06_OPEN_DECISION_REGISTER.md) táchapprovedfailurepolicy khỏiapprovalbudgetchưa đủ. Reviewercheckpoints vàraw artifact collection bắt buộc giữ theo trước;snapshotpreflight không thay integratedacceptance.
