> **Preparation reconciliation 2026-12-06T16:44:59.450801+00:00:** Integrated source2e1d54b now has actual [G5 evidence](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md):275 full-suite/45 eligible C1/C2/C4/NOWAIT/query/Arch/D gates; [G5-02 review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) and [G5-04 review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) recommend approval, human decisions pending. Earlier C/D-unmerged/B-R01-runtime/OD01-pending wording below is historical. G6 execution/evaluation remains BLOCKED: Huy actual G5-07 freeze SHA/JAR, AFTER comparator/smoke/run archives, final minimum decision/aggregate or shortfall not supplied. Available G5 evidence is an input map, not completed G6-08/12 or a benchmark substitute. No incident/no-incident/final evaluation created here.

# Quy trình phát hiện và bảo quản sự cố benchmark

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Hoàng hỗ trợ xử lý sự cố và review các official run do Huy thực hiện

**Phạm vi / Task IDs:** Không tạo bản ghi sự cố hoặc kết luận không có sự cố giả định · G6-08; review G6-01…07/09…13.

**Nguồn tham chiếu chính:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Sổ theo dõi thực hiện](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay kết quả nghiệm thu chính thức.

## Điều kiện bắt đầu, trách nhiệm và hiện trạng

Huy phụ trách freeze, bundle, comparator, smoke, official Kaggle AFTER và tổng hợp kết quả. Hoàng hỗ trợ xử lý sự cố và review tính đúng đắn; Hoàng không tiếp quản việc chạy benchmark. Điều kiện bắt đầu G6-08 là G6-03; tại thời điểm ghi nhận chưa có official smoke hoặc bản ghi sự cố AFTER, nên quy trình ở trạng thái `READY`, sự cố thực tế ở trạng thái `PENDING`. Không kết luận không có sự cố trước khi hoàn tất khoảng thời gian chạy.

## Phát hiện, phân loại và bảo quản

Ghi lại run ID/task, giai đoạn lỗi, thời gian UTC/người vận hành, source/JAR/build/harness/các khóa thực tế, giá trị kỳ vọng và thực tế, log đã loại bỏ thông tin nhạy cảm/manifest/raw ZIP/SHA-256, reset/cleanup/integrity. Bảo quản bundle gốc và lần chạy lỗi trước mọi thao tác khôi phục. Không in token, khóa, mật khẩu hoặc thông tin đăng nhập DB.

| Điều kiện | Phân loại / hệ quả |
|---|---|
| Bất biến W3/HTTP 500 hoặc ngưỡng bảo vệ hiệu năng không đạt dù protocol hợp lệ | Tiêu chí ứng dụng `FAIL`; không tự động phân loại run là `INVALID`; ghi nhận phát hiện, regression và ảnh hưởng đến freeze cho owner |
| Thiếu phase/duration/raw/reset/telemetry bắt buộc/cleanup/integrity | Ứng viên `INVALID` với quy tắc và evidence cụ thể; không điều chỉnh comparator để hợp thức hóa |
| CPU group/config/toolchain/SHA/JAR không khớp | `INCOMPATIBLE` / không tương thích; lưu riêng, không gộp vào aggregate |
| Sự cố Docker/session/network/pull limit/port | Sự cố hạ tầng; Huy chẩn đoán và khôi phục bằng session mới, giữ lại lần chạy cũ |
| Thiếu overlap, fixture không hợp lệ hoặc lỗi harness | Tiền đề của harness không hợp lệ hoặc chưa thể kết luận; owner sửa và kiểm thử lại đúng phạm vi, kèm provenance |

## Lệnh chẩn đoán chính xác (cho đầu vào được cho phép sau này)

```bash
git rev-parse HEAD
git status --short
sha256sum APPROVED_APPLICATION.jar
python3 benchmarks/phase2/kaggle/compare_manifests.py BEFORE_MANIFEST.json ACTUAL_AFTER_MANIFEST.json
```

Các tên file trong lệnh là đầu vào thực tế cần được cung cấp, chưa phải evidence hiện có. Kiểm tra output server đã loại thông tin nhạy cảm, DB digest, lock, thread, GC và tài nguyên theo từng phase trong run package do owner cung cấp; giai đoạn viết tài liệu này không kết nối DB của người dùng, reset hay chạy workload. Trước hết chỉ đọc provenance; các thao tác khôi phục, truy vấn hoặc triển khai thực tế cần được cho phép theo quy trình.

## Báo cáo sự cố, khôi phục và kiểm thử lại

Gắn mỗi phát hiện về source với owner phương thức A/B/C/D và các tiêu chí bị ảnh hưởng. Sửa ứng dụng sau freeze phải qua review, patch đúng phạm vi, SHA/JAR mới, regression bắt buộc, freeze lại và chạy lại nhóm AFTER cùng treatment; không gộp lần chạy cũ và mới. Thay đổi harness/config/protocol cần review về tính tương thích và yêu cầu tạo lại baseline; không thay đổi khóa âm thầm. Với sự cố chỉ thuộc hạ tầng, Huy dùng session mới, attempt ID riêng và phân loại theo kết quả thực tế. Kiểm thử lại phạm vi bị ảnh hưởng trước, sau đó chạy các gate bắt buộc; không bỏ qua gate hoặc sửa raw evidence.

Kết luận sự cố phải có nguyên nhân gốc, ảnh hưởng, owner/reviewer, lỗi và hash đã bảo quản, kết quả khôi phục/kiểm thử lại thực tế, giới hạn và ảnh hưởng đến freeze/minimum gate. Nếu không có sự cố, chỉ lập bản ghi kết luận sau khi các run thực tế hoàn tất, kèm tham chiếu run và khoảng thời gian review. CP7 và [bảng theo dõi ADR](03_ADR_ACCEPTANCE_MATRIX.md) quy định điều kiện minimum `PASS`/`NOT_MET` và nghĩa vụ báo cáo ngay cả khi các run thất bại.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Benchmark incident support

## Provisional evaluation from actual local implementation

|Criterion|Local evidence|Official result / limitation|
|---|---|---|
|ADR001 locks/NOWAIT/rollback/API|[A164PASS](../Evidence/deferred-20261201T103453Z/A08-full-regression.json),SQL/EXPLAIN/typed3572 causes,production409cases|LOCAL_VERIFIED;OD01/proofscope humanacceptance pending; no benchmark latency acceptance|
|ADR001 C1/C2/C4|[45eligibleC1](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json),C2/C4 and cancellation/rollback cases|PRE-INTEGRATION VERIFIED,official integrated/campaign/Intel comparison pending|
|ADR002 query/page|CachedB raw query tests previously verified; B-R01 still architectureFAIL|PENDING ownerfix+integrated source; no takeover|
|ADR003 boundary/Auth|[DetachedCD187PASS](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json),7ArchUnit rules|SelectedC+D localverification; A+B+C+D integration pending|
|ADR004 failclosed|79role/boundarycasesPASS andCD Authregression|LOCAL_VERIFIED; Dsharedpatch/integration/Huy review pending|
|Performance/BEFORE-AFTER|No official frozenAFTER or minimum gate|PENDING/INCONCLUSIVE,not PASS; no metrics fabricated|

G6-08 support readiness: identify applicationSHA+workingtreepatch fromrunJSON; freeze owner must provide reviewed JARchecksum before any official attempt. Diagnose lockerrors via typedcause chain and actual SQL; retain allattempts and classify infrastructure vs correctness vs protocol mismatch. Read-only commands: `git rev-parse HEAD`, `git status --short`, `sha256sum <approved-jar>` (placeholder,not executed freeze proof), SQL/digest/log inspection on authorized isolated run. No actual benchmarkincident/no-incident closure exists; do not invent one or modify frozenapplication without incident approval/refreeze. Huy still owns officialrun. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md).


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G6-08; reviewer G6-01…07/G6-09/G6-10/G6-11/G6-13. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Ownership và hiện trạng

Huy sở hữu toàn bộ official AFTER preparation, smoke, runs, aggregation và quantitative comparison. Hoàng chỉ hỗ trợ incident và review, không tự vận hành benchmark chính thức. Current harness [KaggleSession.run_official](../../../benchmarks/phase2/kaggle/kaggle_runtime.py), [lock](../../../benchmarks/phase2/kaggle/configuration-lock.json), [comparator](../../../benchmarks/phase2/kaggle/compare_manifests.py), [aggregator](../../../benchmarks/phase2/tools/aggregate_runs.py) tồn tại. AFTER evidence chưa thấy trong tree; G6-08 chưa mở vì G6-03 chưa đủ.

## Triage và preservation

1. Huy gửi run ID, frozen application/JAR, actual manifest, phase failure và sanitized logs; Hoàng xác định application vs harness vs environment. Preserve raw ZIP/report/checksums, failed phase, timestamps và reset/cleanup evidence; không sửa archive cũ.
2. Application outcome (business rejection, contention409, performance regression, W3 violation/500) không tự làm harness invalid. Protocol thiếu phase/duration/raw/reset/telemetry/cleanup/integrity mới là invalid-run candidate. CPU mismatch là INCOMPATIBLE, không gọi app defect.
3. Đối chiếu actual manifest với locked Intel BEFORE và SHA/JAR treatment; không chỉnh quota/JVM/pool/DB isolation/dataset/workload/tool versions âm thầm. Root cause record có expected/actual, evidence, owner, patch proposal và effect on comparability.
4. Application fix cần đúng method owner + reviewer, regression/freeze SHA/JAR mới; toàn bộ comparable AFTER group cùng application version, rerun theo workflow. Harness/protocol change có thể làm lock khác: báo điều phối/ADR/protocol review, không tự normalize comparator cho pass.
5. Nếu chỉ infrastructure incident, Huy chạy fresh session/rerun có record; failed/AMD artifacts vẫn archive. Không chạy benchmark từ đợt tài liệu này.

## Review criteria

G6-01 bundle source/build/JAR/schema/workload/dataset checksums; G6-02 comparator/hardware/toolchain/config; G6-03 smoke reset/telemetry/cleanup. G6-04/05/06 attempt records có thể DONE dù INVALID/INCOMPATIBLE nếu attempt/evidence/classification đã lưu; không suy minimum gate pass. G6-07 chỉ gap report; G6-09 cuối buffer08/12 chốt PASS iff≥3 valid comparable Intel same application SHA/JAR, target5 chỉ stretch. G6-10 aggregate khi PASS; nếu NOT_MET thì limited-evidence summary. G6-11 không claim performance acceptance khi thiếu minimum; G6-13 publish report/limitations dù NOT_MET.

## Incident log template

Run/task ID; source/JAR/harness/locks; failure phase; classification/rationale; raw refs/hash; root cause; affected acceptance; owner/reviewer; patch/no-change decision; re-freeze/rerun impact; next action/date; closure. Nếu không có incident khi G6 chạy xong, log no-incident closure cùng run refs, không dùng NOT_APPLICABLE trước khi window hoàn tất.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — evidence layers và entry gate

[Preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md) bổ sung currentmain90 pass,B snapshotArchfailure,C selected39 pass và JDBC NOWAITcapability. Không kết quả nào là officialAFTER/integratedG5 hoặc appG4-A-03 acceptance. Phiên preflight hostJava21.0.12.1 không exactbenchmarklock21.0.13;không compare latency preflight với IntelBEFORE.

G6-08 chờ HuyG6-03,diagnose incident/no-incident record với source/JAR/harness/lockidentity;proposedfix không tự runtimeconfigurationdrift. G6-12 chờ G6-10+G5-01/02,đánh từngcriterion pass/fail/inconclusive từactualrawdata,không thresholdrewrite. Approval/appintegration/runtime thiếu ghi [readiness](../05_IMPLEMENTATION_READINESS_GATE.md)/[decisionregister](../06_OPEN_DECISION_REGISTER.md). Testbaseline/component compatibility không thay MySQLapplication/concurrency/officialminimum≥3 evidence. Stop mismatchCPU/SHA/JAR/protocol,bảo toànfailedruns;NOT_MET vẫn báo limitation và hoàn thiệnG7.

</details>
