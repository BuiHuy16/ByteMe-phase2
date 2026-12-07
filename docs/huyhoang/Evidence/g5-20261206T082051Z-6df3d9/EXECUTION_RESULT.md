# G5 integrated execution result — g5-20261206T082051Z-6df3d9

**G5-01 REVIEW_READY / PASS recommendation · G5-03 REVIEW_READY / PASS recommendation · G5-06 REVIEW_READY / NO_FIX_NEEDED (tested scope).** Owner Nguyễn Văn Huy Hoàng; reviewer Bùi Công Huy; actual reviewer decision **PENDING_REVIEW**. No official tracker update, Git publication, freeze or AFTER benchmark.

## Tested identity and environment

- Live remote and tested commit: `2e1d54b1daedc2babb0fef9b64d557f4df8852cb`; clean detached worktree `/tmp/g5-20261206T082051Z-6df3d9-source`. Main tree `c33a9504268817c0a98f2fae94a77cd876bdc236`; production subtree `2f000eb414c4c45ebfb005a3cccbec3402535811`; test subtree `167368709a9d6fe477ff49284044a46ac8fc46b6`. Empty patch SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Root main553e9fc/branch/dirty work preserved; four merge ancestors confirmed. PR9/10 actual metadata and current authority copies in source/environment.
- JDK21.0.12.1 copied out of original target to `/tmp/g5-20261206T082051Z-6df3d9-jdk21`; Maven wrapper3.3.4/distribution3.9.11; Spring Boot3.5.16, Data JPA3.5.13, Hibernate6.6.53.Final, JDBC9.7.0, Testcontainers1.21.4, Surefire3.5.6.
- Docker29.1.3 daemon works under authorized elevated execution; sandbox denies socket. No sudo/chmod/group/system Java change. Dedicated Testcontainers preflight passed and self-closed. All six suite MySQL containers observed as8.4.13/InnoDB/REPEATABLE-READ; image ID/digest and actual queries recorded. Separate observational root connections report timezoneSYSTEM; app connection-init UTC config and timestamp regression remain unchanged, not conflated with that root-session value.
- Other services already use8080 and database ports; MockMvc/ephemeral mapped MySQL ports avoid them. No shared/production database, benchmark, manual foreign-container cleanup or volume removal.

## Actual results

Full wrapper `verify` ran **2026-12-06T08:23:17.988529Z → 08:25:45.846993Z**, exit0, BUILD SUCCESS.21 classes/140 methods/**275 invocations**,0 failures/errors/skips, inventory deltas0. No profile or bound Failsafe test was omitted. Subsets: Arch7, AuthIntegration8, D82, concurrency61, NOWAIT4, query8 (subsets, not added again).

C1 campaign reuses exactly45 repeated cases from that full run: attempted45, eligible45, passed45, failed0, ineligible0, infrastructure0, harness0, inconclusive0. Each has committed stock10/two carts7 fixture, distinct real transaction-bound connection IDs, holder Food lock before contender SQL/rollback before holder commit,201/409 CONCURRENT_UPDATE/no-store, final stock3/order1/items7/winner cart0/loser7.0 oversell/lost update/unexpected5xx/partial commit. Raw-to-XML repetition mapping and SHA256-bound sidecars preserve all45 attempts.

C2:201/409, final stock8/order1/quantity2/cart empty, sequential400 EMPTY_CART. C4 observed admin200/checkout409 → stock20/order0/loser cart3.17/20 both-success are approved allowable serial outcomes, not asserted as both observed in this deterministic schedule. Reversed multi-Food stock3/7/order1, cancellation returns stock10/order CANCELLED/release once. Two later-food rejections, intentional clear-fault500, six held-lock production routes all restore expected DB state. Intentional500 is one named rollback case, not unexpected contention5xx. Batch6/mutation3/transition tests verify validate-all-before-mutate/aggregation/overflow/timestamps.

NOWAIT contender Cart **4.190973ms**, Food **3.515596ms**, Order **3.015754ms**; holder **3200.632819 / 3200.164055 / 3200.203819ms** respectively. Actual FOR UPDATE NOWAIT/MySQL3572/typed Spring causes, independent connections, holder still active, marker rollback,409 CONCURRENT_UPDATE/no-store/no Retry-After/vendor leakage and post-conflict lock reuse passed. Budget applies at approved warm repository-call boundary, not end-to-end API SLO. Staged adapter proof complemented by six production-route cases. No production retry found; each repeated C1 contender attempts Food lock SQL once.

B page sizes1/5/20/50 each3 application SELECT/3 captured/0 collection fetch. C architecture0 cycles/reverse dependency; repository/service causes and Auth contracts pass. D72 role cases +4 unlisted +3 invalid bearer +2 infrastructure +1 context isolation pass, denied controller invocations0. D matrix uses real production chains with mocked decoder/services; it does not replace Huy's independent black-box/Docker checks.

## G5-06 and limits

Actual [defect register](defects/register.json) empty for tested scope; [closure](review/g5-06-closure.json) records **NO_FIX_NEEDED**. No production/test/config/dependency/CI/schema change, so no focused rerun or second campaign was needed. Existing pre-integration results are not counted. No discarded business failure or rerun-until-green.

Exact transaction IDs and physical unlock instants are NOT_AVAILABLE; monotonic transaction-bound connection/events plus latch/SQL/rollback/commit ordering establish required overlap. Sidecars clearly label observed boundaries/upper bounds. Raw G4/provisional strings remain unchanged and are interpreted against current source/approved OD01/OD02 in sidecars. Forty-five scheduled rounds are finite evidence, not proof for all interleavings. Huy-owned G5-02/04/05 and G5-07 acceptance/freeze remain outside this closure and pending owner evidence/review.

## Review and reproduction index

- [Preflight gate](environment/preflight-gate.json), [suite MySQL observations](environment/suite-mysql-observations.json), [cleanup](environment/cleanup-verification.json).
- [Exact argv/source/UTC/exit](reports/run.json), [full raw Maven log](reports/maven-console.log), [Surefire XML](reports/surefire-reports/), [source identity](source/identity.json), [inputs/config hashes](source/input-hashes.json), [protocol snapshots](source/protocol/).
- [Full regression and testcase inventory](analysis/full-regression.json), [expected source inventory](analysis/expected-inventory.json), [campaign](analysis/campaign-summary.json), [45 per-round records](analysis/rounds/), [raw case data](raw/).
- [C2/C4/DB audit](analysis/database-invariants.json), [all related raw scenarios](analysis/required-scenarios.json), [NOWAIT](analysis/nowait-verification.json), [query](analysis/query-counts.json), [security](analysis/security-boundary.json), [RTM26](analysis/rtm-results.json).
- [G5-06 closure](review/g5-06-closure.json), [review checklist](review/REVIEWER_CHECKLIST.md), [SHA256 manifest](SHA256SUMS).

Reproduce in a new clean isolated checkout at exact SHA, select JDK21, verify Docker/MySQL/image identities and default isolation, then use literal reports/run.json argv with a new absolute evidence directory and corresponding empty-patch hash. No shared DB/environment secrets. Raw reports and45 case evidence must be archived before another command. Scripts under analysis/tools document actual orchestration; they depend on session state paths and must be adapted to new unique paths, not blindly run against a sealed package. Verify manifest from package root with `sha256sum -c SHA256SUMS`. Review supplement belongs in a new package; never alter sealed raw results.
