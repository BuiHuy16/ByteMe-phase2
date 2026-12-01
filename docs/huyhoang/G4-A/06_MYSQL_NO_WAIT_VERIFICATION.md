# MySQL NO_WAIT runtime proof

> **Actual A implementation:** [A full report](../Evidence/deferred-20261201T103453Z/A08-full-regression.json):164PASS,0fail/error/skip; [patch](../Evidence/deferred-20261201T103453Z/A08-full-regression.patch), [45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json). Existing methods now include repository locks,CartService.getItemsForCheckoutLocked,FoodService.reserveStocks/releaseStocks and locked Order mutations. Full source signatures above older PLANNED sections are current only on A feature branch. SQL NOWAIT,PRIMARY range/no-filesort plan,Cart/Order→FoodASC,validate-all-before-mutate,rollback and real API409 proven in local scope; no official latency/benchmark acceptance. Initial measurement0ns was invalid,corrected via proxy getters; use A03-measurement-correction/A08 artifacts. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) records provisional successors,deferred Huy review and rework/retest impact. Official plan/ADR unchanged.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy.
> Task: G4-A-03; prerequisite G4-A-04/G4-A-05. OBSERVED source, PLANNED implementation/test, runtime AFTER PENDING.
> Chuẩn: [ADR-001 / G3.2](../../phase2/03_ARCHITECTURE_DECISIONS.md), [plan A](../../phase2/implementation/G4-A_CONCURRENCY.md).

## Câu hỏi cần chứng minh

`jakarta.persistence.lock.timeout=0` có sinh fail-fast trên Hibernate/MySQL đang dùng và exception có tới API409? Main chưa có locking query; không có runtime proof hiện tại. Không lấy docs nhà cung cấp hay H2 thay proof trên MySQL thật.

## Procedure có thể tái lập sau implementation

1. Capture `java -version`, `./mvnw -version`, resolved Hibernate/MySQL connector/dialect, MySQL actual version/image digest. Query read-only `SELECT @@transaction_isolation, @@innodb_lock_wait_timeout, VERSION();`; không set global variables.
2. Commit fixture riêng cho Cart, Food, Order; xác nhận hai workers có connection/transaction khác nhau. Với từng locking query, T1 BEGIN và acquire đúng row lock, signal holder-ready.
3. T2 start sau holder-ready; gọi đúng repository method trong transaction mới. Capture generated SQL/hints, monotonic elapsed của lock attempt, full exception type/cause chain trong log đã redact.
4. Holder phải còn lock cho đến khi contender kết thúc; release trong finally để harness không treo. Future timeout là protection, không tự được tính no-wait pass. Nếu contender timeout, hủy/release/collect log và ghi FAIL hoặc BLOCKED do hạ tầng có chứng cứ.
5. Team/reviewer duyệt elapsed budget **trước** run. Đề xuất cần duyệt: contender <1s và holder giữ >3s bằng latch deadline, trong khi DB default >budget. Đây chưa phải threshold chính thức. Không cho holder nhả khóa sớm rồi gọi proof PASS.
6. Lặp coverage Cart/Food/Order; thành công phải là typed pessimistic failure được Spring translate. Sau rollback xác nhận transaction mới đọc/ghi được và không partial state.
7. Gọi HTTP mutation trong khi holder giữ lock, assert409 CONCURRENT_UPDATE, no-store, generic JSON không vendor message, không Retry-After/automatic retry. Mock web exception test chỉ xác minh handler, không thay step này.

## Record cần lưu — PENDING

| Trường | Giá trị hiện tại |
|---|---|
| Application/JAR SHA, dialect/version | PENDING runtime |
| Row kind / T1/T2 connection IDs / SQL | PENDING |
| Approved budget + reviewer/date | PENDING — open issue |
| Holder lock lifetime và contender elapsed | PENDING |
| Exception types / mapped HTTP | PENDING |
| DB before/after và rollback proof | PENDING |

## Go/no-go

PASS kỹ thuật chỉ khi SQL/runtime/elapsed/typed mapping và rollback cùng đúng. Nếu hint bị ignore, T2 chờ DB default hoặc error rơi500: không mở gate A-04/A-05. Lưu failure, báo Huy review ADR-001; không đổi native query, DB timeout, retry hoặc isolation trong change này. Ngay cả proof pass cũng không đủ performance acceptance chính thức.

## Checklist sử dụng

- [ ] Đủ dependencies của Task ID theo tracker trước application change.
- [ ] Test, final DB state, source SHA và evidence được reviewer kiểm tra.
- [ ] Không thay schema/isolation/protocol hoặc claim vượt scope.

## Hardening 01/12 — compatibility ladder và approval boundary

Ba lớp kết luận phải tách: (1) resolved Hibernate/MySQL dialect bytecode compatibility (STATIC), (2) JDBC native `FOR UPDATE NOWAIT` trên disposable DB (CAPABILITY_ONLY), (3) actual application locking query/hint, Spring translation/outer rollback/HTTP409 (G4-A-03 ACCEPTANCE). Lớp1/2 không đóng lớp3. Xem [preflight report](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) cho versions/actual outcomes; không copy compatibility inference thành runtime app PASS.

Budget contender<1s/holder>3s hiện **NEEDS_APPROVAL**, không threshold gốc trong ADR/plan. Rationale: chênh rõ với DB default wait, holder vẫn giữ khi contender kết thúc; timer quanh lock attempt sau connection acquisition giảm nhiễu JVM/container warm-up. Limitations: CPU oversubscription/GC/image startup/connection pool queue có thể làm wall time>1s dù SQL NOWAIT; capture pool/lock-attempt t0 riêng, không bỏ end-to-end duration. Team Huy reviewer cần duyệt threshold và warm-up/measurement boundary trước run A-03; AI recommendation không là approval.

Holder lifetime chứng minh bằng events/fresh connection lock observations, không sleep3s rồi phỏng đoán. Future timeout chỉ abort safety. Ghi result của contender trước holder release; nếu holder đã release, proof invalid. Test cover Cart/Food/Order, generated SQL thật theo hint0, typed cause chain và HTTP outer boundary bao cả flush/commit. T2 marker rollback kiểm transaction atomicity; SQL NOWAIT lỗi statement không tự chứng minh toàn transaction rollback.

NO-GO A-04/A-05 khi A-03 thiếu approved budget, hint bị ignore, contender chờ DB default, exception không typed hoặc409/rollback proof thiếu. Preserve raw failure, đề nghị ADR001 review; không native query fallback, global timeout, SERIALIZABLE, retry hoặc expanded generic exception mapper.

## A-03 trước orchestration: cách kiểm mapping mà không vượt dependency

Ở A-03 mới có locking repository methods; `OrderService.create`/admin/order mutations chưa được wire theo A-04…06. Vì vậy không yêu cầu A-03 sửa orchestration trước gate để có production route tranh chấp. Blueprint test-only cụ thể:

1. Dùng repository bean thật (Spring Data/Hibernate, actual hint0/query), test-only transactional gateway bean REQUIRED gọi lookup và giữ marker mutation để kiểm rollback. Gateway chỉ ở test configuration/new A-owned test file, không production hook/service mới.
2. Test-only HTTP adapter gọi **gateway proxy**, MockMvc standalone có `GlobalErrors` thật làm advice. Lock conflict phải phát từ MySQL thật, không `thenThrow` mock. Assert status409/code/no-store/no vendor leak và DB rollback sau exception qua transactional proxy. Context này kiểm ORM→Spring→advice, không JWT/RBAC hoặc production endpoint contract; không add synthetic matcher/endpoint production và không phụ thuộc authenticated fallback.
3. Existing OrderWebTest vẫn giữ mapper regression. Actual checkout/admin/cancel HTTP contention sau orchestration phải được kiểm thêm tại A-06/A-08; A-03 report ghi rõ lớp mapping đã kiểm và phần production route chưa wired. Không dùng test-only adapter để claim real checkout transaction/snapshot đã đúng.

Reviewer Huy phải công nhận scope repo-runtime + actual advice mapping khi xét A-03 exit theo acceptance; nếu yêu cầu interpretation là production mutation HTTP route tại A-03, ghi dependency conflict cần owner/ADR-plan clarification, không tự đảo task order hoặc làm A-04/A-05 trước khi A-03 đạt. Đây là stop condition cụ thể, không architecture change tự thực hiện.

PLANNED test helper names, chỉ nested trong `OrderConcurrencyIntegrationTest.java` mới: `LockProbeGateway` (public static, non-final, Spring-managed proxy) với `void probeCart(long userId)`, `void probeFoods(Collection<Long> foodIds)`, `void probeOrder(long orderId)`; mỗi method public `@Transactional` dùng real repository lookup tương ứng và không catch lock exception. `LockProbeController` (test-only standalone MockMvc adapter) nhận gateway **proxy** bằng constructor. Không tự `new LockProbeGateway` rồi gọi trực tiếp. Test holder khóa đúng Cart.id đã đọc từ fixture trong khi repository lookup theo userId; record cả hai IDs để tránh khóa nhầm row. Helper marker update cùng transactional datasource/connection trước contender lookup, final fresh read phải thấy marker rollback. Các tên/signatures này là proposed test implementation, không existing source và không endpoint production.
