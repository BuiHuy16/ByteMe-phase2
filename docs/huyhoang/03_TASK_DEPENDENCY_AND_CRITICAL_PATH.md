# Dependency và critical path

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Execution update 01/12/2026:** source base vẫn `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; branch A `feature/g4-a-pessimistic-locking`, D branch/worktree riêng. A-01: 8 tests,5 PASS/3 Expected RED,0 errors/skips sau một lần sửa observer test-only; lần đầu có harness defects vẫn được giữ. D-01:79 cases,76 PASS/3 Expected RED,0 errors/skips. Local state **REVIEW_READY**, Huy review PENDING. Xem [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md). Không mở A-02/D-02; dependency graph/merge order A→B→C→D không đổi.
>
> Schedule: hôm nay 01/12, mốc merge chính thức 02/12/2026 còn một ngày. Vì chưa có A/D acceptance và B-R01 vẫn tồn tại trên cached B ref, forecast là **HIGH RISK**, không cam kết hoàn tất mốc merge. Đề nghị Huy review hai test-first slices trước; owner B sửa architecture boundary song song; chốt OD01/proof scope trước A-03. Không giảm acceptance hoặc sửa deadline.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: G3–G7.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Đồ thị điều phối

Đồ thị dưới là bản rút gọn; toàn bộ cạnh chính xác cho từng task nằm trong [ownership matrix](01_TASK_OWNERSHIP_MATRIX.md). Các cạnh là điều kiện thực thi, không phải chỉ lịch hẹn.

```mermaid
flowchart TD
    G3["G3-04 DONE"] --> A1["A-01 → A-02 → A-03"]
    A1 --> A4["A-04 locked cart"]
    A1 --> A5["A-05 batch Food"]
    A4 --> A6["A-06 → A-07 → A-08"]
    A5 --> A6
    A6 --> BR["Huy B-07 cross-review A"]
    BR --> AM["A-09 merge"]
    G3 --> BD["Huy B-01…06"]
    BD --> BM["B-08 rebase → B-09 merge"]
    AM --> BM
    G3 --> CD["Huy C-01…06"]
    CD --> CM["C-07 rebase/merge"]
    BM --> CM
    G3 --> D["D-01 → D-02 → D-03/D-04"]
    D --> DS["D-05 shared integration"]
    CD -->|"C-05 complete"| DS
    DS --> DG["D-06 C+D gate"]
    CD -->|"C-06 complete"| DG
    DG --> DM["D-07 rebase/merge"]
    CM --> DM
    DM --> G5["G5-01…06 → G5-07 freeze"]
    G5 --> G6["G6 prep → attempts → buffer → G6-10"]
    G6 --> EV["G6-11 / G6-12 → G6-13"]
    DM --> PD["G7-01/G7-08 pre-draft"]
    G5 --> TD["G7-02 traceability"]
    EV --> FINAL["G7 final → acceptance → package → submission"]
    PD --> FINAL
    TD --> FINAL
```

## Điểm chặn và song song

A-04/A-05 được tách sau A-02/A-03 nhưng cùng Hoàng làm nên không giả định giảm một nửa effort. D test file riêng không cần B/C implementation; shared Auth block phải đợi C-05 theo tracker, final rebase chờ C merge. Approved D prose có chỗ nói sau C merge trong khi task D-05 chỉ yêu cầu C-05: có thể chuẩn bị patch sau C-05, chỉ tích hợp cuối sau C merge, không tự đổi prerequisite.

A-09 cần A-08 và B-07; B-07 cần A-08, không phải B merge, nên không có cycle. G5-06 mở khi đủ bốn merge, sửa ngay khi verification phát hiện lỗi, không đợi toàn bộ G5 xong. G7 pre-drafts hiện tại là PLANNED tài liệu hỗ trợ theo yêu cầu người dùng; chưa thực thi hoặc hoàn tất G7 task có dependency chưa đủ.

Critical path sau snapshot: A NO_WAIT → A implementation/gate/cross-review → A merge → B rebase/gates/merge → C rebase/gates/merge → D rebase/gates/merge → G5 freeze → AFTER prep/attempts/buffer → evaluation → final package. Một failure P0 chặn downstream; deadline giữ nguyên theo [roadmap](../phase2/ROADMAP.md).

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Hardening01/12 — dependency validation và ready frontier

Re-extract69 taskrows/123dependencyedges,khôngunknownTaskID/cycle. READYfrontier primary chỉA-01,D-01 vìG3-04DONE;A-02/A-03 khôngREADY khiA-01/A-02 chưaaccepted. OD01budgetapproval chỉblock A-03 exit/A-04/A-05,không lùi approvalG3 hoặc chặn viếtA-01 test. RawB/Csnapshot proof không tự sửaTODO/mergeprerequisite. Xem [69-taskmatrix](05_IMPLEMENTATION_READINESS_GATE.md);mergeA→B→C→D giữ nguyên. Công việcreviewread-only/soạntestfixture có thểchuẩnbị song song,không đồngnghĩa successorimplementationđược mở gate.
