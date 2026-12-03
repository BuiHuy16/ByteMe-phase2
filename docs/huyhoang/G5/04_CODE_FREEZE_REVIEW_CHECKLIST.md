# Reviewed freeze readiness và manifest contract

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Đủ criteria/provenance trước official AFTER

**Phạm vi / Task IDs:** Huy freeze owner, Hoàng reviewer; no actual freeze record here · G5-07 review; G5-01/03/06.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## Current state

A/B merged, C/D pending, official G5 not run, no actual reviewed freeze/JAR treatment record. Planned 04/12 date không tự freeze. `target/application.jar` nếu tồn tại không được hash rồi mặc định là frozen artifact.

## Mandatory check list (actual proof pending)

- [ ] FourmergedG4SHAs/order A→B→C→D và real review/decisionbasis đúng scope; B09 /C/Dstatusreconciliation handled authorized.
- [ ] G5-01 full integrated inventory/XML/log/source pass;0fail/errors/unexplainedskips.
- [ ] G5-02 API 18 operations/public roles/payload/errors/Cduplicatecontract+cleanup verified byHuy, Hoàng reviews.
- [ ] G5-03≥45eligibleC1actualoverlap/nooversell/lost update/targeted5xx; C2/C4/rollback/reversed/cancel/final DB + actual NOWAIT typed 409/no-store/no autoretry.
- [ ] G5-04sizes1/5/20/50 captured≤4/3appnonempty, page/filter/owner/items/total/snapshot unchanged.
- [ ] CArch0reverse/0 cycle/full production imports/Auth regression preserved; Bbusinesslibraryban passes unchanged.
- [ ] D72 matrix/registered 3 roles 403+an on 401/counter 0/error headers/context isolation/publicnuances/ownership preserved.
- [ ] G5-05 Docker build/readiness/smoke/OpenAPI/security/cleanup/config locks checked by owner; no secret leakage.
- [ ] G5-06 all findings disposition/retest/noP0; actual no-fix-needed only if justified by completed runs.
- [ ] Actual reviewer/owner sign-off and known accepted limitations; OD01/ A03 proof scope disposition explicit, no invented approval.

## Freeze manifest và exact future commands

Manifest includes full application SHA/executabletree andseparateddocsSHA, fourmergeSHAs, clean/reviewed diff state, source/build/toolchain timestamps, JAR filename/size/SHA256, schema/workload/dataset/configuration locks, test report/case/manifests checksums, all gate IDs/results/skips, accepted limitations/owner/reviewer/date. Build must be exact reviewed source, not old jar.

```bash
git rev-parse HEAD
git status --short
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress verify
sha256sum target/application.jar
```

Reuse completed exact-source verify/build artifact if valid; don'trepeatwithoutneed. HistoricalpreflightJDK21.0.12.1 not same as benchmark locked 21.0.13; Huybundlebuildmustuseexactlockedtoolchain/binary checksums. KeeponehardwareIntelgroup/config; onlyreviewedapplicationtreatmentchangesacrossBEFORE→AFTER.

## Reject/closure

AnyP0/missing gate/unreviewedchange/mixedsource/provenance/unknown skip→no freeze. HuyrecordsactualM4decision, Hoàng reviews; noofficialtrackerchangehere. CP7 suppliesfreeze/G6 handoff. New appchangeafterfreeze triggersnewSHA/JAR/refreeze/groupequivalence; no deadlinewaiver ormanifestbackfillfromtemplate.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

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

</details>
