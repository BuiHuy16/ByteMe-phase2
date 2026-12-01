# Code Freeze review

> **PRE-INTEGRATION VERIFICATION performed:** [A full](../Evidence/deferred-20261201T103453Z/A08-full-regression.json)164PASS; [campaign](../Evidence/deferred-20261201T103453Z/G5-provisional-C1-campaign.json)45attempts/45eligible/45PASS,0invalid/inconclusive/oversell/lostupdate/targeted5xx; all attempts retained. C2/C4,rollback and finalDB checks pass separately,not claimed as45official rounds. CD compatibility187PASS; D standalone sharedfixture gap preserved. RCA: test-proxy field measurements fixed via getters; stale per-food release unit assertion replaced by exactbatch; no test skipped or rules disabled. Mandatory official G5 rerun on merged A+B+C+D remains; no freeze/JARchecksum approval yet.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: Reviewer G5-07; G5-01/G5-03/G5-06. Hoàng theo vai trò trong tracker; chưa có runtime AFTER hoặc reviewer sign-off mới.
> Nguồn: [tracker](../../phase2/TASK_TRACKER.md), [G3.2 acceptance/ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md).

## Vai trò và entry

Primary G5-07 là Bùi Công Huy; Hoàng reviewer. Chờ G5-01…06 đủ evidence trên integrated source. Main snapshot chưa đạt freeze; không tạo frozen SHA/JAR giả từ HEAD hiện tại.

- [ ] Merge order A→B→C→D và approved scope có records; reviewers hợp lệ.
- [ ] Full integrated test inventory đúng, failures0/errors0, required tests không skip; XML/log còn nguyên.
- [ ] Black-box18 endpoints/public/roles/success-error contract/duplicate account pass, cleanupVerified.
- [ ] C1≥45 overlapping rounds, no oversell/lost update, C2/C4/state/rollback/final DB đúng, targeted5xx0.
- [ ] NO_WAIT trên MySQL có proof từng lock query, typed409/no-store/no automatic retry.
- [ ] B SELECT≤4 ở sizes1/5/20/50,3 app SELECT nonempty, pagination/filter/owner/tie/items/total đúng.
- [ ] C ArchUnit0 reverse dependency/0 cycles + Auth unit/web/MySQL pass.
- [ ] D18/18 matrix,3 roles 403/anonymous 401 unlisted, invocation0 và current public/role nuance giữ nguyên.
- [ ] Docker build/readiness/security/API smoke/OpenAPI conflict documentation/cleanup pass, no config/secret drift.
- [ ] G5 fix log không unresolved P0; full gate sau fix đủ và review thật.
- [ ] Full application SHA, source tree identity, JAR checksum, build command/toolchain và reports cùng artifact ghi vào freeze manifest.
- [ ] Configuration/workload/dataset/schema locks cho benchmark giữ nguyên; BEFORE refs còn immutable; after prep chỉ sau approval M4.

## Manifest tối thiểu — PENDING values

Full application SHA, repository/documentation SHA riêng, executable diff/clean state, build timestamp/toolchain, JAR filename/hash, schema checksum, test report checksums/run IDs, four merge SHAs, lock hashes, known accepted limitations, owner/reviewer/date. `sha256sum target/application.jar` chỉ chạy sau build đúng frozen source; không hash artifact cũ rồi coi freeze pass.

## Reject conditions

Bất kỳ P0, missing runtime gate, evidence khác SHA, unreviewed change hoặc test gate bị skip → chưa freeze. Lịch04/12 không tự mở freeze. Hoàng ghi findings/request evidence, không thay Huy ký approval hoặc sửa tracker ở đợt docs.

## Checklist hoàn tất

- [ ] Entry dependencies đủ; source SHA/artifacts/evidence thật được ghi.
- [ ] Failure/skip/limitation được giữ, reviewer thực tế kiểm acceptance.
- [ ] Chưa đủ evidence thì PENDING/INCONCLUSIVE, không tự PASS hay DONE.

## Hardening 01/12 — freeze hard stops

OD08 giữ approved all G5gates/four merges/no P0/fullappSHA/JARchecksum. Template/baselinePF14/capabilityPF20/branchC39 pass đều **không** đủ freeze. Huy owner,Hoàng review;currentreadinessBLOCKED. Need reviewer-approved A-03 budget+appproof,deterministicC1evidence≥45 eligible,BCintegrationfix/gates,D18/probe/contextgates và Docker/API/cleanup.

Nếu nguồnJDKpreflight21.0.12.1 khác benchmarklock21.0.13,không dùng preflighttoolchain làm AFTERcompatibletreatmentmanifest. Huybuildlockedbundle sau freeze,verifyexacttoolchain/hardware/comparator;no officialAFTER ở hardening. Stop on missingproof/mixedSHA/JAR/unknownskips,không tựđổiacceptance theo hạn04/12.
