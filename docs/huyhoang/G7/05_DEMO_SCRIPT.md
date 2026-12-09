# Demo runbook — G7-08

**REVIEW_READY document**, prepared 2026-12-09T11:00:09.246270+00:00; Huy review pending. The four G4 merge prerequisites are DONE. This runbook covers all four ADRs, measured observations, trade-offs, limits and fallback. **Rehearsal NOT_RUN**: G7-10 belongs to Huy and requires G7-09. No application/test/benchmark was started here. This document is not a completed demo or proof that a live fallback was exercised.

## Delivery identity and default demonstration mode

Use frozen application `780193d86361833453c771c74174de83f9b55c0b` and owner-attested JAR `75cb655…`; show [freeze manifest](../../phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json) and [diagrams](02_ARCHITECTURE_DIAGRAMS.md). Default under the current unverified live environment is an **explicitly labelled evidence walkthrough**, not a live benchmark/test claim. No runtime secrets, JWTs, private keys or connection credentials are displayed. Source and evidence links pin their real revisions.

Operators: Hoàng explains architecture/A/D/correctness; Huy explains owner B/C/benchmark/reproduction material when present. Showing existing owner evidence is not taking over the benchmark task. If Huy is unavailable, keep the source/evidence narrative within documented results; do not improvise an owner acceptance.

## Twelve-minute walkthrough

| Time | Action / existing artifact | Exact claim and limitation |
|---|---|---|
|0–1min | Show freeze and source identity; open D1/D2 | Single layered deployable; user-space Kaggle differs from Compose; external JAR bytes not remeasured here |
|1–4min | Show D3, G5campaign45 and official C4 evidence |45eligibleG5overlaprounds with0targetedviolations; C4 37/45→0/45; officialC1 0→0is regression only; no live run implied |
|4–6min | Show D4, query-count result and B5 table |Captured4/8/23/53→3/3/3/3; official page20digest22→3is separate; rows examined can rise |
|6–8min | Show D5/ArchitectureTest evidence |Zero reverse dependency/cycle; local exceptions and cause-preserving translation; qualitative maintainability benefit |
|8–10min | Show D6, matrix/probe raw paths |72role combinations;4unlisted actualcounter0;82testinvocationsvs81rawJSONfiles; no absolute-security claim |
|10–12min | Show group metrics, incident register and acceptance status |Order-listp95about−24.23%; checkoutp95/p99+6.08%/+8.23%, rate−7.43%;20/20candidatecriteria not final acceptance; Run3/409/I/Olimits retained |

Artifacts: [G5 result](../Evidence/g5-20261206T082051Z-6df3d9/EXECUTION_RESULT.md), [G5 campaign](../Evidence/g5-20261206T082051Z-6df3d9/analysis/campaign-summary.json), [query result](../../phase2/evidence/G5-04/result.json), [published G6 report](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/02_CORRECTNESS_EVALUATION.md), [raw-record index](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/Evidence/g6-review-20261209/offline-review.json), [candidate matrix](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md), [incident dispositions](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/01_BENCHMARK_INCIDENT_PROCEDURE.md), [Q&A](06_DEFENSE_QA.md).

## Safe read-only preparation commands

These display already existing identity/evidence; they do not start tests or a rehearsal. Replace no values with secrets.

```bash
git show 780193d86361833453c771c74174de83f9b55c0b:src/main/java/org/example/service/OrderService.java
git show 780193d86361833453c771c74174de83f9b55c0b:src/main/java/org/example/config/SecurityConfiguration.java
```

Before any later live demonstration, confirm G7-10's actual prerequisites, authorization, isolated environment, operator/window and approved artifact; preserve the command/source/exit/evidence. Existing test selectors in the historical snapshot are **not instructions to run now**. Do not repeat275tests/45rounds merely for display. A future application fix would invoke the frozen-change workflow, not a demo shortcut.

## Fallback and stop conditions

| Trigger | Required response |
|---|---|
| Missing JAR/runtime/Docker permission or slow startup | State “archived evidence walkthrough”; show known hashes/source/results. Never call archived output live. |
| Source/JAR or evidence checksum mismatch | Stop affected live claim; preserve mismatch and escalate to owner. Use only clearly scoped verified archive. |
| Unexpected5xx, invariant or role/counter mismatch | Preserve all evidence; do not rerun until green or hide a failed attempt. |
| Missing network access | Use existing local G5/baseline/diagrams and pinned downloaded material if already available; mark unavailable remote material rather than fabricate it. |
| Time overrun | Keep four-ADR source/evidence/status narrative; omit optional live work or polish, not limitations. |
| Submission package not yet approved | Do not claim demo preparation is G7-11package or G7-12receipt. |

## Review checklist and unperformed work

- [x] Four ADRs, evidence, metrics, negative results, limitations and fallback covered.
- [x] Actual known source/artifact references; candidate results clearly labelled.
- [x] No claim of new application execution, successful rehearsal or submission.
- [ ] Huy reviews runbook; publish only after new authorization.
- [ ] Huy later runs eligible G7-10rehearsal and records actual success/failure/fallback evidence.

<details>
<summary>Previous preparation snapshots — preserved verbatim</summary>

# G7-08 demo preparation — current integrated source

Updated 2026-12-06T16:44:59.450801+00:00. Owner Nguyễn Văn Huy Hoàng; reviewer Bùi Công Huy. **PERMITTED_PRE_DRAFT_COMPLETE / REHEARSAL_NOT_RUN / FINAL_INPUTS_PENDING**. Audience: project reviewer/class defense; objective: demonstrate four approved mechanisms, exact evidence and limitations in15 minutes. This session prepares commands only; it runs no application tests, deployment, rehearsal or benchmark.

## Entry, identity and authentication

[Exact G7-08 requirement](https://github.com/BuiHuy16/ByteMe-phase2/blob/2e1d54b1daedc2babb0fef9b64d557f4df8852cb/docs/phase2/TASK_TRACKER.md): draft/final runbook must cover concurrency, query, dependency boundary, fail-closed evidence/trade-offs/limitations/fallback. Four G4 merges DONE unlock preparation. A final frozen delivery rehearsal still needs Huy's actual source/JAR and authorization; it is separate G7-10, not completed by this script.

Current verified reference SHA **2e1d54b1daedc2babb0fef9b64d557f4df8852cb**. Root main553e9fc is dirty/stale; never demo by checkout/reset/clean there. Use a fresh authorized isolated clean checkout at the actual approved delivery source. If delivery source differs, inspect impact and use source-applicable evidence; do not relabel old2e1d54b results as the new treatment.

Primary demo mode is evidence walkthrough plus optional existing JUnit/MockMvc+real MySQL tests; no HTTP8080 listener is needed, avoiding other running services. Required startup: verified JDK21, wrapper3.9.11, Docker daemon access and MySQL8.4/Testcontainers image availability. Tests start isolated database/server contexts automatically and self-clean. Never point DB_URL to shared/user/production databases.

Authentication is provided by existing TestAuthKeys/TokenIssuer or the D suite's explicit mocked decoder; do not invent production endpoints/tokens or print JWT/private keys. Concurrency fixture commits seed users customer4/5, admin1, employee2 and uses actual production security/service transactions. D fixture caller labels ANONYMOUS/CUSTOMER/EMPLOYEE/ADMIN are test inputs, not deployed credentials. For a live deployed API supplement, use only Huy's approved isolated deployment/auth setup from final reproduction guide; its source/project/ports/keys must be verified first. Live unlisted403 alone does not prove registered-handler invocation0.

## Future startup/preflight commands — not run here

Run Bash in the approved isolated checkout. `DEMO_JDK` is an existing verified JDK21 directory outside a target that could be cleaned; the G5 copy `/tmp/g5-20261206T082051Z-6df3d9-jdk21` is an observed example, revalidate availability. `DEMO_EVIDENCE_PARENT` is an authorized external evidence directory. No Maven clean.

```bash
: "${DEMO_CHECKOUT:?set isolated approved checkout}"
: "${DEMO_APPROVED_SHA:?set actual approved delivery commit}"
: "${DEMO_JDK:?set verified stable JDK21}"
: "${DEMO_EVIDENCE_PARENT:?set absolute evidence parent}"
cd "$DEMO_CHECKOUT"
export JAVA_HOME="$DEMO_JDK"
export PATH="$DEMO_JDK/bin:$PATH"
test "$(git rev-parse HEAD)" = "$DEMO_APPROVED_SHA"
test -z "$(git status --porcelain=v1 --untracked-files=all)"
java -version
./mvnw --version
docker version
DEMO_RUN=$(mktemp -d "$DEMO_EVIDENCE_PARENT/demo-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
mkdir "$DEMO_RUN/raw" "$DEMO_RUN/reports"
git rev-parse HEAD 'HEAD^{tree}' HEAD:src/test > "$DEMO_RUN/source-identity.txt"
git diff --binary HEAD > "$DEMO_RUN/working-tree.patch"
DEMO_PATCH_SHA=$(sha256sum "$DEMO_RUN/working-tree.patch" | cut -d ' ' -f 1)
```

Fixtures are committed per test in disposable MySQL, initial food1/2 stock10/active; C1 two carts7, C2 same cart2, C4 admin20/checkout3. Query test seeds50 scoped orders with2 items plus scope/tie/zero-item fixtures. Do not manually mutate shared databases or fake these results with HTTP status alone.

##15-minute sequence — planned allocations, not measured rehearsal

| Time | Presenter / action | Expected behavior from verified source | Exact fallback |
|---|---|---|---|
|0–2 min | Hoàng: show exact source/four merges, architecture report and claim boundaries | Layered monolith; all four ADRs integrated; G5 proof vs human acceptance/freeze separated | [Updated architecture report](01_ARCHITECTURE_IMPROVEMENT_REPORT.md) |
|2–6 min | Hoàng: C1 timeline/DB, C2/C4, rollback and NOWAIT | C1 one201/409, stock3/order1/winner0/loser7; C2 stock8/one commit/sequential400; C4 observed20/order0 after checkout conflict; typed409/no-store/atomic rollback | [45-round campaign](../Evidence/g5-20261206T082051Z-6df3d9/analysis/campaign-summary.json), [DB records](../Evidence/g5-20261206T082051Z-6df3d9/analysis/database-invariants.json), [NOWAIT](../Evidence/g5-20261206T082051Z-6df3d9/analysis/nowait-verification.json) |
|6–8 min | Huy: two-step ID page/fetch/count source and captured queries | Sizes1/5/20/50 each3 SELECT/0 lazy collection fetch; stable pages/scopes/DTO/zero-item roots | [Query measurements](../Evidence/g5-20261206T082051Z-6df3d9/analysis/query-counts.json), [G5-04 review](../Reviews/G5-04_QUERY_PAGINATION_TECHNICAL_REVIEW.md) |
|8–10 min | Huy: ArchUnit/exception mapping source and assertions |7 rules pass,0 reverse imports/cycles; duplicate409 and generic persistence error/cause semantics intact | [Architecture XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.ArchitectureTest.xml), [Auth mapping XML](../Evidence/g5-20261206T082051Z-6df3d9/reports/surefire-reports/TEST-org.example.service.AuthServiceExceptionMappingTest.xml) |
|10–13 min | Hoàng: existing allowed/wrong-role/unlisted/invalid-bearer security cases and context proof |72 role cases, denied controller0; registered probe3 roles403/anonymous401, invalid bearer401, production chains isolated | [D82 audit](../Evidence/g5-20261206T082051Z-6df3d9/analysis/security-boundary.json), [G5-02 review](../Reviews/G5-02_BLACK_BOX_TECHNICAL_REVIEW.md) |
|13–15 min | Both: trade-offs/performance boundary/Q&A | Query efficiency established; finite schedules and mock/live scopes explicit; official AFTER metrics pending, no invented improvement | [Q&A](06_DEFENSE_QA.md), [current input boundaries](../G6/02_CORRECTNESS_EVALUATION.md) |

Huy owns B/C quantitative/reproduction material; Hoàng owns A/D correctness and prepares script/Q&A. Cold MySQL/JVM starts can exceed allocated live segment: prepare an authorized warm runtime earlier or use verified evidence fallback, never silently skip initialization or claim archive is live output.

## Existing targeted commands for a later authorized rehearsal

Use a fresh `$DEMO_RUN` per command or archive reports before the next one. Save literal argv/start/end/exit/log/XML/raw JSON and source properties; below is the exact existing selector set. The full45 campaign is **not** needed for demo: show its already sealed evidence, run only a representative existing case when authorized. These commands are not executed in this preparation phase.

```bash
./mvnw --batch-mode --no-transfer-progress -Dstyle.color=never   "-Dbyteme.evidence.dir=$DEMO_RUN/raw" "-Dbyteme.source.sha=$DEMO_APPROVED_SHA"   "-Dbyteme.patch.sha256=$DEMO_PATCH_SHA" -Dbyteme.concurrency.profile=TARGET_LOCK_CONTENTION   '-Dtest=OrderConcurrencyIntegrationTest#c1DistinctCartsCannotCommitMoreUnitsThanInitialStock+c2SameCartCommitsAtMostOnceWithoutServerError+c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome+clearFailureAfterOrderSaveRollsBackAllDatabaseEffects' test   > "$DEMO_RUN/reports/adr001.log" 2>&1
DEMO_EXIT=$?
printf '%s\n' "$DEMO_EXIT" > "$DEMO_RUN/reports/adr001.exit"
cp -a target/surefire-reports "$DEMO_RUN/reports/adr001-surefire"
```

Other exact selectors (same provenance/exit/archive procedure, unique output directories):

```bash
./mvnw --batch-mode --no-transfer-progress -Dtest=RepositoryNowaitIntegrationTest test
./mvnw --batch-mode --no-transfer-progress -Dtest=OrderQueryCountIntegrationTest test
./mvnw --batch-mode --no-transfer-progress '-Dtest=ArchitectureTest,org.example.repository.RepositoryExceptionTest,org.example.repository.MySqlAccountRepositoryTest,org.example.service.AuthServiceExceptionMappingTest,AuthWebAndServiceTest' test
./mvnw --batch-mode --no-transfer-progress -Dtest=FailClosedAuthorizationTest test
```

Each uses selected JAVA_HOME/PATH. Add the same byteme evidence/source/patch properties whenever case JSON is needed; do not accept UNRECORDED provenance as delivery evidence. NOWAIT test uses real ORM/repository/test adapter and GlobalErrors; production-route complement already exists in `realMutationRoutesMapHeldLocksTo409AndRollback` (six parameterized invocations) if a later reviewer requests it. It is not necessary to rerun all related tests for a short evidence walkthrough.

## Troubleshooting and fallback

| Trigger | Required handling |
|---|---|
| Source/JAR not approved or changed | Stop live claims, capture mismatch, obtain Huy source/freeze inputs; use source-labeled archive only |
| Docker denied/unavailable/image pull/port issue | Diagnose authorized access, never chmod socket or stop foreign services; use sealed evidence fallback |
| Unexpected assertion/5xx, wrong stock/query/role | Preserve command/log/XML/DB and classify real failure; no rerun-until-green, expected injected clear-fault500 is named rollback proof only |
| Missing overlap, stale connection/context | INCONCLUSIVE live proof; retain output, inspect harness/provenance; do not substitute HTTP timing for DB overlap |
| Secrets in display/log | Stop display and restrict original; sanitize derivatives under explicit policy, never edit sealed raw evidence |
| Delay/time overrun | Switch to already verified exact-source archive and say so; do not label fallback as a live PASS |

## Ready-to-use rehearsal checklist — all actual rehearsal fields pending

- [ ] Huy supplies approved delivery source/JAR/freeze status and resolves reproduction/runtime access; both confirm authorization/window/operators.
- [ ] Verify source/toolchain/Docker/isolated DB/keys and choose live subset versus archive fallback; no shared database or system-wide changes.
- [ ] Hoàng/Huy rehearse their assigned segments; record actual date/duration/commands/source/status/fallback/corrections and cleanup.
- [ ] Verify all displayed numbers/links/checksums and secrecy, then review actual G7-10 result; no retrospective invented PASS.
- [ ] Wait for workers to quiesce and Testcontainers to remove owned resources; preserve failed state before cleanup. No foreign-container/volume deletion.

Current preparation is complete; **rehearsal NOT_RUN**, final source/AFTER claims and actual human review pending. This does not close G7-10 or bypass G5-07/G6/G7 gates.

<details>
<summary>Historical pre-draft before independent completion06/12/2026 — superseded current-state claims</summary>

# Demo execution script và evidence fallback

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Có exact commands/fixtures/expected outcomes/cleanup

**Phạm vi / Task IDs:** Futureauthorizeddemo, no rehearsalperformednow · G7-08; review G7-10.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Setup / source / roles

Finaldemo saufourG4merges dùng actualdeliverySHA/JAR/Testcontainers or authorized disposable Compose DB; no shared/user DB reset. Huy trình B query/C boundaries/performance inputs, Hoàng trình A concurrency/D authorization. Current main 553e9fc chỉA+B; nếuC/D chưa available thì showclearlylabelledsnapshot/archived evidence, khônggiảfinalintegrateddemo.

```bash
cd /home/hoang/ByteMe-phase2
git rev-parse HEAD
git status --short
TASK_JDK=/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21
```

Check Java 21/Docker disposable fixtures/current task authorization before commands. Useuniqueevidence/source/patch properties từplaybook, no secret output. Existingtestscreatecommittedfixtures/cleanup viaTestcontainers; không manualmutateproductionDBđểdemo.

## Script (10–15phútđềxuất, actualtimingchưarehearsed)

| Step | Exact action / fixture | Expected visible outcome | Fallback |
|---|---|---|---|
| Context | Show diagrams source scopes andfourADRs | Layered monolith/approved scope/actual A+B+C/D status | CurrentRTM/repository provenance |
| BEFOREC1/C4 | Read `docs/phase2/evidence/g2.3/2026-11-19/concurrency/summary.md` andlockedIntelBEFOREsummary |6/15C1/12/15 C4 targeted vsIntel0/45C1/37/45C4, protocols distinguished | Retained historical raw links; no recreatedclaim |
| AFTERC1 | Run existing C1 method be low; stock 10/twocartsq7 |≤1 commit/consumed 7/stock 3/losercartpreserved/201+409/no5xx under target schedule | A08 raw case JSON/campaignhashes/scoped old source |
| C2/C4 | SameCartq2, admin absolute 20/checkout 3 | Atmost1order; C4serial17/20 both successor committed actor state if conflict | Existing C2/C4 fresh DB/timelines |
| NOWAIT/rollback | RepositoryNowaitIntegrationTest actual repositories… | Actual FOR UPDATE NOWAIT/vendor 3572/typed rollback/409/no-store; marker restored | Corrected A03 cases with 276.104467/9.678674/11.979768ms, provisionalonly |
| B query | Huy runs query suite 1/5/20/50 |3 application SELECT/nonempty/captured≤4, scopes/page/DTO preserved | Historical query 8/new B08 recorded proof with limits |
| C architecture | OnC-integrated source run ArchitectureTest /Auth regression |0 repository→service/0 cycle/all rules/Auth 409 generic 500 preserved | C39 /CD 187 snapshot explicitly labelled |
| D security | D tests be low; BEFOREexpectedREDarchive, AFTER72+4+3 |18 roles unchanged; registered probe 3 roles 403/an on 401/counter 0; invalid bearer 401 | Archived D79 /CD187/standalonefailurepresentedhonestly |
| Evaluation | Read actual G6 minimum/criterionledger | Verified frozen comparable metrics or INCONCLUSIVE /NOT_MET, notlocaltimingasbenchmark | Limited evidence report |

## Exact future test commands

```bash
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=OrderConcurrencyIntegrationTest#c1DistinctCartsCannotCommitMoreUnitsThanInitialStock' test
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=OrderConcurrencyIntegrationTest#c2SameCartCommitsAtMostOnceWithoutServerError+c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome+concurrentCancellationReleasesStockAtMostOnce' test
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress -Dtest=RepositoryNowaitIntegrationTest test
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress -Dtest=OrderQueryCountIntegrationTest test
# C rule checks require actual C source; main before C has only5rules:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=ArchitectureTest,AuthIntegrationTest,AuthWebAndServiceTest' test
# D test file must be present on ready D/integratedsource, no test-onlyscopechain leakage:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress -Dtest=FailClosedAuthorizationTest test
```

BEFORE security record: `Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json`,79/3expectedREDvalidroleprobe. Do not checkout/editproductionfallbacklive tocreateBEFORE duringdemo. If live fails, preserve failure/source, explainclassification and use verified same-scope fallback, don'trerununtilgreenunreported.

## Cleanup / rehearsal closure

Wait workers quiescent, archive XML/cases/logs/source hash; Testcontainers cleansowncontainers, optional Compose`down`onlyifsessionownedandauthorized, no`down -v`/sharedvolumedelete. ScriptAPIcleanupneedsactualcleanupVerified; preserve failed DB state until captured. HuyG7-10 records UTC/operators/source/JAR/scenarios/outcomes/duration/fallback/corrections/cleanup; Hoàng reviews. Noactualrehearsal PASS record exists now. Afterinputsfinalized, updatescriptclaimsandRTM, notprocedurefromscratch.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Kịch bản demo và fallback

## Local automated rehearsal completed; integrated rehearsal pending

Actual component rehearsal is the recorded A164PASS and D79PASS/CD187PASS,not an interactive integrated-site demonstration. Reproduce using selectedJDK21,isolatedMySQLTestcontainers and unique evidence directory. Never point tests at sharedDB.

```bash
TASK_JDK=/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21
# A worktree: show two carts stock10/q7,one201/one409,stock3,oneorder.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw '-Dtest=OrderConcurrencyIntegrationTest#c1DistinctCartsCannotCommitMoreUnitsThanInitialStock' test
# A worktree: real Cart/Food/admin/Order held-lock HTTP409 and rollback.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw '-Dtest=OrderConcurrencyIntegrationTest#realMutationRoutesMapHeldLocksTo409AndRollback' test
# D worktree:72matrixcases+4registeredunlisted+3invalidBearer.
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw -Dtest=FailClosedAuthorizationTest test
```

Expected outcomes above come from [actual recorded run](../Evidence/deferred-20261201T103453Z/completion-final.json). Demo fixtures are committed beforeworkers,barrier/latches prove DB overlap,not simultaneousrequeststart alone. Show stock/order/cart snapshots and SQL/timelineJSON instead of secrets/tokens. Failure fallback: retain original failedrun,identify environment/harness/application cause; use immutable recorded evidence labelled recorded,never claim live success. If actualintegrateddemo unavailable,explain separatebranchscope and requiredfutureintegratedrehearsal.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-08; reviewer G7-10. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## Preconditions / ownership

Sau bốn G4 merge, isolated demo DB, known application/JAR/source, seed/fixture do runbook quản lý, token tạm không xuất hiện slide/log. Huy trình query/benchmark và Auth boundaries; Hoàng trình concurrency/security/correctness. Đây là đề xuất phân vai theo ownership, chưa là rehearsal record. Final claims chỉ sau G6 evidence.

| Bước | Thao tác demo | Điều cần chỉ ra | Fallback evidence |
|---|---|---|---|
|1 Context |Hiển thị diagram As-Is/To-Be, four ADR rationale |Giữ layered monolith, scope nhỏ theo findings |Source/G3 decision records |
|2 C1 |Hai CUSTOMER cartq7 stock10; release synchronized checkout trong DB demo |≤1 order, stock3, loser cart intact, expected409/no5xx; final DB thật |Recorded raw rounds/test reports đã verify; không nói live thành công nếu live fail |
|3 C4 |Admin absolute20 và checkoutq3 stock10 |Both success chỉ17/20; conflict thì state đúng committed actor |Raw timeline + final DB + original BEFORE summary |
|4 Rollback/Order |Show forced failure report và same-order cancel/status |Không partial stock/header/items/cart; release once |MySQL integration reports cùng SHA |
|5 Query |Huy list size1/5/20/50 với items, inspect counts/page |BoundedSELECT≤4,3 appSELECT nonempty; output/order/owner unchanged |SQL capture/query-count tests, không dùng demo latency làm benchmark |
|6 Architecture |Huy show reverse imports BEFORE, gate AFTER |0 direction/cycle violations; Auth409 ACCOUNT_CONFLICT preserved |ArchUnit/Auth raw reports |
|7 Security |Hoàng chạy matrix và test-only registered unlisted probe |18/18 policy;3 roles 403/anonymous 401,counter 0 |Surefire + invocation/assertion evidence; synthetic route không deploy production |
|8 Evaluation |Đọc locked BEFORE/AFTER group/status |Same hardware/config/application group; metrics/limits/trade-offs |Nếu NOT_MET nói thiếu minimum, show limited-evidence report |

## Timing và cleanup

Đề xuất10–15 phút, tập trung verified evidence; không chạy official benchmark trong buổi demo. Chạy checks trước, snapshot fixture, cleanup chỉ namespace demo sau buổi; không reset official evidence DB. Nếu live request fail: giữ error, giải thích classification, chuyển recorded evidence cùng frozen SHA; không sửa số liệu hoặc lặp tới xanh trước hội đồng.

## Rehearsal record cần bổ sung

Date/operators/source/JAR, scenario outcomes, elapsed thực tế, fallback used, incident/cleanup, corrections và reviewer. Huy owner G7-10; Hoàng reviewer, không ghi rehearsal pass trước chạy.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.

</details>

</details>

</details>
