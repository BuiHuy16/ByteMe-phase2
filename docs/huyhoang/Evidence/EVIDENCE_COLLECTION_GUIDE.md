# Hướng dẫn thu thập evidence

> **Executed example:** [commands/timestamps/exits](implementation-20261201T080424Z/execution.json),[provenance](implementation-20261201T080424Z/provenance.json),[review ledger](../IMPLEMENTATION_EXECUTION_LOG.md). Uncommitted test implementations được định danh bằng source patch + SHA256 và harness hash,không bằng baseSHA đơn lẻ. D patch chỉ nằm D worktree, không pretend A source có D file. Always preserve failed/harness attempts and use unique output directory; mock security tests không chứng minh database/NOWAIT acceptance.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Khảo sát30/11/2026 · `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`. Read-only discovery; không chạy application/test/benchmark.

## Evidence schema và quy trình PLANNED

Áp dụng G4-A-01…09/G4-D-01…07/G5-01/03/06/G6-08/12/G7 và reviewer39 tasks. Các nhãn E-A/E-D/E-G5/E-AFTER/E-FINAL là logical slots **PLANNED**, không là thư mục/log đã tồn tại. Dùng root evidence được dự án chấp nhận trong đợt implementation sau, không ghi vào BEFORE hoặc dựng dummy report ở đợt docs này.

Mỗi collection có run ID/date/operator/task/requirement/ADR, branch/full application SHA/repository SHA, dirty diff identity, JAR/schema/harness/toolchain/config/dataset/workload hashes, command/exit/start/end, raw outputs + summary/limitations, reviewer/date và checksum manifest. Lưu observed environment không secrets; không `env` toàn bộ, không chép token/key/password/DB URLs chứa credentials.

| Logical slot | Task / nội dung phải thu |
|---|---|
|E-A-BASELINE |A-01 failing deterministic tests đúng expected defect; source SHA/final DB/timeline |
|E-A-LOCK |A-02/03 generated SQL/current read/holder-contender timings/approved budget/typed exceptions/HTTP409/rollback |
|E-A-GATE |A-04…08 unit/web/MySQL/full reports,snapshots/order/stock/cart invariants và scoped diff |
|E-A-REVIEW |A-09/B-07 real review/approval/merge ref |
|E-D-BASELINE |D-01 source fallback/scope-check + failing registered probe |
|E-D-GATE |D-02…06 18×4 policy outcomes,3 roles 403/anonymous 401/counter 0,headers,context isolation,C/Auth reports |
|E-D-REVIEW |D-07 integrated base/head/gates/reviewer/merge |
|E-G5 |G5-01…07 full inventory/reports,≥45 C1 overlap raw,query/page/API/Docker/cleanup,fix log,freeze manifest |
|E-AFTER |G6-01…13 bundle/manifests/raw metrics/per-round DB/telemetry/reset/cleanup/secret scan/ZIP/checksums,classification/comparator/minimum/assessment |
|E-FINAL |G7 report/RTM/demo/rehearsal/package/receipt/checksums,real acceptance decision |

## Commands và bảo toàn report

Đây là commands hướng dẫn cho phiên verification, không đã chạy ở đợt docs:

```bash
git rev-parse HEAD
git status --short
java -version
./mvnw -version
sha256sum target/application.jar
```

Chỉ hash JAR vừa build đúng source, không dùng file stale. Capture Maven stdout/stderr/exit và target/surefire-reports trước run kế tiếp (Surefire có thể overwrite). Mỗi run ở unique approved output destination; không overwrite run cũ. Không archive toàn Compose resolved config nếu chứa secrets; chọn allowlisted settings và redact.

Mỗi round C1/C2/C4 có actor IDs/roles không token, fixture initial state, request statuses/codes/start-end, transaction/lock observations, final stock/orders/items/carts, expected outcome set và invariant result. Summary giữ tất cả attempts/failures, không denominator đổi âm thầm.

## Provenance và acceptance result

Integrity check CRC/SHA256 trước semantic review. Kiểm report src/JAR/harness cùng intended treatment. Evidence thiếu → PENDING; không đủ protocol/denominator → INCONCLUSIVE; prerequisite chưa đủ → BLOCKED; violation → FAIL; đủ criterion và review mới PASS. Reviewer sign-off không suy từ commit author hoặc plan approval. BEFORE immutable; AFTER minimum3same-treatment Intel, target5 optional; no pooling samples/mixed CPU/SHA.

## Checklist

- [ ] Raw/report/provenance/exit/cleanup/checksums đầy đủ, không secrets.
- [ ] Failures và unavailable telemetry giữ nguyên, không thay NA bằng0.
- [ ] RTM trỏ artifact có thật; placeholders không markdown-link tới file chưa tạo.
- [ ] Người còn lại review criterion/result/limitations theo đúng ownership.

## Hardening01/12 — reproducible record và immutability

Schema bắt buộc mỗi evidence: evidence_id,related_task_ids,source_sha,working_tree/environment,cwd,exact command,started_utc,ended_utc,exit_code,artifact/result/limitations/reviewer_status. Nếu recordlịch sử không cófield,ghi NOT_CAPTURED thay vìsuy từfilemtime. Branchsnapshot cógitarchiveSHA256/exactref/fullSHA;source+uncommitteddiff/testharnesshash nếu coding chưa commit. [Actualpreflight](PREFLIGHT_EXECUTION_REPORT.md) làexamplethật,khôngexpectedoutput.

Metadata baseline/compatibility/actualapptest/officialbenchmark làkhácloại. Vendor3572vàmanualDialectconversion không apphint0generatedSQL/outerrollback/HTTP409;mocktest khôngSQLproof. ExistingBEFORE/G2artifacts chỉbaseline theo source/datecủa chúng. Khôngcopy nóvà đổi nhãnAFTER. Freshuniqueoutdir,mỗi runarchiveXML trước nextMaveninvocation;retainfailedruns và exactcodeSHA. Thu rawlog rồiredactJWT/privatekeys/passwords/BCrypt vàXMLproperties;recordredactionpolicy,giữcount/failurestackstructure. No `env`dump hoặc full Dockerinspect.Config.Env.

Mỗi round/case record requirement/task/TestID,fixture,actors,tx/connection IDs,timeline,request/status/code,exceptionchain,DBbefore/after,side effects,timeout/cleanup,eligibility và PASS/FAIL/INCONCLUSIVE. Checksumrawfiles để review;summary/Markdown có thể cập nhật nhưng không sửaraw results/hashhistory. Reviewer approval/date phải do người có quyền xác nhận,không tựtạo từtestexit0.
