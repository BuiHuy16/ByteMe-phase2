# Official integrated regression runbook

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Thực hiện được ngay khi integrated source và approval đủ

**Phạm vi / Task IDs:** Future procedure; no application tests executed here · G5-01; review G5-02/04/05.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.


## Current execution — CP3–CP5 (2026-12-02T14:58:54.981679+00:00)

C technical approval đã được **Nguyễn Văn Huy Hoàng trực tiếp xác nhận sau merge**: [actual decision](../Evidence/cp45-20261202T145015Z/human-C-reviewer-decision.json). CP3 mở local execution; official tracker không sửa. CP4/D05 và CP5/D06 đã LOCAL_VERIFIED trên **base245eed6 + D patch `591312005d509829844721a2fe42c8aaa77cf06c4d09eb82816a62bde9a5da14`**: [full verify275/275 PASS,0failure/error/skip,exit0](../Evidence/cp45-20261202T145015Z/attempt-02/run.json), [reviewable final patch](../Evidence/cp45-20261202T145015Z/attempt-02/complete-D-candidate.patch). Candidate ở `/home/hoang/ByteMe-phase2/target/cp45-20261202T145015Z/candidate`, không D commit/merge mới; dirty D/root refs giữ nguyên.

D82 gồm72 matrix +4 unlisted/counter0 +3 invalid bearer +1 context isolation (chỉ2 production chains) +2 public health/docs với actual counter. Arch7/Auth8/A concurrency61/NOWAIT4/Bquery8 PASS cùng source; C-owned persistence assertions/fixtures không đổi. First run275PASS được giữ, infrastructure counter metadata được sửa bằng D-only test change rồi full rerun: [correction](../Evidence/cp45-20261202T145015Z/measurement-correction.json).

**D07 REVIEW_READY — chờ Huy review/approval và quyền publish/integration. CP6/7/8 không được mở như official execution:** D chưa merge, chưa có official G5/freeze/AFTER/final acceptance. Không performance improvement claim. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) / [D handoff](../G4-D/07_PR_REVIEW_CHECKLIST.md) giữ detailed provenance, owner actions và [checksums](../Evidence/cp45-20261202T145015Z/SHA256SUMS). Các status prose trước execution này là historical snapshots; không dùng để kết luận C còn thiếu approval hoặc D05 chưa implement.

## Current state và entry

A+B đã trong main 553e9fc; C/D chưa merge. A164, campaign45 và detachedCD187 là pre-integration/compatibility evidence, không official G5. G5-01 cần A09 + B09 + C07 + D07 theo tracker; actual merge record và reviewer/decisionbasis phải được kiểm riêng, không suy từ branch name. Main hiện tại chưa là frozen source.

Entry package gồm actual integrated full SHA, fourmergeSHAs, known executable working-tree state, C/D gates/ownership review, Java 21 per-process, Maven Wrapper 3.9.11, Docker daemon và MySQL 8.4 Testcontainers. Inventory suites/methods/invocations từ source sau integration; không hardcode90/164/175/187 làm expected total. Source/harness changes cần impact analysis và applicable proof.

## Exact future procedure

```bash
cd /home/hoang/ByteMe-phase2
TASK_JDK=/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21
git rev-parse HEAD
git status --short
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --version
docker version
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress verify
```

Trước invocation, chọn unique evidence directory và actual head/complete patch hashes, truyền `byteme.evidence.dir`, `byteme.source.sha`, `byteme.patch.sha256` với giá trị thật. Không ghi token/password/private key/connectionsecrets. Copy rawSurefire XML/text, console đã redact, UTCstart/end/exit, test inventory/case JSON, JVM/image/tool versions vào run package trước command khác. Không `clean`: target đang chứa evidence/CD work tree; khi cần rebuild sạch phải dùng workspace biệt lập được authorize, không xóa archive hiện tại.

Fullsuite có existing repeated C1 method 45 invocations; nếu case evidence đủ eligible, dùng ngay cho G5-03, không lặp campaign vô cớ. [Concurrency runbook](02_CONCURRENCY_VERIFICATION_PLAN.md) quy định eligibility. Required suites gồm A/NOWAIT/rollback, B query/page, CArchrepository→service/cycle/Auth mapping, D72 matrix/registered probe/errors, existing API/service/database/adapter/limiter tests. Failures/errors/unknown skips không được che bằng counts hoặc exclude.

## Huy-owned API / Docker / query tasks và Hoàng review

G5-02 chạy `python3 -X utf8 scripts/test-endpoints.py` trên isolated authorized Compose deployment; script tạo fixtures/kiểm DB/targeted cleanup và không log JWT. Nó sử dụng Compose SQL cùngcwd và BYTEME_BASE_URL; không chỉ trỏ HTTP khác rồi vô tình mutate DB shared. Nếu dùng COMPOSE_PROJECT_NAME riêng, truyền environment đó nhất quán cho Compose và script; ports 8080/3306 phải free/đúng namespace. Docker build/readiness/smoke/OpenAPI/security/cleanup là G5-05 của Huy; Hoàng review true result và config/provenance, không tự vận hành trong phiên docs.

G5-04 Huy cung cấp real MySQL query/page/SQL budget ≤4,3appSELECTnonempty, filters/owner/ties/zero/multi/items/totals đúng. Production deploy không có synthetic probe: Dtest-only proof phải đi cùng APIblackbox, không thêm production endpoint để demo.

## Exit, failure handling, evidence

G5-01 PASS chỉ khi actual integrated source đúng, đủ required inventory,0fail/errors/unexplainedskips, raw reports/source identity và real review. Các G5-02…06 phải có task-specific outputs, cleanup và reviewed unresolved defect log. G5-06 xử lý verified blocker ngay, không đợi mọi verification task; [fix/retest](03_FIX_AND_RETEST_PROCEDURE.md). Không có JaCoCo trongpom nên không claim line coverage từ test count. Không freeze từ fullsuite một mình; G5-07 xét toàn bộ gates. CP6 /playbook là execution prompt sẵn dùng.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Full regression trên integrated SHA

> **PRE-INTEGRATION VERIFICATION performed:** [A full](../Evidence/deferred-20261201T103453Z/A08-full-regression.json)164PASS; [campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json)45attempts/45eligible/45PASS,0invalid/inconclusive/oversell/lostupdate/targeted5xx; all attempts retained. C2/C4,rollback and finalDB checks pass separately,not claimed as45official rounds. CD compatibility187PASS; D standalone sharedfixture gap preserved. RCA: test-proxy field measurements fixed via getters; stale per-food release unit assertion replaced by exactbatch; no test skipped or rules disabled. Mandatory official G5 rerun on merged A+B+C+D remains; no freeze/JARchecksum approval yet.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G5-01; review G5-02/G5-04/G5-05. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Entry / current state

Chờ G4-A-09, G4-B-09, G4-C-07, G4-D-07 merge; main hiện chưa có A+B+C+D. [Historical G2.1 report](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md) ghi90/90 pass ở baseline, không là current integrated run. [CI source](../../../.github/workflows/ci.yml) chạy Maven verify trên feature pushes/PR main; chưa đọc live CI results.

## Procedure PLANNED

1. Ghi branch/full SHA/working tree known diff, merge records A→B→C→D; chỉ source tương ứng application artifact mới được dùng cho freeze. Inventory tests từ source sau merge:90 historical + A/D/B/C additions, kể cả parameterized invocations; không hardcode90 làm expected total mới.
2. Xác nhận Java21, Maven Wrapper, Docker daemon/Testcontainers và image versions; DB test cô lập, không dùng shared deployment. Capture toolchain không credentials.
3. Chạy một lượt đầy đủ, lưu command/UTC start/end/exit và reports trước mọi lượt khác:

```bash
./mvnw test
```

CI required `mvn verify` cần evidence riêng nếu dùng làm gate build. Chỉ dùng `clean` khi đã archive reports trước đó. Không bỏ integration suite hoặc dùng `-DskipTests` cho verification.

4. Đối chiếu discovered suite names với source inventory: A concurrency/NO_WAIT, B query-count/pagination, C two ArchUnit boundary/cycle gates + Auth mapping, D role matrix/unlisted boundary, existing units/web/MySQL/database/limiter/adapter tests. PASS cần failures0/errors0 và không skip gate bắt buộc; infrastructure error là BLOCKED, không pass.
5. Archive target/surefire-reports XML/text, sanitized log, test inventory/counts/skips/elapsed, source hash, required image/toolchain refs. Không sửa XML để làm xanh.
6. Huy owner black-box18 endpoints/role/API contract G5-02; Hoàng review output từ `scripts/test-endpoints.py` và cleanupVerified, bổ sung D synthetic test evidence vì black-box production không có synthetic route. G5-04 Huy query/pagination≤4 cùng filter/owner/stable order. G5-05 Huy Docker build/readiness/API/security smoke/OpenAPI conflict/cleanup; Hoàng review frozen input equivalence.
7. Failures chuyển [fix/retest](03_FIX_AND_RETEST_PROCEDURE.md) ngay; no unresolved P0 trước freeze.

## Exit

Full integrated suite đúng SHA pass, expected gate discover đủ, counts/raw reports có provenance, failures classified và reviewer Huy xem kết quả. G5-01 không đủ một mình để freeze: còn G5-02…06 và G5-07. Không suy line/branch coverage vì POM chưa JaCoCo;18/18 matrix là route-policy coverage.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — baseline không thay integrated acceptance

Current PF14 main 90/90 pass là **preflight baseline**,không G5-01 vì chưa bốnmerges. PF17-B26 tests/1Archfailure và C39 pass là branch snapshots,không combinedsource. G5 phải inventory test count mới sauA/B/C/D,includeparameterizedinvocations,giữ failures/errors/skips và correct SHA/JAR.

Đầu G5 revalidate Java 21/Docker,DBisolation,ports;exact command `./mvnw --batch-mode --no-transfer-progress -Dstyle.color=never test` cùng process JDK21. Fixture/currentdatasource phải testcontainersoverride,không dùng shared8080/8081. ArchUnit B-R01 chưafix là NO-GO integration/freeze. Nếu task/environment/source khácpreflight,không reuse90 pass như currentresult. Failurehandling/recovery theo fixprocedure;fullgate sauapplicationfix trước freeze,không overwrite raw XML/logs.

Các lệnh Maven ở phần lịch sử/spec giả định Java21. Hardening xác nhận host default17: khi thực thi phải dùng per-command `env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw ...` theo playbook; kiểm version ở một invocation không tự đổi JVM của invocation sau. Không thay global profile/config.

</details>
