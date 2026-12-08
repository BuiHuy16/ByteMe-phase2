# ByteMe Phase 2 — Task Tracker

- **Tracking window:** 22/11/2026–09/12/2026
- **Last planning update:** 23/11/2026
- **Last G3 evidence reconciliation:** 28/11/2026
- **Last G4-A/B integration evidence reconciliation:** 02/12/2026
- **Status vocabulary:** `TODO`, `IN_PROGRESS`, `IN_REVIEW`, `BLOCKED`, `DONE`
- **Roadmap:** [ROADMAP.md](ROADMAP.md)

G0–G2 đã hoàn thành và không được tạo lại thành task. Bốn ADR và bốn implementation plans được chấp thuận bằng quyết định dự án ngày 28/11/2026; quyết định này thay yêu cầu xác nhận riêng của từng thành viên và không được ghi thành review cá nhân. Bản approved đã được merge/publish qua PR #4; G3-04 và M1 hoàn tất, nên các dependency G4 trỏ tới G3-04 đã được mở khóa. Status chỉ được cập nhật từ evidence thực tế.

## 1. G3 — Approval and planning closeout

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G3-01 | G3 | Review ADR-001/002/003/004 | Review pessimistic locking, two-step fetch, dependency boundaries, fail-closed authorization, trade-offs và acceptance | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-23 | 2026-11-23 | P0 | — | Decision record cho 4 ADR | Quyết định dự án ghi rõ bốn phương án được chấp thuận, cơ sở và ngày quyết định; không tạo review cá nhân giả | DONE |
| G3-02 | G3 | Review implementation plans | Review scope, file/method ownership, timeout/isolation, exception mapping, authorization matrix, tests và gates của bốn plan | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-23 | 2026-11-24 | P0 | — | Approved plans/checklist | Bốn plan `APPROVED`; không còn chi tiết implementation mơ hồ ảnh hưởng G4; owner/reviewer và C/D shared-test contract rõ | DONE |
| G3-03 | G3 | Approve coordination contract | Chốt owners, method ownership, parallel coding, A→B→C→D merge và Git workflow | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-24 | 2026-11-24 | P0 | G3-01, G3-02 | Recorded coordination decision | Quyết định ngày 28/11/2026 giữ nguyên owners/reviewers, method ownership, acceptance và merge order A→B→C→D | DONE |
| G3-04 | G3 | Publish approved G3 docs | Cập nhật status `ACCEPTED`/`APPROVED` theo quyết định thực tế và publish tài liệu approved | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-24 | 2026-11-24 | P0 | G3-03 | Published approved G3 documentation commit | Bản approved được merge/publish; links/files đúng; merge hoặc commit SHA mới được ghi | DONE |

### Decision và publication record G3 ngày 28/11/2026

Người có thẩm quyền quyết định dự án đã chấp thuận nguyên trạng ADR-001…004 và bốn implementation plans trong tài liệu, không yêu cầu xác nhận riêng của từng thành viên. Cơ sở này hoàn tất G3-01…03 nhưng không được mô tả thành review, approval hoặc chữ ký cá nhân của Bùi Công Huy hay Nguyễn Văn Huy Hoàng.

[PR #2 — tài liệu G3](https://github.com/BuiHuy16/ByteMe-phase2/pull/2), merge SHA `8668a29a8ccae80afc8ec288f56fa84f4425dbe6`, đã publish bản `PROPOSED`/`PENDING_TEAM_APPROVAL` trước quyết định. Bản approved sau đó được merge từ `docs/update-context` vào `main` qua [PR #4](https://github.com/BuiHuy16/ByteMe-phase2/pull/4) lúc 00:25:01 ngày 28/11/2026 (UTC+07), merge SHA `db39c50d9a8d9d53d2c41d026729e5e7905249aa`. Git xác nhận commit approval `dac1293` là ancestor của `main`; PR #4 chứa Architecture Decisions, Git Workflow, Roadmap, Task Tracker và bốn implementation plans. G3-04 và M1 `DONE`; các task G4 phụ thuộc G3-04 được phép bắt đầu theo trạng thái và ownership riêng.

## 2. G4-A — Pessimistic locking

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G4-A-01 | G4-A | Targeted concurrency test skeleton | Tạo C1/C2/C4, rollback và lock-contention tests trước implementation | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-25 | 2026-11-25 | P0 | G3-04 | Failing targeted test suite | Tests tái hiện/bao phủ invariant, dùng barrier/latch và final DB assertions | DONE |
| G4-A-02 | G4-A | Repository locking methods | Thêm Cart/Food/Order pessimistic locking queries theo lock order | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-25 | 2026-11-26 | P0 | G4-A-01 | Repository lock implementation | `PESSIMISTIC_WRITE`, Food IDs ascending, no unrelated repository change | DONE |
| G4-A-03 | G4-A | Verify NO_WAIT on MySQL | Chứng minh `lock.timeout=0` fail-fast và maps typed exception | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-27 | 2026-11-27 | P0 | G4-A-02 | Runtime test evidence | Contender không chờ DB default; conflict không thành 500; nếu fail thì ADR review | DONE |
| G4-A-04 | G4-A | Locked cart snapshot | Khóa Cart trước đọc items và giữ lock tới checkout commit/rollback | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-27 | 2026-11-28 | P0 | G4-A-02, G4-A-03 | Cart checkout lock path | Same-cart overlap có tối đa một commit; empty-cart semantics giữ nguyên | DONE |
| G4-A-05 | G4-A | Batch stock reserve/release | Lock distinct Food IDs ASC, validate-all-before-mutate, batch reserve/release | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-28 | 2026-11-29 | P0 | G4-A-02, G4-A-03 | Food mutation implementation | Không partial mutation; missing/inactive/insufficient codes giữ nguyên | DONE |
| G4-A-06 | G4-A | Integrate mutation transactions | Cập nhật checkout, admin update/delete và Order transitions/cancel | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-30 | 2026-11-30 | P0 | G4-A-04, G4-A-05 | End-to-end service implementation | Lock graph đúng; sequential behavior/snapshot/rollback không đổi | DONE |
| G4-A-07 | G4-A | Conflict handling and API docs | Chuẩn hóa 409 `CONCURRENT_UPDATE`, no-store/no retry; cập nhật spec nếu thiếu | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-01 | 2026-12-01 | P1 | G4-A-06 | Error mapping + contract diff | Expected contention không 5xx; success schema không đổi; không lộ DB message | DONE |
| G4-A-08 | G4-A | Targeted and regression gate | Chạy targeted unit/web/MySQL suites và regression liên quan | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-01 | 2026-12-01 | P0 | G4-A-03, G4-A-06, G4-A-07 | Test reports + reviewed result | C1/C2/C4/rollback pass; NO_WAIT proof pass; không unresolved P0 | DONE |
| G4-A-09 | G4-A | PR review and merge | Mở PR, xử lý review, merge A trước B | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-02 | 2026-12-02 | P0 | G4-A-08, G4-B-07 | Merged G4-A PR | Reviewer approves; CI/local required gates pass; merge SHA recorded | DONE |

### Integration record G4-A

- [PR #6](https://github.com/BuiHuy16/ByteMe-phase2/pull/6) đã merge head `f81378c88a985f8fa85bb874228a2a6a6bc7c774` vào `main` bằng merge SHA `c63ece37afc96606c3d6fd536b6aee68b424eeec` lúc `2026-12-01T16:54:48Z`; hai CI check ghi nhận `SUCCESS`.
- Cross-review G4-A đã thực hiện trên head `f81378c` và không gửi lên GitHub; GitHub hiện ghi `reviews=[]`. Kết luận `REQUEST CHANGES` liên quan Git workflow nội bộ, phạm vi tài liệu và evidence; technical review không phát hiện lỗi correctness rõ ràng.
- Ngày 02/12/2026, nhóm chấp nhận ngoại lệ Git Workflow một lần cho riêng PR #6: các finding workflow/tài liệu/evidence được ghi nhận nhưng không là blocker merge. Quyết định này là decision basis để đóng G4-A-09/G4-B-07 sau khi PR #6 đã merge và CI pass; không được diễn giải thành GitHub approval. Ngày 04/12/2026 Huy đã chấp thuận OD01/A03 và nghiệm thu có điều kiện theo evidence; G4-A-01…08/M2 được đối chiếu và chuyển `DONE` tại mục 5.1. Chi tiết review/integration trước đó: [G4-B-08 evidence](evidence/G4-B-08_REBASE_INTEGRATION.md).

## 3. G4-B — Two-step fetching

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G4-B-01 | G4-B | Query-count and pagination test skeleton | Tạo baseline N+1/query count và page/contract fixtures | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-25 | 2026-11-26 | P0 | G3-04 | Failing query-count test suite | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | DONE |
| G4-B-02 | G4-B | Page-ID query | Implement scoped/filter/sorted Order ID page query | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-26 | 2026-11-27 | P0 | G4-B-01 | Repository page-ID method | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | DONE |
| G4-B-03 | G4-B | Bulk fetch Orders and items | Implement non-paginated left fetch cho IDs, root de-duplication | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-27 | 2026-11-28 | P0 | G4-B-02 | Fetch-with-items method | Zero-item Order còn tồn tại; không lazy item query/order | DONE |
| G4-B-04 | G4-B | Deterministic assembly | Implement validate/reorder, DTO mapping và count trong one read-only transaction | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-28 | 2026-11-29 | P0 | G4-B-02, G4-B-03 | Updated `OrderService.list` | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | DONE |
| G4-B-05 | G4-B | Pagination and contract tests | Cover empty, zero/multi-item, ties, page boundary, filter, ownership, API compatibility | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-29 | 2026-11-30 | P0 | G4-B-04 | Unit/MySQL contract tests | Không duplicate/missing; item/root order, total, fields và scopes đúng | DONE |
| G4-B-06 | G4-B | Query-count acceptance | Prove non-empty page 3 app SELECT/captured total ≤4 và no N+1 | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-30 | 2026-12-01 | P0 | G4-B-04, G4-B-05 | Query-count report | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | DONE |
| G4-B-07 | G4-B | Cross-review G4-A | Review lock graph, conflict semantics và shared-file ownership trước A merge | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-01 | 2026-12-02 | P0 | G4-A-08 | G4-A PR review | Blocking findings resolved; approval recorded without editing A-owned methods | DONE |
| G4-B-08 | G4-B | Rebase and integration tests | Rebase B sau A merge, resolve shared imports/methods và rerun targeted A+B | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-02 | 2026-12-02 | P0 | G4-B-06, G4-A-09 | Rebasing/integration evidence | A locks preserved; A+B targeted/impacted regression pass; no scope drift | DONE |
| G4-B-09 | G4-B | PR review and merge | Mở/finalize PR B, xử lý review và merge | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-02 | 2026-12-02 | P0 | G4-B-08 | Merged G4-B PR | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | DONE |

### Local dependency evidence G4-B

Local dependency gate chỉ cho phép triển khai tuần tự các task G4-B trên cùng branch trước khi push; đây không phải status mới và không làm thay đổi progress summary. Predecessor đủ local gate khi có commit gắn Task ID và acceptance kỹ thuật đã được kiểm tra. Status chỉ chuyển theo Update rules và Git workflow hiện hành; review trước merge cùng thứ tự A → B → C → D giữ nguyên.

- G4-B-01: rebased local commit `c377e6c` (trước rebase `5323603`); query-count/pagination test skeleton đạt acceptance kỹ thuật với fixtures page size 1/5/20/50, phát hiện N+1 và bao phủ scope/order. G4-B-02 được mở local dependency gate; G4-B-01 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-02: rebased local commit `b381ff9` (trước rebase `d3f499d`); page-ID query đạt acceptance kỹ thuật với owner/status/type scope, stable sort `createdAt DESC, id DESC`, pagination chỉ trên ID query và không có count ẩn. G4-B-03 được mở local dependency gate; G4-B-02 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-03: rebased local commit `ad004e3` (trước rebase `eeb54ed`); bulk fetch dùng non-paginated `select distinct` + `left join fetch`, giữ zero-item Order, de-duplicate root và không phát sinh lazy item query/order. G4-B-04 được mở local dependency gate; G4-B-03 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-04: rebased local commit `03727bb` (trước rebase `18e45c7`); `OrderService.list` thực hiện page IDs → bulk fetch → validate/reorder → DTO mapping → count trong read-only transaction, xử lý empty page và giữ scoped filters/API contract; targeted query count là 3 SELECT cho non-empty page. G4-B-05 được mở local dependency gate; G4-B-04 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-05: rebased local commit `a172946` (trước rebase `e5fb010`); bốn targeted MySQL/Testcontainers contract tests pass (4/4), xác nhận scope/filter, deterministic page boundaries/totals, zero/multi-item DTO fields và item order. G4-B-06 được mở local dependency gate; G4-B-05 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-06: rebased local commit `d2fee67` (trước rebase `eaf2597`); MySQL query-count suite pass 8/8 và xác nhận page size 1/5/20/50 đều đúng 3 application SELECT, 3 captured statements, 0 collection fetch. G4-B-07 được mở local dependency gate; G4-B-06 vẫn `TODO` cho đến khi đủ điều kiện push/evidence/review của Git workflow.
- G4-B-07: cross-review PR #6 đã thực hiện tại head `f81378c`, không sửa A-owned methods và technical review không phát hiện lỗi correctness rõ ràng. Nhóm đã disposition các finding workflow/tài liệu/evidence bằng ngoại lệ một lần cho PR #6; task `DONE` theo decision basis này, không có và không tuyên bố GitHub approval.
- G4-B-08: branch đã rebase sạch lên merge SHA A `c63ece3`, head mới `ce68896`; targeted A+B pass 135/135, `mvn verify` pass 175/175, A locks/409/concurrency và B query budget/architecture boundaries được giữ. Task `DONE`; evidence tại [G4-B-08 evidence](evidence/G4-B-08_REBASE_INTEGRATION.md).
- G4-B-09: PR #7 đã được Hoàng review/approve theo xác nhận trực tiếp của project owner ngày 02/12/2026; xác nhận này là decision basis được chấp nhận và không yêu cầu thêm GitHub review metadata. Hai check `CI / build` đều `SUCCESS`; PR merge lúc 16:22:15 UTC+07 bởi `huyhoang021105`, merge SHA `553e9fc35c6509f7980d8749931a00402bbc375b`. Task `DONE`; chi tiết tại [G4-B-09 evidence](evidence/G4-B-09_PR_PREPARATION.md).

## 4. G4-C — Dependency boundaries

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G4-C-01 | G4-C | Architecture baseline and failing rules | Thêm ArchUnit rules cho `repository → service` và top-level package cycles; lưu BEFORE failure | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-25 | 2026-11-26 | P0 | G3-04 | Failing architecture-test evidence | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | DONE |
| G4-C-02 | G4-C | Repository exception contract | Thêm repository-local exceptions cho persistence failure và duplicate account | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-26 | 2026-11-26 | P0 | G4-C-01 | Repository exception types | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | DONE |
| G4-C-03 | G4-C | Remove adapter reverse dependency | Chuyển `MySqlAccountRepository` sang repository exceptions, giữ vendor duplicate detection | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-27 | 2026-11-27 | P0 | G4-C-02 | Clean repository adapter | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | DONE |
| G4-C-04 | G4-C | Map repository failures in services | Map duplicate/general repository exceptions tại `RegisterService`/`LoginService` sang service exceptions hiện hữu | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-28 | 2026-11-28 | P0 | G4-C-03 | Service exception mapping | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | DONE |
| G4-C-05 | G4-C | Auth regression and API behavior | Cập nhật/chạy Auth unit, web và MySQL integration cases cho duplicate/persistence paths; chỉ sửa C-owned methods | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-11-29 | 2026-11-30 | P0 | G4-C-04 | Auth regression evidence | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | DONE |
| G4-C-06 | G4-C | Architecture and combined gate | Chạy ArchUnit AFTER, Auth regression và impacted targeted gates trên branch đã cập nhật | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-01 | 2026-12-01 | P0 | G4-C-01, G4-C-05 | Architecture/Auth gate report | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | DONE |
| G4-C-07 | G4-C | Rebase, PR review and merge | Sau B merge, rebase C lên integrated A+B, rerun gates, review và merge trước D | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-02 | 2026-12-02 | P0 | G4-C-06, G4-B-09 | Merged G4-C PR | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | DONE |

### Local dependency evidence G4-C

Local dependency gate chỉ cho phép triển khai tuần tự các task G4-C trên cùng branch trước khi push; đây không phải status mới và không làm thay đổi progress summary. Predecessor đủ local gate khi có commit gắn Task ID và acceptance kỹ thuật đã được kiểm tra. Status chỉ chuyển theo Update rules và Git workflow hiện hành; review trước merge cùng thứ tự A → B → C → D giữ nguyên.

- G4-C-01: rebased commit `c8fb9d0` (trước rebase: `be286ed`); `ArchitectureTest` BEFORE có đúng 2 failure, chứng minh một cycle và hai reverse imports. Local technical gate đạt; status giữ `TODO` theo Git workflow cho đến review/merge workstream.
- G4-C-02: rebased commit `32c787f` (trước rebase: `098a757`); `RepositoryExceptionTest` pass 2/2, repository exceptions giữ cause và không chứa service/controller/HTTP concern. Local technical gate đạt; status giữ `TODO`.
- G4-C-03: rebased commit `0f024ed` (trước rebase: `91e7ad7`); repository tests pass 8/8 và architecture pass 7/7, còn 0 service import và 0 cycle. Local technical gate đạt; status giữ `TODO`.
- G4-C-04: rebased commit `4762771` (trước rebase: `dfb9817`); service/web pass 14/14 và architecture pass 7/7, mapping semantics được giữ. Local technical gate đạt; status giữ `TODO`.
- G4-C-05: rebased commit `a7d7283` (trước rebase: `8216dea`); targeted pass 24/24, MySQL duplicate/concurrency pass 2/2 và architecture pass 7/7; Auth API/error behavior được giữ, không sửa D-owned blocks. Local technical gate đạt; status giữ `TODO`.
- G4-C-06: rebased commit `7133c3f` (trước rebase: `8d4dc39`); gate chính xác được chạy lại ngày 02/12/2026 và pass 39/39, xác nhận 0 reverse import, 0 cycle, Auth/duplicate/concurrency/no-wait không regression. Technical prerequisite cho G4-C-07 đạt; status giữ `TODO` đến review/merge workstream; evidence tại [G4-C-06 gate](evidence/G4-C-06_ARCHITECTURE_COMBINED_GATE.md).
- G4-C-07: branch đã rebase lên PR #7 merge SHA `553e9fc35c6509f7980d8749931a00402bbc375b`; conflict chỉ ở ba file coordination docs và đã hợp nhất quy tắc local gate B/C, không có conflict application code. Integration A+B+C pass 171/171; `mvn verify` pass 193/193 và tạo JAR; architecture 0 cycle/0 reverse import, query budget 3 SELECT ≤4, concurrency 61/61 và NOWAIT 4/4. Task `IN_REVIEW`, chưa approval/merge; evidence và draft PR tại [G4-C-07 evidence](evidence/G4-C-07_REBASE_PR_PREPARATION.md).

## 5. G4-D — Fail-closed authorization boundary

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G4-D-01 | G4-D | Authorization baseline and failing boundary tests | Lưu source-level BEFORE; tạo skeleton 18-endpoint role matrix và synthetic-unlisted-route proof trước implementation | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-25 | 2026-11-26 | P0 | G3-04 | BEFORE evidence + failing security tests | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy | DONE |
| G4-D-02 | G4-D | Implement default-deny fallback | Đổi terminal rule trong `SecurityConfiguration.protectedApi` từ authenticated fallback sang `denyAll` | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-27 | 2026-11-27 | P0 | G4-D-01 | Fail-closed production policy | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production | DONE |
| G4-D-03 | G4-D | Complete 18-endpoint role matrix | Data-driven regression cho anonymous, CUSTOMER, EMPLOYEE, ADMIN trên đủ 18 endpoint patterns | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-28 | 2026-11-29 | P0 | G4-D-01, G4-D-02 | Authorization matrix tests | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn | DONE |
| G4-D-04 | G4-D | Synthetic unlisted-route and error contract | Xác minh unlisted test route fail closed và 401/403/no-store/WWW-Authenticate giữ nguyên | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-29 | 2026-11-30 | P0 | G4-D-02 | Boundary/error regression evidence | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list | DONE |
| G4-D-05 | G4-D | Integrate shared Auth test ownership | Sau C-05, cập nhật đúng `OtherModuleController`/`scope-check` blocks hoặc test-only security setup; không sửa persistence cases | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-11-30 | 2026-12-01 | P0 | G4-D-04, G4-C-05 | Conflict-free Auth test integration | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi | DONE |
| G4-D-06 | G4-D | Targeted and combined authorization gate | Chạy D matrix/boundary tests, existing security/web/Auth regression và impacted C gates trên branch cập nhật | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-01 | 2026-12-02 | P0 | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | Authorization + impacted-gate report | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift | DONE |
| G4-D-07 | G4-D | Rebase, PR review and merge | Sau C merge, rebase D lên integrated A+B+C, rerun gates, review và merge cuối | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-02 | 2026-12-02 | P0 | G4-D-06, G4-C-07 | Merged G4-D PR | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved | DONE |

### 5.1. Reconciliation sau PR #9 — 04/12/2026 (UTC+07)

Các ghi chú local dependency G4-B/G4-C và snapshot trong evidence index ở trên phản ánh trạng thái **trước** khi các PR được review/merge; status trong bảng là trạng thái hiện hành. Đối chiếu acceptance kỹ thuật với evidence đã lưu và CI trên các head đã merge, không chạy lại G4 trong đợt này.

- **G4-A-01…08 và M2 `DONE`:** Bùi Công Huy chấp thuận OD01 (contender <1.000 ms, holder >3.000 ms theo ranh giới đo hiện tại; technical threshold, không phải API SLO) và A03 staged proof trong cuộc hội thoại ngày 04/12/2026; [decision register](../huyhoang/06_OPEN_DECISION_REGISTER.md) ghi quyết định. Huy cũng chấp thuận nghiệm thu các task có đủ acceptance evidence. Bảng dưới đối chiếu từng task với [A review checklist](../huyhoang/G4-A/09_PR_REVIEW_CHECKLIST.md), source và raw reports hiện có. [PR #6](https://github.com/BuiHuy16/ByteMe-phase2/pull/6) đã merge SHA `c63ece37afc96606c3d6fd536b6aee68b424eeec`, hai CI `SUCCESS`; ngoại lệ workflow PR #6 chỉ áp dụng A09/B07 và không được diễn giải thành GitHub approval.

| Task | Acceptance evidence được đối chiếu | Kết quả |
|---|---|---|
| A01 | [BEFORE XML](../huyhoang/Evidence/implementation-20261201T080424Z/A01-04-assertion-review-surefire/TEST-org.example.OrderConcurrencyIntegrationTest.xml): C1/C2/C4 expected RED 3/3, 5 test scaffold/rollback PASS; barrier, connection và final DB assertions có trong test/case evidence | DONE |
| A02 | Cart/Food/Order repository `PESSIMISTIC_WRITE` + hint `lock.timeout=0`; Food query `ORDER BY id ASC`; [A03 SQL/cause cases](../huyhoang/G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md) xác nhận query thật, [ownership check](../huyhoang/Evidence/deferred-20261201T103453Z/ownership-check.json) không sửa B-owned methods | DONE |
| A03 | [Corrected measurements](../huyhoang/G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md): Cart/Food/Order contender 276.104/9.679/11.980 ms, holder khoảng 3.2 s, connection tách biệt, SQL `FOR UPDATE NOWAIT`, typed cause, rollback, HTTP 409/no-store; initial 0 ns được giữ và loại khỏi acceptance | DONE |
| A04 | `CartService.getItemsForCheckoutLocked` lấy Cart lock trước đọc items trong outer checkout transaction; [C2/final DB](../huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.OrderConcurrencyIntegrationTest.xml) và existing order regression giữ same-cart tối đa một commit/empty-cart semantics | DONE |
| A05 | `FoodService.lockFoods` sort IDs; reserve validate-all-before-mutate, release tính overflow trước mutate; [FoodBatchStockTest](../huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.FoodBatchStockTest.xml) 6/6 và [OrderMutationBatchTest](../huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.OrderMutationBatchTest.xml) 3/3 kiểm partial mutation/business codes | DONE |
| A06 | Checkout Cart→Food và cancel/transition Order→Food trong transaction; [concurrency suite](../huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.OrderConcurrencyIntegrationTest.xml) 61/61 gồm C1/C2/C4, rollback và real mutation-route conflicts; OrderIntegration 14/14, OrderWeb 10/10 trong full run | DONE |
| A07 | [A03 case Cart](../huyhoang/Evidence/deferred-20261201T103453Z/A03-measurement-correction-cases/CART-624a7156-068e-41bf-90ef-66deb30c7f51.json) và A08 production-route tests giữ 409 `CONCURRENT_UPDATE`, no-store/rollback, không lộ vendor message; [OpenAPI](../../src/main/resources/static/openapi.yaml) mô tả no-wait conflict, không server retry, không đổi success schema | DONE |
| A08 | [A full regression](../huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json) 164/164 PASS, NOWAIT 4/4, concurrency 61/61; [C1 campaign](../huyhoang/Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json) 45/45 eligible overlap, 0 oversell/lost update/targeted 5xx; [A+B gate](evidence/G4-B-08_REBASE_INTEGRATION.md) và PR #9 CI giữ impacted A checks sau tích hợp | DONE |

Checklist A được đối chiếu: lock graph/outer transaction, batch no-partial-mutation, NOWAIT/typed 409/rollback, invalid initial measurement và corrected run, 45-round overlap cùng source provenance. [Evidence index](../huyhoang/Evidence/EVIDENCE_INDEX.md) ghi 13/13 A source hashes khớp published head; các thay đổi shared A/B đã có integration gates. Checklist A là snapshot 02/12 trước quyết định OD01/A03; bảng reconciliation này là trạng thái acceptance hiện hành. Đây là G4 acceptance trên evidence/CI hiện có, **không** là G5 full regression hoặc Code Freeze.

- **G4-B-01…06 và M3 `DONE`:** Sáu Task-ID commits và acceptance kỹ thuật từng bước đã ghi trong mục G4-B; [G4-B-08 evidence](evidence/G4-B-08_REBASE_INTEGRATION.md) xác nhận page 1/5/20/50 đều 3 application SELECT, 3 captured statements, contract/query tests 8/8. G4-B-07…09 đã `DONE` theo decision basis hiện có; [PR #7](https://github.com/BuiHuy16/ByteMe-phase2/pull/7) merge SHA `553e9fc35c6509f7980d8749931a00402bbc375b`, CI `SUCCESS`.
- **G4-C-01…07 và M3-C `DONE`:** Sáu Task-ID commits và BEFORE/AFTER evidence đã ghi trong mục G4-C; [C06 gate](evidence/G4-C-06_ARCHITECTURE_COMBINED_GATE.md) 39/39 PASS, 0 cycle/0 reverse import; [C07 integration](evidence/G4-C-07_REBASE_PR_PREPARATION.md) 171/171 targeted và 193/193 `verify`. [PR #8](https://github.com/BuiHuy16/ByteMe-phase2/pull/8) merge SHA `245eed60314e270817459235d09be359ea44c758` sau B, hai CI `SUCCESS`. Hoàng chấp thuận technical content của C head/merged main trong [human reviewer decision](../huyhoang/Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json); đây là post-merge decision, không phải GitHub approval metadata.
- **G4-D-01…07 và M3-D `DONE`:** [D01 BEFORE proof](../huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json) ghi 76 PASS/3 expected RED: authenticated unlisted route từng tới controller. Diff D chỉ đổi terminal fallback sang `denyAll` và D-owned tests/fixture setup. [PR #9](https://github.com/BuiHuy16/ByteMe-phase2/pull/9) head `7fa546ddadf126ec99b18bd20df0aab170966dad` có hai CI `SUCCESS`; [PR CI](https://github.com/BuiHuy16/ByteMe-phase2/actions/runs/47132969144) chạy `mvn verify` 275/275 PASS, 0 skip, gồm D matrix/boundary 82/82, C architecture 7/7, Auth integration 8/8 và impacted A/B gates. Bản sửa NPE chỉ dùng `UNRECORDED` khi evidence metadata vắng mặt, không đổi assertion. Bùi Công Huy xác nhận đã approve và merge PR #9 trong cuộc hội thoại ngày 04/12/2026; GitHub API hiện không trả review event, nên đây là decision basis do reviewer cung cấp, không ghi thành GitHub review. Merge SHA `213db40d4ce0defcada211cb69872353cfab3a85` sau C.

**G4 COMPLETED:** M2/M3/M3-C/M3-D đều `DONE`, 32/32 G4 tasks đạt acceptance theo evidence và thứ tự merge A → B → C → D. Các dependency trực tiếp của G5-01…04/06 trong tracker đã `DONE`, nhưng không dùng CI G4 thay thế G5 verification trên integrated main SHA `213db40d4ce0defcada211cb69872353cfab3a85` hoặc Code Freeze M4.

## 6. G5 — Verification and hardening

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G5-01 | G5 | Combined full regression | Run full suite trên integrated A+B+C+D SHA; archive reports | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-03 | 2026-12-03 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Full regression evidence | Expected tests, architecture gates và authorization boundary gates pass; failures classified; no rerun-until-green | DONE |
| G5-02 | G5 | Black-box API and authorization verification | Verify 18 endpoints, public routes, role permissions, success/error contracts, G4-C Auth behavior và fail-closed fallback | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-03 | 2026-12-03 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Black-box result + role-matrix evidence + cleanup | 18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass | DONE |
| G5-03 | G5 | Concurrency invariant verification | Run integrated C1/C2/C4/order transition/data integrity checks; C1 tối thiểu 45 overlapping rounds theo G3.2 | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-03 | 2026-12-03 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Concurrency report + raw C1 round evidence | C1 đủ ≥45 overlapping rounds và 0 oversell/lost update; 0 targeted 5xx; rollback/final DB states đúng; evidence được lưu | DONE |
| G5-04 | G5 | Query/pagination verification | Re-run query count, pagination, filtering, ordering và ownership | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-03 | 2026-12-03 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Data-access verification report | Captured SELECT ≤4; contract/page assertions pass | DONE |
| G5-05 | G5 | Docker and contract verification | Build/start Docker, readiness, API/security smoke, OpenAPI conflict check và cleanup | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-04 | 2026-12-04 | P0 | G5-01, G5-02 | Docker/contract evidence | Deploy/smoke/cleanup pass; explicit public/protected routes hoạt động; no config/secret drift | DONE |
| G5-06 | G5 | Fix and focused retest | Bắt đầu sửa verified G5 blocker ngay khi bất kỳ verification task nào phát hiện; rerun affected gate và full gate cần thiết | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-03 | 2026-12-04 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Rolling fix/retest log hoặc no-fix-needed record | Không chờ toàn bộ G5 mới sửa; mỗi fix có reproducer/retest; không unresolved P0 trước freeze | DONE |
| G5-07 | G5 | Acceptance review and Code Freeze | Review evidence, lock application SHA/JAR for AFTER | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-04 | 2026-12-04 | P0 | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | Code Freeze manifest/SHA | All G5 gates including C architecture/Auth và D role-matrix/fail-closed pass; full SHA/JAR checksum recorded; M4 approved | DONE |

G5-01 và G5-03 được Bùi Công Huy approve trực tiếp trong phiên 07/12/2026 sau formal review; [PR #11](https://github.com/BuiHuy16/ByteMe-phase2/pull/11) công bố evidence và đã merge vào `main` tại `e490ebf77126f60d40be8d1eb5faad607a21543a`. [Integrated execution result](../huyhoang/Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md) trên source SHA `2e1d54b1daedc2babb0fef9b64d557f4df8852cb` ghi full regression 275/275, 0 failures/errors/skips, gồm architecture 7/7 và authorization boundary 82/82. C1 có 45/45 vòng overlapping hợp lệ, 0 oversell/lost update và 0 targeted unexpected 5xx; C2/C4, NOWAIT, rollback và final DB states đạt. Raw log/XML/JSON, 45 round records và manifest 337/337 SHA-256 đã được đối chiếu trong formal review. Từ tested SHA đến merge SHA không đổi application/test trees. Hai task đạt technical acceptance và điều kiện publish/review của `GIT_WORKFLOW.md`; G5-06 vẫn `TODO` trong khi các G5 gate còn lại chưa hoàn tất.

G5-02 technical verification on 04/12/2026, integrated source SHA `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`: [black-box evidence](evidence/G5-02/SUMMARY.md) records 272/272 PASS, 18/18 endpoint patterns across four caller classes, unlisted-route 401/403, duplicate-account `409 ACCOUNT_CONFLICT`, fixture cleanup PASS, and isolated Compose teardown. No technical blocker was found in G5-02. Owner deliverable đã commit/push trên `test/huy-g5` (`e330be6a1aee43aa60df0ad6696b89a93e164ec2`); [quyết định review của Hoàng](../huyhoang/Evidence/closure-20261207-approvals/human-decisions.json) ghi `APPROVE` ngày 07/12/2026 cho head `5579c9c392f11e09af4f499491f7cf8b8fef289f`, giữ các giới hạn provenance P2/P3. [PR #13](https://github.com/BuiHuy16/ByteMe-phase2/pull/13) đã merge vào `main` tại `4571318cfcd17a217cae60bbd326750b0a5e0930`, CI PASS; evidence không đổi từ reviewed head. Điều kiện publish/review của `GIT_WORKFLOW.md` đã hoàn tất, status `DONE`. Approval này không thay G5-05 hoặc G5-07.

G5-04 technical verification on 04/12/2026 at source SHA `e330be6a1aee43aa60df0ad6696b89a93e164ec2`: [query/pagination evidence](evidence/G5-04/SUMMARY.md) records 8/8 targeted MySQL tests PASS, three application SELECTs and three captured statements for page sizes 1/5/20/50, zero collection fetches, and passing filter/order/page/ownership assertions. Testcontainers cleaned up; no technical blocker. Owner deliverable đã commit/push trên `test/huy-g5` (`5579c9c392f11e09af4f499491f7cf8b8fef289f`); [quyết định review của Hoàng](../huyhoang/Evidence/closure-20261207-approvals/human-decisions.json) ghi `APPROVE` ngày 07/12/2026 cho đúng head này, giữ giới hạn thiếu XML/environment của targeted run và provenance bổ trợ từ integrated XML. [PR #13](https://github.com/BuiHuy16/ByteMe-phase2/pull/13) đã merge vào `main` tại `4571318cfcd17a217cae60bbd326750b0a5e0930`, CI PASS; evidence không đổi từ reviewed head. Điều kiện publish/review của `GIT_WORKFLOW.md` đã hoàn tất, status `DONE`.

G5-05 technical verification on 08/12/2026 at integrated SHA `4571318cfcd17a217cae60bbd326750b0a5e0930`: [Docker/contract evidence](evidence/G5-05/SUMMARY.md) records isolated Compose build/start, MySQL health and backend readiness, 16/16 focused API/security/OpenAPI checks, live duplicate-account `409 ACCOUNT_CONFLICT` with `no-store`, byte-identical served OpenAPI with 18 operations and documented `CONCURRENT_UPDATE` semantics, and project container/volume/network cleanup PASS. Tracked config hashes remained unchanged and no secret bytes were archived. Technical result PASS; status `IN_PROGRESS` until evidence/tracker changes are committed, pushed and reviewed under `GIT_WORKFLOW.md`. G5-06/07 remain separate.

G5-05 accepted on 08/12/2026: [PR #14](https://github.com/BuiHuy16/ByteMe-phase2/pull/14) merged at `2363c38aac01cd872966d2a620250c34b6aa75c3`. [Hoang's scoped APPROVE record](../huyhoang/Evidence/g506-final-20261207T193326Z/g505-human-approval.json) and [technical review](../huyhoang/Reviews/G5-05_DOCKER_CONTRACT_TECHNICAL_REVIEW.md) were published in [PR #15](https://github.com/BuiHuy16/ByteMe-phase2/pull/15), merged at `780193d86361833453c771c74174de83f9b55c0b`. Deploy/readiness, 16/16 focused smoke, explicit public/protected routes, OpenAPI conflicts, cleanup and no tracked config/secret drift pass. CRLF, cached build and owner-reported JAR limitations remain; this is not G5-07 approval. Status DONE.

G5-06 accepted on 08/12/2026: [final NO_FIX_NEEDED record](../huyhoang/Evidence/g506-final-20261207T193326Z/g506-final-disposition.json), [defect register](../huyhoang/Evidence/g506-final-20261207T193326Z/consolidated-defect-register.json) and [source applicability](../huyhoang/Evidence/g506-final-20261207T193326Z/evidence-applicability.json) reconcile G5-01 through G5-05: zero unresolved mandatory/P0/P1 defect and zero fix/retest target. No executable/config change required another test run; P2/P3 limitations remain disclosed. Reviewer Bui Cong Huy states in this session that he approved [PR #15](https://github.com/BuiHuy16/ByteMe-phase2/pull/15); it merged at `780193d86361833453c771c74174de83f9b55c0b`. Status DONE.

G5-07 and M4 accepted on 08/12/2026 by Bui Cong Huy under an explicit review exception: [decision record](evidence/G5-07/FREEZE_ACCEPTANCE_DECISION.json). [PR #17](https://github.com/BuiHuy16/ByteMe-phase2/pull/17) merged at `fa7dab51ef6ac99c06c6206964b9d744d9045a0e` with CI PASS. Huy accepted the independent technical review in place of the assigned Hoang review; no Hoang approval is claimed. [Code Freeze manifest](evidence/G5-07/CODE_FREEZE_MANIFEST.json) locks full source SHA `780193d86361833453c771c74174de83f9b55c0b` and preserved JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. G5 is complete: 7/7 tasks DONE. G6-01 may use only this source and artifact after verifying the JAR checksum; no G6 work is recorded here.

## 7. G6 — AFTER benchmark and evaluation

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G6-01 | G6 | Build AFTER bundle | Build benchmark bundle từ frozen SHA bằng existing G2 harness | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-04 | 2026-12-04 | P0 | G5-07 | AFTER bundle + provenance | Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | IN_PROGRESS |
| G6-02 | G6 | Verify locks and comparability | Check application SHA, config/toolchain/dataset/workload and Intel manifest comparator | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-04 | 2026-12-04 | P0 | G6-01 | Compatibility report | All allowed fields match BEFORE group; only approved application treatment differs | IN_PROGRESS |
| G6-03 | G6 | AFTER smoke test | Run smoke/reset/telemetry/cleanup/integrity validation | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-04 | 2026-12-04 | P0 | G6-02 | Smoke evidence | W1/W2/W3 harness, resets, telemetry, cleanup and secret scan pass | TODO |
| G6-04 | G6 | Official AFTER run attempt 1 | Execute first fresh Intel-compatible official session; archive evidence and classify attempt `VALID`, `INVALID` or `INCOMPATIBLE` | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-05 | 2026-12-05 | P0 | G6-03 | Run-1 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | TODO |
| G6-05 | G6 | Official AFTER run attempt 2 | Execute second fresh Intel-compatible official session; archive evidence and classify attempt `VALID`, `INVALID` or `INCOMPATIBLE` | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-06 | 2026-12-06 | P0 | G6-03 | Run-2 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | TODO |
| G6-06 | G6 | Official AFTER run attempt 3 | Execute third fresh Intel-compatible official session; archive evidence and classify attempt `VALID`, `INVALID` or `INCOMPATIBLE` | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-07 | 2026-12-07 | P0 | G6-03 | Run-3 evidence ZIP and classification | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | TODO |
| G6-07 | G6 | Pre-buffer run validation | Validate/archive run attempts, hashes, comparator and outcomes; xác định còn thiếu bao nhiêu Intel run | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-07 | 2026-12-07 | P0 | G6-04, G6-05, G6-06 | Pre-buffer validity/gap report | Mọi run được classified; `<3` valid được phép và phải tạo explicit rerun requirement cho 08/12/2026 | TODO |
| G6-08 | G6 | Benchmark incident support | Diagnose application/harness failures without changing locks silently | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-05 | 2026-12-08 | P1 | G6-03 | Incident log/resolution patches if approved | Root cause/effect documented; code change triggers re-freeze/rerun rule | TODO |
| G6-09 | G6 | Buffer reruns and final minimum decision | Chạy bù invalid/CPU-mismatch runs còn thiếu; nếu đã đủ thì mới attempt run 4–5; cuối ngày chốt minimum outcome | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-07 | Additional evidence + final minimum-group decision | `PASS` iff ≥3 valid Intel runs same SHA; nếu thiếu ghi `NOT_MET`; no AMD/SHA mixing; failures retained | TODO |
| G6-10 | G6 | Aggregate or document evidence shortfall | Aggregate valid Intel group khi gate PASS; nếu NOT_MET, tạo per-run/shortfall summary không giả lập official aggregate | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-09 | AFTER aggregate MD/JSON hoặc limited-evidence summary | Samples không pooled; provenance/missing telemetry đúng; artifact nêu rõ `PASS` hay `NOT_MET` | TODO |
| G6-11 | G6 | Quantitative BEFORE/AFTER evaluation | Compare metrics khi minimum gate PASS; nếu NOT_MET, chỉ báo cáo observations/limitations không claim acceptance | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-10 | Evaluation tables/charts hoặc limited evaluation | Same locks/group; criteria chính xác; minimum status và mức độ kết luận được phân biệt rõ | TODO |
| G6-12 | G6 | Correctness and ADR evaluation | Evaluate C1/C2/C4, query count, pagination, dependency boundaries, fail-closed authorization và ADR-001…004 outcomes | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-08 | 2026-12-08 | P0 | G6-10, G5-01, G5-02 | Four-ADR acceptance assessment | Mỗi criterion pass/fail/inconclusive có evidence; D gồm 18/18 matrix và unlisted-route denial; no threshold rewrite | TODO |
| G6-13 | G6 | Publish evaluation evidence | Consolidate aggregate/limited analysis, minimum status, limitations and evidence references | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-11, G6-12 | G6 evaluation report/evidence index | Report hoàn thành đúng hạn trong cả hai trường hợp; không biến `NOT_MET` thành minimum-gate PASS | TODO |

G6-01 technical preparation on 08/12/2026: [AFTER bundle evidence](evidence/G6-01/README.md), [manifest](evidence/G6-01/BUNDLE_MANIFEST.json) and [provenance/checksum record](evidence/G6-01/BUNDLE_RECORD.json) bind frozen source `780193d86361833453c771c74174de83f9b55c0b` to preserved JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. The G2 BEFORE protocol/schema files are 18/18 byte-identical, all 21 AFTER bundle files are verified, and the BEFORE dataset checksum is recorded as the expected runtime lock. The AFTER runtime dataset/toolchain/Intel comparator remain G6-02/03 checks. Status stays IN_PROGRESS until commit/push/review under Git workflow; no benchmark was run.

G6-02 static compatibility review on 08/12/2026: [report](evidence/G6-02/COMPATIBILITY_REPORT.md) and [machine-readable evidence](evidence/G6-02/COMPATIBILITY_EVIDENCE.json). The frozen source/JAR, schema, configuration and workload hashes match their accepted locks; 18/18 protocol/schema files remain identical to the selected Intel BEFORE bundle. Only the approved application JAR and its build provenance/log differ. The baseline-approved repository comparator accepts all three Intel BEFORE runs; the historical comparator embedded in the unchanged bundle can falsely reject them and must not be used for final classification. AFTER Kaggle hardware, toolchain and dataset values (28 comparator fields) remain unmeasured and must be checked at runtime. G6-02 stays IN_PROGRESS; G6-03 is technically prepared but cannot be formally opened before the G6-01/G6-02 dependency and review conditions are satisfied.

## 8. G7 — Final acceptance and delivery

| Task ID | Phase | Task name | Description | Primary owner | Reviewer | Start | Due | Priority | Dependencies | Deliverable | Acceptance criteria | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G7-01 | G7 | Pre-draft architecture improvement report | Draft G4-A/G4-B/G4-C/G4-D rationale, implementation and correctness before/during G6; finalize only after G6 evidence | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-03 | 2026-12-08 | P1 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Architecture report draft and final evidence-backed report | Draft may precede Code Freeze/G6 results with placeholders; final report matches four merged ADRs and incorporates architecture/security gates plus complete G6 evidence/limitations | TODO |
| G7-02 | G7 | Prepare ADR/diagram/evidence traceability | Update draft diagrams and map decisions→tests→evidence | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-04 | 2026-12-07 | P1 | G5-07 | Traceability draft | No fabricated result; all links target known/future evidence slots | TODO |
| G7-03 | G7 | Finalize architecture report | Incorporate G6 correctness/four-ADR acceptance results and limitations | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-08 | 2026-12-08 | P0 | G7-01, G7-02, G6-12 | Final architecture/correctness report | ADR-001…004 outcomes and trade-offs match evidence; no unapproved acceptance claim | TODO |
| G7-04 | G7 | Finalize experiment report and charts | Turn G6 evaluation into final BEFORE/AFTER narrative, tables and visuals | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-13 | Final experimental report/charts | Metrics reproducible, labels/units/group/variance correct; no cherry-pick | TODO |
| G7-05 | G7 | Quality attribute conclusions | Conclude consistency, performance, maintainability và security-modifiability goals, trade-offs and limits | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-08 | 2026-12-08 | P0 | G7-03, G7-04 | Quality attribute assessment | Pass/fail/inconclusive cho cả bốn cải tiến traceable to acceptance/evidence | TODO |
| G7-06 | G7 | Finalize README and architecture docs | Update navigation, status, To-Be/ADRs and evidence references | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G7-05 | Final README/docs | No stale status/broken links; approved architecture represented accurately | TODO |
| G7-07 | G7 | Reproduction and deployment guide | Document build/deploy/test/benchmark reproduction using frozen artifacts | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G6-13 | Reproduction/deployment guide | Another reviewer can follow inputs/locks/steps; secrets excluded | TODO |
| G7-08 | G7 | Prepare demo and Q&A | Prepare scenarios, fallback evidence, likely defense questions and ownership before/during G6; finalize claims after evidence | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-03 | 2026-12-08 | P0 | G4-A-09, G4-B-09, G4-C-07, G4-D-07 | Draft and final demo/Q&A runbook | Final runbook covers concurrency, query, dependency-boundary and fail-closed evidence, trade-offs, limitations and fallback | TODO |
| G7-09 | G7 | Final acceptance and requirements audit | Check assignment, DoD, milestones, docs/evidence and unresolved risks | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-08 | 2026-12-08 | P0 | G7-06, G7-07, G7-08 | Signed final acceptance checklist | All required items pass or limitation explicitly accepted; no secret/untracked deliverable | TODO |
| G7-10 | G7 | Demo/Q&A rehearsal and corrections | Rehearse end-to-end demo, vấn đáp và fix document/demo defects | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G7-09 | Rehearsal record + corrected artifacts | Demo succeeds or fallback works; answers trace evidence; links/numbers rechecked | TODO |
| G7-11 | G7 | Build final release/submission package | Package repository/release, reports, evidence index and instructions | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-08 | 2026-12-08 | P0 | G7-09, G7-10 | Final submission package/checksums | Package complete, opens cleanly, SHA/checksums recorded, secret scan pass | TODO |
| G7-12 | G7 | Official submission | Submit approved package and record receipt/link before deadline | Bùi Công Huy | Nguyễn Văn Huy Hoàng | 2026-12-09 | 2026-12-09 | P0 | G7-11 | Submission receipt/link | Correct package submitted on time; receipt verified by both | TODO |
| G7-13 | G7 | Emergency submission support | Handle upload/access issue without changing accepted content | Nguyễn Văn Huy Hoàng | Bùi Công Huy | 2026-12-09 | 2026-12-09 | P1 | G7-11 | Emergency log or no-incident closure | Submission continuity protected; any action documented and reviewed | TODO |

## 9. Ownership summary

| Primary owner | Task count | Task IDs |
|---|---:|---|
| **Bùi Công Huy** | **39** | G3-01, G3-03; G4-B-01…09; G4-C-01…07; G5-02,04,05,07; G6-01…07,09,10,11,13; G7-04,06,07,10,11,12 |
| **Nguyễn Văn Huy Hoàng** | **30** | G3-02, G3-04; G4-A-01…09; G4-D-01…07; G5-01,03,06; G6-08,12; G7-01,02,03,05,08,09,13 |
| **Total** | **69** | G3–G7 |

Huy điều phối dự án, sở hữu G4-B/G4-C, integration, toàn bộ Kaggle/AFTER benchmark, aggregation và đánh giá BEFORE/AFTER. Hoàng sở hữu G4-A/G4-D, dẫn kiểm thử tích hợp/correctness evidence và báo cáo kiến trúc để cung cấp kết quả cho Huy tổng hợp. Reviewer của mọi task là thành viên còn lại.

## 10. Milestones

| ID | Milestone | Deadline | Required task evidence | Status |
|---|---:|---:|---|---|
| M1 | G3 approved | 2026-11-24 | G3-01…04; ADR-001/002/003/004 và bốn plans được duyệt và bản approved được publish qua PR #4, merge SHA `db39c50d9a8d9d53d2c41d026729e5e7905249aa` | DONE |
| M2 | G4-A completed and merged | 2026-12-02 | G4-A-01…09 | DONE |
| M3 | G4-B completed and merged | 2026-12-02 | G4-B-01…09 | DONE |
| M3-C | G4-C completed and merged | 2026-12-02 | G4-C-01…07 | DONE |
| M3-D | G4-D completed and merged | 2026-12-02 | G4-D-01…07 | DONE |
| M4 | G5 passed — Code Freeze | 2026-12-04 | G5-01…07 | DONE |
| M5 | G6 AFTER evaluation package completed | 2026-12-08 | G6-01…13; final minimum decision G6-09 | TODO |
| M6 | G7 final delivery ready | 2026-12-08 | G7-01…11 | TODO |
| M7 | Official submission | 2026-12-09 | G7-12; G7-13 conditional support | TODO |

M5 có hai outcome tách biệt: minimum-run gate `PASS` khi G6-09 xác nhận ≥3 valid comparable Intel runs; hoặc `NOT_MET` khi vẫn thiếu evidence sau buffer. Cả hai outcome đều bắt buộc hoàn thành G6-10…13 và tiếp tục G7/submission đúng deadline; `NOT_MET` không được trình bày như acceptance pass.

## 11. Critical path tasks

Nominal critical path:

- `G3-01 → G3-03 → G3-04`
- `G3-02 → G3-03`
- `G4-A-01…08`, `G4-B-01…07`, `G4-C-01…06` và `G4-D-01…06` phát triển song song; final integration là `G4-A-09 → G4-B-08/09 → G4-C-07 → G4-D-07`
- `G5-01…07`
- `G6-01…07 → G6-09 → G6-10 → G6-11/G6-12 → G6-13`
- G7 pre-drafts `G7-01/G7-02/G7-08` can start after all G4 merges and run during G5/G6; finalization depends on C/D architecture-security evidence và G6 evidence: `G6-12/G6-13 → G7-03/G7-04 → G7-05 → G7-06/G7-07 → G7-09 → G7-10/G7-11 → G7-12`

`G6-08` và `G7-13` là conditional critical tasks khi có incident. Hoàng pre-draft G7-01/02/08 trong G5/G6; Huy dùng các ngày benchmark/evaluation để chuẩn bị trước G7-04/07 và bảng kết quả sau khi có dữ liệu. Chỉ bản cuối đã đối chiếu đầy đủ evidence mới được nghiệm thu.

## 12. Daily schedule

| Date | Bùi Công Huy | Nguyễn Văn Huy Hoàng | Daily exit condition |
|---|---|---|---|
| 23/11 | G3-01 | G3-01, G3-02 | ADR-001…004 review underway; no G4 implementation before approval closes |
| 24/11 | G3-03, G3-04 review | G3-02, G3-03, G3-04 | M1 approval/publish; four G4 workstreams ready to start 25/11 |
| 25/11 | G4-B-01; G4-C-01 | G4-A-01; G4-D-01 | Four test-first workstreams start on separate branches |
| 26/11 | G4-B-01/02; G4-C-01/02 | G4-A-02; G4-D-01 | Repository/query/architecture/security baselines ready |
| 27/11 | G4-B-02/03; G4-C-03 | G4-A-03/04; G4-D-02 | NO_WAIT, fetch, exception boundary và deny-all implementation progress |
| 28/11 | G4-B-03/04; G4-C-04 | G4-A-04/05; G4-D-03 | Locked checkout, deterministic assembly, service mapping và role matrix progress |
| 29/11 | G4-B-04/05; G4-C-05 | G4-A-05; G4-D-03/04 | Stock/pagination/Auth/fail-closed targeted coverage progress |
| 30/11 | G4-B-05/06; G4-C-05 | G4-A-06; G4-D-04/05 | C persistence tests stabilize; D begins only D-owned Auth-test integration |
| 01/12 | G4-B-06/07; G4-C-06 | G4-A-07/08; G4-D-05/06 | All targeted gates complete; cross-review and merge preparation underway |
| 02/12 | G4-B-07/08/09; G4-C-07; review A/D | G4-A-09; G4-D-06/07; review B/C | Merge A → B → C → D; M2/M3/M3-C/M3-D complete |
| 03/12 | G5-02,04; draft G7-04/07 | G5-01,03,06; G7-01/08 | Combined A+B+C+D verification starts; G7 pre-drafts begin |
| 04/12 | G5-05,07; G6-01,02,03 after freeze | G5-06; G7-02/08 | G5 gates complete, M4 frozen; AFTER bundle/comparator/smoke pass |
| 05/12 | G6-04; draft G7-04/07 | G6-08; G7-01/02/08 | First official run attempt classified; architecture evidence draft continues |
| 06/12 | G6-05; prepare G7-04 structure | G6-08; G7-01/02/08 | Second official run attempt; report/demo pre-drafts continue |
| 07/12 | G6-06,07; stage G7-04 inputs | G6-08; G7-01/02/08 | Official run 3 and pre-buffer validation; reproduction guide drafted |
| 08/12 | G6-09,10,11,13; finalize G7-04,06,07,10,11 | G6-08,12; finalize G7-01,02,03,05,08,09 | Buffer/reruns, four-ADR evaluation, M5/M6 and package complete |
| 09/12 | G7-12 | G7-13 | M7 submission receipt verified |

## 13. Progress tracking

### By phase

| Phase | Total | TODO | IN_PROGRESS | IN_REVIEW | BLOCKED | DONE | Completion |
|---|---:|---:|---:|---:|---:|---:|---:|
| G3 | 4 | 0 | 0 | 0 | 0 | 4 | 100% |
| G4-A | 9 | 0 | 0 | 0 | 0 | 9 | 100% |
| G4-B | 9 | 0 | 0 | 0 | 0 | 9 | 100% |
| G4-C | 7 | 0 | 0 | 0 | 0 | 7 | 100% |
| G4-D | 7 | 0 | 0 | 0 | 0 | 7 | 100% |
| G5 | 7 | 0 | 0 | 0 | 0 | 7 | 100% |
| G6 | 13 | 11 | 2 | 0 | 0 | 0 | 0% |
| G7 | 13 | 13 | 0 | 0 | 0 | 0 | 0% |
| **Total** | **69** | **24** | **2** | **0** | **0** | **43** | **62.3%** |

### By member

| Member | Total | TODO | IN_PROGRESS | IN_REVIEW | BLOCKED | DONE | Completion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bùi Công Huy | 39 | 15 | 2 | 0 | 0 | 22 | 56.4% |
| Nguyễn Văn Huy Hoàng | 30 | 9 | 0 | 0 | 0 | 21 | 70.0% |

### Update rules

- Chuyển `TODO → IN_PROGRESS` khi owner thực sự bắt đầu và ghi link branch/work artifact.
- Chuyển `IN_REVIEW` khi deliverable/evidence sẵn sàng cho reviewer.
- Chỉ `DONE` khi acceptance của task đạt và evidence link cùng reviewer hoặc decision basis áp dụng được ghi; deadline đến không tự đổi status.
- Local dependency evidence của G4-B/G4-C chỉ mở task kế tiếp trên cùng branch; không tự đổi status, progress count hoặc thay thế push/review.
- `BLOCKED` phải ghi blocker, ảnh hưởng milestone, owner xử lý và next review time.
- Khi status đổi, cập nhật summary counts và milestone/critical-path impact trong cùng change.
