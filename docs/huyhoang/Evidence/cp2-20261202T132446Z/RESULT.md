# CP2 — B-R01 runtime verification

Tested commit: `553e9fc35c6509f7980d8749931a00402bbc375b` (main A+B). Fix: `ce68896154d41a3961c68760232c3b26612623d9`, B head `3398fb1c5b6cb832ace1aa1f8183b3f5f959487f`. A `f81378c` → A merge `c63ece3` → fix → B head/main ancestry confirmed. Live-ref observations and baseline are in [preflight](preflight.json) and [baseline manifest](baseline-and-source-manifest.json); cached B eaf2597 is stale.

**FIX_CONFIRMED_BY_TEST — TECHNICAL_CLOSURE_RECOMMENDED. Official acceptance unchanged.**

| Suite | Tests | Failures/errors/skips |
|---|---:|---:|
| ArchitectureTest | 5 | 0/0/0 |
| OrderServiceTest | 13 | 0/0/0 |
| OrderQueryCountIntegrationTest | 8 | 0/0/0 |
| Total | 26 | 0/0/0 |

Exit 0 / BUILD SUCCESS; UTC start 2026-12-02T13:25:29.940709+00:00, end 2026-12-02T13:26:25.789124+00:00. One Maven application-test invocation, fresh build in Git-archive isolation, all executed source/test/resource/POM/Linux wrapper bytes match tested commit; root changes preserved. See [run metadata](run.json), [raw console](maven-console.log), [raw Architecture XML](surefire-reports/TEST-org.example.ArchitectureTest.xml), [raw service XML](surefire-reports/TEST-org.example.OrderServiceTest.xml), [raw query XML](surefire-reports/TEST-org.example.OrderQueryCountIntegrationTest.xml).

Exact command from `/home/hoang/ByteMe-phase2/target/cp2-20261202T132446Z/source`, with JAVA_HOME set per process to `/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21` and its bin prepended to PATH:

```sh
./mvnw --batch-mode --no-transfer-progress -Dstyle.color=never -Dtest=ArchitectureTest,OrderServiceTest,OrderQueryCountIntegrationTest test
```

Java Temurin 21.0.12.1+1-LTS, Maven Wrapper 3.9.11, Docker client/server 29.1.3, Testcontainers 1.21.4, MySQL 8.4.13. Exact image identity and prerequisite commands/exits: [versions](runtime-versions.json), [preflight](preflight.json). No shared database used; Testcontainers seeded/mutated only its disposable test database. Automatic cleanup completed, existing running containers preserved: [lifecycle](container-lifecycle.json).

Static review: OrderService.list has no Spring Data pagination import or PageRequest usage; primitive page/size cross the repository boundary. PageRequest.of is in the repository default wrapper. ArchitectureTest rules unchanged, all five current A+B rules PASS; C's two additional rules are outside this source. [Fix diff](B-R01-fix.diff), [static source](static-source-review.txt).

At page sizes 1,5,20,50 each: **3 application SELECT / 3 captured statements / 0 collection fetches**. Existing tests assert one ordered/limited ID SELECT with no join, one LEFT JOIN items fetch with no LIMIT, one explicit COUNT, no per-order lazy query. Scope/status/type filters, stable ties/page ordering, totals, empty/out-of-range pages, zero/multiple items and DTO contracts pass. [Query count output](query-count-output.txt), [SQL evidence](sql-evidence.json), [source excerpts](SQL-and-list-test-contracts.java.txt). The existing StatementInspector does not print SQL strings: retained evidence proves runtime SQL-shape assertions and measured counts, not a raw emitted SQL transcript. No logging/configuration override or test instrumentation added.

A/B compatibility: service unit regression covers checkout, cancel, transitions/ownership; A-owned mutation methods and lock queries/annotations compared with f81378c are unchanged. [Static compatibility](AB-static-compatibility.json). This run does not rerun A concurrency/NOWAIT/full regression or prove official G5, C/D integration, HTTP API end-to-end or performance outcomes. Historical full 175 owner-recorded result is not recreated by these 26 tests.

No test failure or source defect found in CP2 scope. Recommend technical closure of B-R01 on this SHA; request actual PR7 review/CI evidence and authorized B09 reconciliation separately. No official approval granted; tracker/ADR unchanged. Next eligible checkpoint: CP3 readiness/handoff inspection with Huy. C 8d4dc39 is not integrated into A+B; D-05 must remain blocked until C prerequisites and approved integrated base exist.

Updated only execution ledger, B review, evidence index, RTM and risk register plus new CP2 evidence. [Scope/document validation](scope-and-document-validation.json) checks protected inputs, historical artifact hashes, dirty D/CD worktrees, refs, task coverage and current Markdown links. Two preparation-only export helper failures are recorded in [preparation attempts](preparation-attempts.json); neither ran application tests. Historical reports/manifests/raw evidence preserved. Root stale Surefire output not reused.

[SHA256SUMS](SHA256SUMS) seals this package; verify from this directory with `sha256sum -c SHA256SUMS`. Manifest excludes itself. Raw reports were copied unchanged from this run; no secrets/tokens are intentionally reproduced in this report. Pattern-scan scope is recorded in [content check](raw-evidence-content-check.json).
