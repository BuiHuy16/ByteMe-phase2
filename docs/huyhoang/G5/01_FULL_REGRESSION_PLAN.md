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
