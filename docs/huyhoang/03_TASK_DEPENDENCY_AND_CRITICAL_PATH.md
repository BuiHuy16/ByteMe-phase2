# Dependencies và critical path hiện hành

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Giữ approved predecessor graph và trạng thái integration thực tế

**Phạm vi / Task IDs:** Không xóa dependencies để mở task · 69 tasks.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Graph gốc và actual progress

69 nodes, 123 directed predecessor edges trích tracker; không thêm edge approval mới. A→B đã merge; B sourcefix xongstatic, new runtime/review pending. C chưa main. D05 chờ C05, D06 chờ C06 + D03 /04/05, D07 chờ C07 + D06. G5 vẫn cần cả 4 G4 merge; freeze vàG6/G7 có dependency riêng.

```mermaid
flowchart LR
    G3["G3 approved / published"] --> AB["A then B merged in main553e9fc"]
    AB --> C["C05/C06 handoff and C07 integration pending"]
    C --> D["D05 setup / D06 gates / D07 merge last"]
    D --> G5["Official G5 full +45eligible campaign"]
    G5 --> F["Reviewed freeze SHA/JAR"]
    F --> G6["Huy AFTER / minimum PASS or NOT_MET / evaluation"]
    G6 --> G7["Final reports / review / package / receipt"]
```

## Exact task dependencies

| Task | Canonical dependencies | Remaining official predecessors | Next action |
|---|---|---|---|
| G3-01 | — | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G3-02 | — | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G3-03 | G3-01, G3-02 | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G3-04 | G3-03 | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted |
| G4-A-01 | G3-04 | Không có predecessor chưa DONE trong tracker | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-02 | G4-A-01 | G4-A-01 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-03 | G4-A-02 | G4-A-02 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-04 | G4-A-02, G4-A-03 | G4-A-02, G4-A-03 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-05 | G4-A-02, G4-A-03 | G4-A-02, G4-A-03 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-06 | G4-A-04, G4-A-05 | G4-A-04, G4-A-05 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-07 | G4-A-06 | G4-A-06 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-08 | G4-A-03, G4-A-06, G4-A-07 | G4-A-03, G4-A-06, G4-A-07 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun |
| G4-A-09 | G4-A-08, G4-B-07 | G4-A-08 | Giữ A09 DONE record; A01 …08/M2reconciliation remains owner/reviewer work |
| G4-B-01 | G3-04 | Không có predecessor chưa DONE trong tracker | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-02 | G4-B-01 | G4-B-01 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-03 | G4-B-02 | G4-B-02 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-04 | G4-B-02, G4-B-03 | G4-B-02, G4-B-03 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-05 | G4-B-04 | G4-B-04 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-06 | G4-B-04, G4-B-05 | G4-B-04, G4-B-05 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-B-07 | G4-A-08 | G4-A-08 | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-08 | G4-B-06, G4-A-09 | G4-B-06 | Giữ official DONE; rerun affected gates only when integration/source changes |
| G4-B-09 | G4-B-08 | Không có predecessor chưa DONE trong tracker | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation |
| G4-C-01 | G3-04 | Không có predecessor chưa DONE trong tracker | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-02 | G4-C-01 | G4-C-01 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-03 | G4-C-02 | G4-C-02 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-04 | G4-C-03 | G4-C-03 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-05 | G4-C-04 | G4-C-04 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-06 | G4-C-01, G4-C-05 | G4-C-01, G4-C-05 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-C-07 | G4-C-06, G4-B-09 | G4-C-06, G4-B-09 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 |
| G4-D-01 | G3-04 | Không có predecessor chưa DONE trong tracker | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review |
| G4-D-02 | G4-D-01 | G4-D-01 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review |
| G4-D-03 | G4-D-01, G4-D-02 | G4-D-01, G4-D-02 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review |
| G4-D-04 | G4-D-02 | G4-D-02 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review |
| G4-D-05 | G4-D-04, G4-C-05 | G4-D-04, G4-C-05 | CP4 after accepted C05 handoff/correct base; scoped Auth setup, preserve C persistence |
| G4-D-06 | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | CP5 :resolve fixture viaexistingD05patchonC base, runD/C+impacted A/B exacthead |
| G4-D-07 | G4-D-06, G4-C-07 | G4-D-06, G4-C-07 | D06 + C07 then Huy review/authorizedmergeDlast |
| G5-01 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-02 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-03 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-04 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-05 | G5-01, G5-02 | G5-01, G5-02 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-06 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G5-07 | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger |
| G6-01 | G5-07 | G5-07 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-02 | G6-01 | G6-01 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-03 | G6-02 | G6-02 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-04 | G6-03 | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-05 | G6-03 | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-06 | G6-03 | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-07 | G6-04, G6-05, G6-06 | G6-04, G6-05, G6-06 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-08 | G6-03 | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-09 | G6-07 | G6-07 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-10 | G6-09 | G6-09 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-11 | G6-10 | G6-10 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-12 | G6-10, G5-01, G5-02 | G6-10, G5-01, G5-02 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G6-13 | G6-11, G6-12 | G6-11, G6-12 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall |
| G7-01 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-02 | G5-07 | G5-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-03 | G7-01, G7-02, G6-12 | G7-01, G7-02, G6-12 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-04 | G6-13 | G6-13 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-05 | G7-03, G7-04 | G7-03, G7-04 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-06 | G7-05 | G7-05 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-07 | G6-13 | G6-13 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-08 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | G4-B-09, G4-C-07, G4-D-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-09 | G7-06, G7-07, G7-08 | G7-06, G7-07, G7-08 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-10 | G7-09 | G7-09 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-11 | G7-09, G7-10 | G7-09, G7-10 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-12 | G7-11 | G7-11 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |
| G7-13 | G7-11 | G7-11 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt |

## Impact analysis

A mutation/lock change → A targeted+rollback/concurrency and B shared methods review. B list change → Arch/list/query/page and impacted A. C exception/mapping change → repository/service/Auth/Arch and D shared context. D security/setup change →72 matrix/4 probe/3 invalid+existing Auth/security/C gates. New application SHA before freeze needs applicable exact-source proof; after freeze change triggers refreeze/group compatibility review. Những edge process này là impact guidance, không tự sửa dependency graph official.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
