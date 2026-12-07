> **Actual G5 execution 2026-12-06T08:29:30.110918+00:00 — current record:** [Run g5-20261206T082051Z-6df3d9](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md) on clean integrated `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`: G5-01 **275/275 PASS**, G5-03 **45/45 eligible C1 PASS** plus C2/C4/rollback/NOWAIT PASS; G5-06 **NO_FIX_NEEDED for tested scope**. All three **REVIEW_READY / HUY_REVIEW_PENDING**. Preflight **GO** using task-local JDK21 and authorized Docker access. This actual record supersedes earlier NOT_RUN/NO_GO statements below for these three tasks only. No source/test fix, official acceptance, tracker DONE, freeze or benchmark. Huy's independent G5-02/04/05 remain pending. [Raw evidence and checksums](../Evidence/g5-20261206T082051Z-6df3d9/SHA256SUMS), [RTM26](../Evidence/g5-20261206T082051Z-6df3d9/analysis/rtm-results.json).

# G5-01 — combined full regression specification

06/12/2026 · Owner Nguyễn Văn Huy Hoàng · Reviewer Bùi Công Huy · **NOT_RUN**. Commands below are for the next authorized execution session. [Master/source authority](00_MASTER_EXECUTION_PLAN.md), [inventory/RTM](06_TEST_INVENTORY_AND_TRACEABILITY.md), [evidence](05_EVIDENCE_COLLECTION_SPECIFICATION.md).

## Environment preflight

| Component | Verified source requirement / execution measurement |
|---|---|
| Java | POM 21; current default is 17.0.21.1 (unsuitable). Existing `target/hardening-20261201T061747Z/jdk21/bin/java -version` reports Temurin21.0.12.1; select per command and revalidate |
| Maven | Wrapper3.3.4, distribution3.9.11 in `.mvn/wrapper/maven-wrapper.properties`; use wrapper consistently; CI uses installed `mvn verify` |
| Spring Boot | Parent3.5.16 |
| Spring Data JPA | BOM2025.0.13 manages JPA3.5.13; verify resolved dependency output before execution |
| Hibernate | Boot dependency POM manages6.6.53.Final; runtime resolved version to capture |
| JDBC | mysql-connector-j managed9.7.0; capture resolved driver/runtime |
| Testcontainers | Boot-managed1.21.4; all six MySQL suites use `mysql:8.4`; capture actual server `SELECT VERSION()` and image digest (tag is mutable) |
| Docker | Current socket access denied; daemon version/image availability NOT_VERIFIED; must resolve authorized access then recheck |
| Isolation | `Isolation.DEFAULT`, InnoDB REPEATABLE READ; record `@@transaction_isolation`, engine and timezone using fixture container only; do not alter globals |
| Resources | Discovery8 CPUs,13Gi RAM (~4.9Gi available),46Gi free `/tmp`, swap effectively full; transient observation, recheck immediately before run; no unapproved numeric resource SLA |
| Database/config | Tests use DynamicPropertySource container URL/user/password; application-test.yml only disables SQL display; TestAuthKeys supplies generated test keys. No shared/production DB, no global reset |

Preflight records `java -version`, wrapper `--version`, `docker version`, `docker info` (redact host-sensitive fields), `docker ps --format` (IDs/ports only), `free -h`, `df -h`, `getconf _NPROCESSORS_ONLN`, `ss -ltn`. Use ephemeral mapped MySQL ports; tests use MockMvc so no application8080 binding is required. Do not stop existing services to free ports. Record TESTCONTAINERS/DOCKER override names and sanitized values; never dump complete environment, Docker auth or credential-bearing DB_URL. External DB_URL/DB_USERNAME/DB_PASSWORD must not redirect tests away from container fixtures. Record AUTH_* overrides by name only and verify TestAuthKeys; no production key files required. Test-only properties below are JVM properties, not application config changes.

## Source and lifecycle

Re-resolve live remote main and compare checkout HEAD/branch/remote URL. Require a fresh isolated clean integrated checkout, not dirty root or assembled patch. Capture full commit, Git tree, `src/main`/`src/test` tree IDs, POM/wrapper/workflow/config/schema/seed hashes and UTC. If no Git metadata in an archive, it is an inspection snapshot and cannot satisfy clean-main source preflight. Preserve any dirty candidate evidence separately and label it candidate.

POM has no custom profiles, Surefire excludes/includes/skip flags, or Failsafe binding. Boot parent supplies Surefire; default names `*Test`, `*Tests` include all21 test classes, including `DatabaseDesignTests` and every `*IntegrationTest`. TestAuthKeys is a helper. No `*IT` class is currently omitted. `verify` runs Surefire tests through package/verify; there is no separate Failsafe test pass today. Reinspect effective POM/profiles at execution; a new IT/profile/plugin requires inventory reconciliation, not silent omission. Avoid `-Dtest` selectors in the full gate, `skipTests`, `maven.test.skip`, exclusions and Docker-disabled test mode.

## Exact future commands

Run Bash in the clean isolated checkout. `TASK_JDK` must be a verified JDK21 directory. Use the absolute existing JDK path only if still available; it is not a benchmark toolchain claim. `TASK_RUN_ROOT` must be an authorized evidence parent outside checkout target, on a filesystem with space. The command creates a unique directory; set it to `docs/huyhoang/Evidence` of the documentation workspace if appropriate. Do not run `clean` in any existing evidence-bearing worktree.

```bash
set -u
: "${TASK_JDK:?set verified JDK21 absolute directory}"
: "${TASK_RUN_ROOT:?set absolute evidence parent}"
export JAVA_HOME="$TASK_JDK"
export PATH="$TASK_JDK/bin:$PATH"
TASK_ENTRY_STATUS=$(git status --porcelain=v1 --untracked-files=all)
TASK_RUN=$(mktemp -d "$TASK_RUN_ROOT/g5-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
mkdir "$TASK_RUN/source" "$TASK_RUN/environment" "$TASK_RUN/raw" "$TASK_RUN/reports"
printf '%s\n' "$TASK_ENTRY_STATUS" > "$TASK_RUN/source/status-at-entry.txt"
TASK_SOURCE_SHA=$(git rev-parse HEAD)
git remote get-url origin > "$TASK_RUN/source/repository-url.txt"
git branch --show-current > "$TASK_RUN/source/branch.txt"
git rev-parse HEAD 'HEAD^{tree}' HEAD:src/main HEAD:src/test > "$TASK_RUN/source/git-identities.txt"
git status --porcelain=v1 --untracked-files=all > "$TASK_RUN/source/status-before.txt"
git ls-tree -r HEAD -- pom.xml .mvn .github src/main/resources src/test > "$TASK_RUN/source/config-and-test-blobs.txt"
git diff --binary HEAD > "$TASK_RUN/source/working-tree.patch"
TASK_PATCH_SHA=$(sha256sum "$TASK_RUN/source/working-tree.patch" | cut -d ' ' -f 1)
java -version > "$TASK_RUN/environment/java.txt" 2>&1
./mvnw --version > "$TASK_RUN/environment/maven.txt" 2>&1
date -u +%FT%TZ > "$TASK_RUN/source/preflight-utc.txt"
```

Require empty patch AND no unexplained tracked/untracked executable files. Prefer zero worktree dirt before starting; if evidence is stored inside execution checkout, explicitly identify only the newly created evidence directory. Record entry status before creating it, too. Verify four merge ancestors using the master record and new remote state. Capture sanitized preflight observations from the table before continuing.

```bash
./mvnw --batch-mode --no-transfer-progress help:effective-pom   -Doutput="$TASK_RUN/environment/effective-pom.xml"   > "$TASK_RUN/environment/effective-pom.log" 2>&1
TASK_EFFECTIVE_EXIT=$?
printf '%s\n' "$TASK_EFFECTIVE_EXIT" > "$TASK_RUN/environment/effective-pom.exit"
./mvnw --batch-mode --no-transfer-progress dependency:tree   > "$TASK_RUN/environment/dependency-tree.log" 2>&1
TASK_DEPS_EXIT=$?
printf '%s\n' "$TASK_DEPS_EXIT" > "$TASK_RUN/environment/dependency-tree.exit"
```

Stop if either command fails or versions/lifecycle are unresolved. These are metadata commands, not official test results. Fresh checkout must have no preexisting target/reports. Save exact command as text before invocation. No tee pipeline is needed; capture the actual Maven exit immediately.

```bash
date -u +%FT%TZ > "$TASK_RUN/reports/start-utc.txt"
./mvnw --batch-mode --no-transfer-progress -Dstyle.color=never   "-Dbyteme.evidence.dir=$TASK_RUN/raw"   "-Dbyteme.source.sha=$TASK_SOURCE_SHA"   "-Dbyteme.patch.sha256=$TASK_PATCH_SHA"   -Dbyteme.concurrency.profile=TARGET_LOCK_CONTENTION verify   > "$TASK_RUN/reports/maven-console.log" 2>&1
TASK_MAVEN_EXIT=$?
printf '%s\n' "$TASK_MAVEN_EXIT" > "$TASK_RUN/reports/maven.exit"
date -u +%FT%TZ > "$TASK_RUN/reports/end-utc.txt"
if [ -d target/surefire-reports ]; then cp -a target/surefire-reports "$TASK_RUN/reports/"; fi
if [ -d target/failsafe-reports ]; then cp -a target/failsafe-reports "$TASK_RUN/reports/"; fi
git status --porcelain=v1 --untracked-files=all > "$TASK_RUN/source/status-after.txt"
```

Archive reports even on failure, including dump/dumpstream and partial case JSON. Do not invoke another test command before preserving reports. Collect query-count output (console), actual SQL/causes, all NOWAIT JSON/explain, D context/role records, concurrency records under raw; class output directories are unique children of the supplied root. G5-03 may use the repeated C1 cases from this exact run after evidence audit. [05](05_EVIDENCE_COLLECTION_SPECIFICATION.md) supplies XML reconciliation and manifest commands.

## Inventory reconciliation and results

Compare every class/method and parameter/repetition in 06 against fresh XML. Current source predicts21 suites,140 annotated methods,275 invocations (not a permanent acceptance count). Resolve missing/duplicate names, unauthorized skips, initialization errors and aborts, not just a green Maven exit. XML testcases and suite counters must agree. Failsafe absent is expected under this POM; if newly configured, include its reports and prevent double counting.

| Result | Conditions |
|---|---|
| PASS recommendation | Correct integrated source, all expected invocations/architecture/security gates pass, exit0, no unexplained failures/errors/skips or missing mandatory tests, complete immutable reproducible evidence |
| FAILED | Actual required assertion/compile/test failure; classified and retained, G5-06 starts immediately |
| BLOCKED | Unsafe DB, incomplete integration, unavailable required Java/Docker/MySQL or unresolved prerequisite prevents valid execution |
| INCONCLUSIVE | Run appears successful but identity, mandatory inventory, raw reports or evidence completeness cannot be established |

No rerun-until-green. A justified corrected-source/environment attempt has a new ID and links the original. Full-regression PASS alone is not G5 acceptance, G5-03 campaign acceptance or freeze.


<details>
<summary>Historical documentation before 06/12/2026 — superseded current-state claims</summary>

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

</details>
