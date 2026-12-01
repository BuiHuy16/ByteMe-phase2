# Evidence index và provenance

## Current deferred-review run `deferred-20261201T103453Z`

[Completion/counts](deferred-20261201T103453Z/completion-final.json),[A full164](deferred-20261201T103453Z/A08-full-regression.json),[D matrix111](deferred-20261201T103453Z/D02-D04-authorization.json),[CD full187](deferred-20261201T103453Z/D06-CD-full-regression.json),[D standalone](deferred-20261201T103453Z/D06-standalone-full.json),[45roundcampaign](deferred-20261201T103453Z/G5-provisional-C1-campaign.json),[D05-only patch](deferred-20261201T103453Z/D05-owned-auth-blocks.patch). Each runJSON identifies exactargv,JDK,UTCstart/end,exit,baseSHA,workingtreepatchSHA256 and reports; sibling `.patch`,`.log`, `-surefire/` and `-cases/` artifacts exist. Sourcebasealone does not identify uncommitted implementation. GeneratedSQL/exceptionchains/HTTPresponses/timelines/DBstates retained percase. Final-provenance +SHA256SUMS identify complete finalpackages.

InitialA03 measured0ns/connection0 was invalid proxyfield observation; [limitation](deferred-20261201T103453Z/A03-initial-measurement-limitation.json) and correctedrun retained. InitialtargetedAunitfailure retained; corrected exactbatch assertion rerun. Dstandalone sharedAuthfailure retained,not hidden by CDsuccess. Do not pool differentSHA/patchscope evidence or use artifactcount as qualitymetric. Allnewresults local/provisional,officialacceptancepending. Old77+153 manifests retained unchanged.


## Current implementation evidence — 01/12/2026

Nguồn hiện hành [execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md); raw run `implementation-20261201T080424Z`. Tất cả result dưới đây là BEFORE/test-first hoặc regression trên independent branches,không AFTER integrated acceptance. Reviewer Huy PENDING. Không sửa/xóa old hardening/official evidence.

| ID / tasks | Actual artifact | Verified result / limits |
|---|---|---|
|E-EX-PROVENANCE /A01,D01 |[provenance](implementation-20261201T080424Z/provenance.json),[commands/times/exits](implementation-20261201T080424Z/execution.json) |Same baseSHA; two independent worktrees; source/patch/harness hashes; host JDK unchanged |
|E-EX-A01-INITIAL /A01 |[initial counts](implementation-20261201T080424Z/A01-01-counts.json),[initial source patch](implementation-20261201T080424Z/A01-source.patch) |Initial3PASS/4fail/1error; repository observer harness defect retained;not C1/C4 proof |
|E-EX-A01 /A01 |[corrected counts](implementation-20261201T080424Z/A01-02-counts.json),[tested patch](implementation-20261201T080424Z/A01-02-source.patch) |5PASS/3ExpectedRED,0error/skip; SQL/actual transaction timelines/fresh DB snapshots in A01-cases. No application NOWAIT proof |
|E-EX-A01-FINAL /A01 |[final counts](implementation-20261201T080424Z/A01-04-assertion-review-counts.json),[final patch](implementation-20261201T080424Z/A01-04-assertion-review-source.patch),[final-state](implementation-20261201T080424Z/final-state.json) |5PASS/3ExpectedRED; self-review strengthens response/order/cart assertions; current653-line harness; no weakened assertions or production changes |
|E-EX-D01 /D01 |[counts](implementation-20261201T080424Z/D01-01-targeted-counts.json),[tested patch](implementation-20261201T080424Z/D01-01-targeted-source.patch) |76PASS/3ExpectedRED,0error/skip; registered probe authenticated200/calls1,anonymous401/calls0 |
|E-EX-REG-A /A01 |[counts](implementation-20261201T080424Z/A01-03-regression-counts.json) |50 existing regression testsPASS; not integrated G5 |
|E-EX-REG-D /D01 |[counts](implementation-20261201T080424Z/D01-02-regression-counts.json) |32 existing regression testsPASS; not integrated G5 |
|E-EX-REVIEW /B01,C01 |[review handoff](implementation-20261201T080424Z/review-handoff.json) |Cached refs rechecked, independently verified old raw evidence reused only at sameSHA; B-R01 stillopen |

Case JSONs preserve all attempts. Each Surefire XML copy strips system properties/redacts sensitive logging; counts/failures/assertions retained. Full original generated reports remain in each worktree target and may be overwritten by later Maven commands; persisted copies above identify each execution. SHA256SUMS manifest in run directory verifies persisted artifacts (excluding itself). Initial A01 recorder mislabeled working_tree text as main; provenance explicitly corrects branch identity with immutable actual patches/baseSHA. See ledger for review limits.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Khảo sát30/11/2026 · `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`. Read-only discovery; không chạy application/test/benchmark.

## Phân loại evidence

Existing historical evidence không đồng nghĩa application AFTER pass. VERIFIED dưới đây chỉ cho phép kiểm tra read-only đã thực hiện (CRC/checksums/XML/ancestry). OBSERVED record là nội dung report có sẵn, không phải test đã chạy lại. Planned evidence slots chưa tạo directory/file hay kết quả giả.

| ID dùng trong bộ docs | Artifact có thật | Mức xác minh / ý nghĩa |
|---|---|---|
|E-G3 |[G3 review](../G3/ARCHITECTURE_DECISION_REVIEW.md) + Git ancestors |VERIFIED decision/publication artifact nội bộ; không live PR approval |
|E-BEFORE-TEST |[G2.1 full suite summary](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md) |Historical baseline90-pass record; XML totals kiểm lại dưới đây |
|E-BEFORE-API |[G2.2 black-box](../../phase2/evidence/g2.2/2026-11-19/black-box/summary.md) |OBSERVED baseline API/Docker record, không integrated G5 |
|E-BEFORE-C |[G2.3 concurrency](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md) + c1/c2/c4 raw JSON cùng thư mục |OBSERVED historical runtime defect/guard; không rerun |
|E-BEFORE-Q |[G2.3 query](../../phase2/evidence/g2.3/2026-11-19/query/summary.md) + q1-order-listing.json |OBSERVED capturedSELECT4/8/23/53, không source inference đơn thuần |
|E-BEFORE-INTEL |[Locked aggregate](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md) / [JSON](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json) |OBSERVED official BEFORE group02/04/05; CRC/hash checked independent dưới đây |
|E-BRANCH-B |Cached B ref + [review](../Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) |OBSERVED code/local-gate prose; raw runtime review PENDING |
|E-BRANCH-C |Cached C ref + [review](../Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) |OBSERVED code/local-gate prose; raw runtime review PENDING |
|E-A/E-D/E-G5/E-AFTER/E-FINAL |PLANNED slots trong collection guide |PENDING, không có evidence AFTER đầy đủ ở tree khảo sát |

## Read-only verification trong khảo sát30/11

Parse 12 Surefire XML lịch sử: tests=90, failures=0, errors=0, skipped=0. VERIFIED tổng trong artifacts lịch sử, không chạy lại suite, không claim snapshot mới90 pass.

| ZIP hiện có | SHA256 checked | CRC | Nội bộ SHA256SUMS |
|---|---|---|---|
| [g25-before-20261121T081712Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T081712Z-evidence.zip) | `f38404aa04d631a8312a0570cb1a9584288ecbf1f6a0e0c26130125c444ad38d` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T103301Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T103301Z-evidence.zip) | `7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T144102Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T144102Z-evidence.zip) | `ed49c58fe9585661d1187385550db18292d5f1e69363194dec9b043f177fad77` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T145826Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T145826Z-evidence.zip) | `9379e5661e7fd292230f4abec109b8f29b5034fbb0c1e092b8f7e9d0b0a7a51f` | OK | 62 checked,0 mismatch |
| [g25-before-20261121T151926Z-evidence.zip](../../phase2/evidence/g2.5/2026-11-21/g25-before-20261121T151926Z-evidence.zip) | `c2925ebc19f8d23dd242cdc12d8f2922631739dacf569b23b859ae1c9c0222cf` | OK | 62 checked,0 mismatch |

CRC/hash không tự xác minh benchmark semantic validity hoặc tất cả telemetry/comparator gates. Những kết luận semantic nhóm Intel theo existing locked report; không ghi đã rerun comparator/aggregator trong khảo sát30/11. AMD01/03 vẫn giữ riêng.

## Toàn bộ evidence documentation inventory

Các paths dưới tồn tại; việc liệt kê không cấp status PASS cho mọi nội dung. Early BLOCKED/PENDING và later recovery/remediation cùng được giữ, latest applicable record phải đọc theo ngày/scope/provenance.

| Artifact tài liệu | SHA256 |
|---|---|
| [docs/phase2/evidence/g2.1/2026-11-19/README.md](../../phase2/evidence/g2.1/2026-11-19/README.md) | `728b7a212c1d6d6fa052b4bcb59744db2beffab2ff33faa9ed2a1d8148306247` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/README.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/README.md) | `8ca1df675753d48966f87822baa75f8bc08274d4642f48a45c84ad92429c0c25` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/docker-environment.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/docker-environment.md) | `ae9221b2ffc4abce46f6b112a2fbc2d1d1ecbda604dd3ae750ee1b054eea043e` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/full-suite/summary.md) | `d3f25025ee8bd6c559b2e4aa86e21519b3146b24f51f3aa9b55d1abd7d43f6b3` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/git-provenance.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/git-provenance.md) | `6adbff18a8223e668553bc8fbd05190b53e58251396c89075a73e486f1616b45` |
| [docs/phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/integration-database/summary.md](../../phase2/evidence/g2.1/2026-11-19/follow-up-docker-recovery/integration-database/summary.md) | `ba164caa8078627e243fdd9587ca0f6459da0f7e692eb73251b594428945115c` |
| [docs/phase2/evidence/g2.1/2026-11-19/full-suite/BLOCKED.md](../../phase2/evidence/g2.1/2026-11-19/full-suite/BLOCKED.md) | `5a30bcb1cf4b48d24aacf77e200fcfba4815245a5add47486bbe60da54a1c3d2` |
| [docs/phase2/evidence/g2.1/2026-11-19/integration-database/BLOCKED.md](../../phase2/evidence/g2.1/2026-11-19/integration-database/BLOCKED.md) | `11686d3c92a397627c4c40db23dc437acc206bcbb6a80718fd05faf0a764537d` |
| [docs/phase2/evidence/g2.1/2026-11-19/non-docker/summary.md](../../phase2/evidence/g2.1/2026-11-19/non-docker/summary.md) | `ab734d081f841b5fc8885e32c1299311a75aca94b4728183c4536a5cba409b35` |
| [docs/phase2/evidence/g2.2/2026-11-19/README.md](../../phase2/evidence/g2.2/2026-11-19/README.md) | `1d94b2a04e8e017feeecece462a9eebf76f10a43f8902d5b0f55aabe662f5685` |
| [docs/phase2/evidence/g2.2/2026-11-19/black-box/summary.md](../../phase2/evidence/g2.2/2026-11-19/black-box/summary.md) | `660c2dd1feccd83a82c6f6109ead1e7cb5c59434473fc2b2ff1ec00f2c3bc99f` |
| [docs/phase2/evidence/g2.2/2026-11-19/build/summary.md](../../phase2/evidence/g2.2/2026-11-19/build/summary.md) | `ac9e1189c83a45373ddcb14da22be16cb243828ae555be9805dfd3cf8435a5e2` |
| [docs/phase2/evidence/g2.2/2026-11-19/cleanup/summary.md](../../phase2/evidence/g2.2/2026-11-19/cleanup/summary.md) | `a76045cd1c8d5830f2e793687614dab22530d225f472a9cc5802a2059e9e4cc1` |
| [docs/phase2/evidence/g2.2/2026-11-19/database/summary.md](../../phase2/evidence/g2.2/2026-11-19/database/summary.md) | `01ea7f2bd7526d7bc75d24de0d0b5086334675485440636484d04397eb2fef63` |
| [docs/phase2/evidence/g2.2/2026-11-19/deployment-manifest.md](../../phase2/evidence/g2.2/2026-11-19/deployment-manifest.md) | `52aa64039c22bf5363abd022e62c8f4b892ebaea5b8fdf48a84ba99b3a41ddc8` |
| [docs/phase2/evidence/g2.2/2026-11-19/preflight.md](../../phase2/evidence/g2.2/2026-11-19/preflight.md) | `2ea2dcf99dc2ffdfee3ec2cfbb2d30a55397ac292b5ce147d7591aee3dbc0bdf` |
| [docs/phase2/evidence/g2.2/2026-11-19/provenance.md](../../phase2/evidence/g2.2/2026-11-19/provenance.md) | `b2046a7b4cbea3587699670537392dfdc38e5baf7c2b738ebf81df795e83d701` |
| [docs/phase2/evidence/g2.2/2026-11-19/startup/summary.md](../../phase2/evidence/g2.2/2026-11-19/startup/summary.md) | `3b0a22911c63f79c1f3c4dfb885e170d3e74f7d491d5732bb80b3c38ee8bbc94` |
| [docs/phase2/evidence/g2.3/2026-11-19/README.md](../../phase2/evidence/g2.3/2026-11-19/README.md) | `fe8cf2174e774154990787bc1d627dba848b3d700076c5a96bb2e77efb203f73` |
| [docs/phase2/evidence/g2.3/2026-11-19/cleanup/summary.md](../../phase2/evidence/g2.3/2026-11-19/cleanup/summary.md) | `dc1b6ce16e2d50f3ffe31e9e2d73bd41e0a32c03ddd2172912dbbdd47f2ee2a4` |
| [docs/phase2/evidence/g2.3/2026-11-19/concurrency/summary.md](../../phase2/evidence/g2.3/2026-11-19/concurrency/summary.md) | `b24cf3fe9aa183baa52d1f2bfe06ce31c6ae6cdb4b5ad5db653fed2a3e7ec709` |
| [docs/phase2/evidence/g2.3/2026-11-19/environment/baseline-and-environment.md](../../phase2/evidence/g2.3/2026-11-19/environment/baseline-and-environment.md) | `3d2841b2e21097198b27c09004d23084bb742c9409d2587ba226ec10bc497901` |
| [docs/phase2/evidence/g2.3/2026-11-19/query/summary.md](../../phase2/evidence/g2.3/2026-11-19/query/summary.md) | `49cd6017e28ffac41e8f17b50ed4301f9bb815c92aeb4d91c40dc0e24a05c27c` |
| [docs/phase2/evidence/g2.4/2026-11-20/README.md](../../phase2/evidence/g2.4/2026-11-20/README.md) | `5b72996117d40ee61996066666efe5538c3bf72c834435d9514987104e099f10` |
| [docs/phase2/evidence/g2.4/2026-11-20/configuration-lock.md](../../phase2/evidence/g2.4/2026-11-20/configuration-lock.md) | `beab1087cca30d1c323cf0d00bdab968fbab44e9d817d1a6bfe65893dad99afb` |
| [docs/phase2/evidence/g2.4/2026-11-20/platform-decision.md](../../phase2/evidence/g2.4/2026-11-20/platform-decision.md) | `88f321d84a1d31cc06d798c688997e05c9c3abb6add1ba653d4c09ed990da2f0` |
| [docs/phase2/evidence/g2.4/2026-11-20/smoke-summary.md](../../phase2/evidence/g2.4/2026-11-20/smoke-summary.md) | `aa4108ed4ad5fcb3d57d67f6d92e1647e302e61e716c4a752a1e26cf2cc43658` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/README.md](../../phase2/evidence/g2.4-k/2026-11-20/README.md) | `605f359858bf4c4e595aa19f7b668ad69d0e97d640bc4781f55a8bd268b007b9` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/remediation/README.md](../../phase2/evidence/g2.4-k/2026-11-20/remediation/README.md) | `264e809291456961d25fede2ccfe39d90859d0df572c5d92d9d9becaa56bab69` |
| [docs/phase2/evidence/g2.4-k/2026-11-20/static-validation.md](../../phase2/evidence/g2.4-k/2026-11-20/static-validation.md) | `06fc73e271fba294a5d0d4f4d9434321e467ef01ef0a1b3881d9a373c6069c51` |
| [docs/phase2/evidence/g2.4-k/2026-11-21/ACCEPTANCE.md](../../phase2/evidence/g2.4-k/2026-11-21/ACCEPTANCE.md) | `b09961f7b39f640280532dea511f3dc28caf792a9bfe51cd82ab0b9ddf596fe7` |
| [docs/phase2/evidence/g2.4-k/2026-11-21/proc-io/README.md](../../phase2/evidence/g2.4-k/2026-11-21/proc-io/README.md) | `49056d307637589c79e128ba80db34ab26bbe801dbf4c6003ef311c045d77b7e` |
| [docs/phase2/evidence/g2.5/2026-11-21/FINAL-RESET-RATE-LIMIT-REMEDIATION.md](../../phase2/evidence/g2.5/2026-11-21/FINAL-RESET-RATE-LIMIT-REMEDIATION.md) | `274c31def7e001582ff41061b292dbaaa988225acb52e4e903269b869369e5e2` |
| [docs/phase2/evidence/g2.5/2026-11-21/G2.5.2-LOCAL-ACCEPTANCE.md](../../phase2/evidence/g2.5/2026-11-21/G2.5.2-LOCAL-ACCEPTANCE.md) | `30d583ec44e443e4e717b776590e7bf214bcc6ab2e6c0361dab235b4f6f421f1` |
| [docs/phase2/evidence/g2.5/2026-11-21/VMRSS-REMEDIATION.md](../../phase2/evidence/g2.5/2026-11-21/VMRSS-REMEDIATION.md) | `86326fe91d291287b69ff59de95b6481648a5a9c60e5e8cd104dcd1d6ebab641` |
| [docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md](../../phase2/evidence/g2.5/2026-11-21/before-baseline-intel.md) | `db60d0f8aee26e4898b70824b7c4ae6e000d84bc25573f509fe2ec999a1e3ac8` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-01/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-01/acceptance.md) | `9c86598785ed98a203aabd2fdb1cf6b0950aa3fc6923218218b75632938618b3` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-02/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-02/acceptance.md) | `834b3615ad805dbd1f95d176361a237dc4434e1a1817a8835c8f9c3ad38a407a` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-03/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-03/acceptance.md) | `43024ed3a9e2a63aa6fcdcf80c22e877875d114cf4dca0bec58fb05a3225daff` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-04/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-04/acceptance.md) | `b5b3789fec961659d2d013a916bc0f9ea26c1a80626efe38b0d644c548c7d221` |
| [docs/phase2/evidence/g2.5/2026-11-21/run-05/acceptance.md](../../phase2/evidence/g2.5/2026-11-21/run-05/acceptance.md) | `cec8c2085536dfed633e872a77475427ff9ba0900582d17c03e1eba59a010466` |

## Limitation / next action

Chưa verify live GitHub/CI/PR approvals; chưa có A/D runtime, full integrated/freeze hay AFTER official report. Huy cung cấp raw branch/integration reports; Hoàng collect theo guide khi dependencies mở. Evidence index chỉ đường đến artifact, không thay acceptance review.

## Hardening01/12 — evidence mới có thực

Evidence run [executionmetadata](hardening-20261201T061747Z/execution.json),[preflightreport](PREFLIGHT_EXECUTION_REPORT.md). Metadata mỗi recordedstep có EvidenceID/source SHA/cwd/working tree/environment/exact command/start/end/elapsed/exit/artifact/reviewerPENDING. Logs/XML redact credentials;XML bỏproperties nhưnggiữtest/failurestructure. BEFOREhistoricalZIPs không bị overwrite.

| Evidence ID / loại | Task liên quan | Actual result / artifact | Scope và reviewer |
|---|---|---|---|
|PF01…11 / preflightenvironment |A-01,D-01 readiness |Java17default→task-local21available,Wrapper/Docker/resources/portchecks;[ledger](hardening-20261201T061747Z/execution.json) |Khôngglobalinstall/configchange;reviewPENDING |
|PF12/PF13 / build+dependencies |A-01,D-01 preconditions |compile/testcompileexit0;resolved versions;[compile](hardening-20261201T061747Z/PF12-test-compile.log),[deps](hardening-20261201T061747Z/PF13-resolved-dependencies.log) |Khôngpackage/freeze/applicationacceptance |
|PF14 / currentbaseline |A-01,D-01;G5baselineinput |90/90 pass,0 failure/error/skip;[counts](hardening-20261201T061747Z/PF14-test-counts.json),[XMLdir](hardening-20261201T061747Z/PF14-surefire/) |MainexactSHA,no newA/Dimplementation;reviewPENDING |
|PF17-B / branchtests |reviewB-01…06,B-R01 |26 tests/1Archfailure;query8/service13 pass;[counts](hardening-20261201T061747Z/PF17-B-counts.json),[log](hardening-20261201T061747Z/PF17-branch-B.log) |BranchsnapshotEAF,noAintegration;Huy ownerfix/Hoàng review |
|PF17-C / branchtests |reviewC-01…06 |39 selectedtestsallpass;[counts](hardening-20261201T061747Z/PF17-C-counts.json),[log](hardening-20261201T061747Z/PF17-branch-C.log) |Notmain integratedorCmerge/signoff |
|PF21-B01 / expectedRED |reviewB-01 |8 invocations/3 failures;[counts](hardening-20261201T061747Z/PF21-B01-counts.json) |Before5323603,sizes5/20/50RED,denominatorretained |
|PF21-C01 / expectedRED |reviewC-01 |7 tests/2 failures;[counts](hardening-20261201T061747Z/PF21-C01-counts.json) |Beforebe286ed,reverse/cyclegateRED |
|PF19/PF20 / isolatedDBcapability |A-03 feasibility,notacceptance |MySQL8.4.13vendor3572,~125 ms,holder~3.5s,rollback/independentconnections;[result](hardening-20261201T061747Z/PF20-capability-result.json),[source](hardening-20261201T061747Z/CapabilityProbe.java.txt) |NativeJDBC+manualconverter,notapphint/query/HTTP;OD01NEEDS_APPROVAL |
|PF22/PF23 / staticbytecode |A-03 compatibility |MySQLDialect/Springtranslationlocalartifactinspection;[ledger](hardening-20261201T061747Z/execution.json) |Notruntimeapp generatedSQLproof |

ExistingE-BRANCH-B/Cparagraphsngày30/11“rawpending”làhistorical;PF17/PF21 bổ sungrawđộc lập. Integratedpost-mergeevidence/appA03/Dnewgates/G5freeze/officialAFTER vẫnPENDING. ExploratoryPF18logs khôngcaptureexecutiontimestamp,nêuNOT_CAPTURED,khôngtimedproof;PF22/23làrecordedstaticcommands. HashmanifestSHA256SUMS cho rawrun tạo sau validation,khôngbămthamchiếutới filechưa có nhưproof.
