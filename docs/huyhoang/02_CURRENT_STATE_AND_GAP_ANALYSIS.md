# Current state và exact remaining gap theo task

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Tách requirement/implementation/verification/documentation/approval gap

**Phạm vi / Task IDs:** Không coi chuẩn bị tài liệu là task runtime đã làm · 69 tasks.

**Source of truth:** [TASK_TRACKER](../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

| Task | Required outcome (canonical AC) | Actual implementation/source | Applicable evidence | Remaining gap type | Dependency | Next action | Responsible owner |
|---|---|---|---|---|---|---|---|
| G3-01 | Quyết định dự án ghi rõ bốn phương án được chấp thuận, cơ sở và ngày quyết định; không tạo review cá nhân giả | Approved ADR/plans; publication db39c50 /17db6ab/ b10fbe6 | docs/phase2/TASK_TRACKER.md §1 project decision 28/11 +PR4publication | Không có gap của G3 decision/publication | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted | Bùi Công Huy (Hoàng reviewer) |
| G3-02 | Bốn plan `APPROVED`; không còn chi tiết implementation mơ hồ ảnh hưởng G4; owner/reviewer và C/D shared-test contract rõ | Approved ADR/plans; publication db39c50 /17db6ab/ b10fbe6 | docs/phase2/TASK_TRACKER.md §1 project decision 28/11 +PR4publication | Không có gap của G3 decision/publication | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted | Nguyễn Văn Huy Hoàng |
| G3-03 | Quyết định ngày 28/11/2026 giữ nguyên owners/reviewers, method ownership, acceptance và merge order A→B→C→D | Approved ADR/plans; publication db39c50 /17db6ab/ b10fbe6 | docs/phase2/TASK_TRACKER.md §1 project decision 28/11 +PR4publication | Không có gap của G3 decision/publication | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted | Bùi Công Huy (Hoàng reviewer) |
| G3-04 | Bản approved được merge/publish; links/files đúng; merge hoặc commit SHA mới được ghi | Approved ADR/plans; publication db39c50 /17db6ab/ b10fbe6 | docs/phase2/TASK_TRACKER.md §1 project decision 28/11 +PR4publication | Không có gap của G3 decision/publication | Không có predecessor chưa DONE trong tracker | Giữ completion lịch sử; không suy implementation của4ADR accepted | Nguyễn Văn Huy Hoàng |
| G4-A-01 | Tests tái hiện/bao phủ invariant, dùng barrier/latch và final DB assertions | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | Không có predecessor chưa DONE trong tracker | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-02 | `PESSIMISTIC_WRITE`, Food IDs ascending, no unrelated repository change | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-01 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-03 | Contender không chờ DB default; conflict không thành 500; nếu fail thì ADR review | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A03 -measurement-correction.json + -cases | Official row reconciliation + integrated verification + approval | G4-A-02 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-04 | Same-cart overlap có tối đa một commit; empty-cart semantics giữ nguyên | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-02, G4-A-03 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-05 | Không partial mutation; missing/inactive/insufficient codes giữ nguyên | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-02, G4-A-03 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-06 | Lock graph đúng; sequential behavior/snapshot/rollback không đổi | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-04, G4-A-05 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-07 | Expected contention không 5xx; success schema không đổi; không lộ DB message | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-06 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-08 | C1/C2/C4/rollback pass; NO_WAIT proof pass; không unresolved P0 | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + -surefire + G5-provisional-C1-campaign.json | Official row reconciliation + integrated verification + approval | G4-A-03, G4-A-06, G4-A-07 | Review A evidence/OD01/proof scope; preserve implementation; official integrated G5 rerun | Nguyễn Văn Huy Hoàng |
| G4-A-09 | Reviewer approves; CI/local required gates pass; merge SHA recorded | f81378c A13 source files, merge c63ece3; main 553e9fc hasA+B | docs/phase2/TASK_TRACKER.md Integration record A +docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md | Official row reconciliation + integrated verification + approval | G4-A-08 | Giữ A09 DONE record; A01 …08/M2reconciliation remains owner/reviewer work | Nguyễn Văn Huy Hoàng |
| G4-B-01 | Page 1/5/20/50 có items; N+1 được phát hiện; fixtures cover scope/order | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | Không có predecessor chưa DONE trong tracker | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-02 | Chỉ ID query paginate; sort `createdAt DESC,id DESC`; count không ẩn | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-01 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-03 | Zero-item Order còn tồn tại; không lazy item query/order | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-02 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-04 | Output order/page/count/DTO unchanged; missing/duplicate IDs fail clearly | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-02, G4-B-03 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-05 | Không duplicate/missing; item/root order, total, fields và scopes đúng | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-04 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-06 | Count hằng ở size 1/5/20/50; SQL không lặp `order_id=?` theo N | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-04, G4-B-05 | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-B-07 | B locking findings resolved; approval recorded without editing A-owned methods | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-A-08 | Giữ official DONE; rerun affected gates only when integration/source changes | Bùi Công Huy (Hoàng reviewer) |
| G4-B-08 | A locks preserved; A+B targeted/impacted regression pass; no scope drift | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | G4-B-06 | Giữ official DONE; rerun affected gates only when integration/source changes | Bùi Công Huy (Hoàng reviewer) |
| G4-B-09 | Reviewer approves; query/pagination/API gates pass; merge SHA recorded | ce68896 fix→ 3398fb1 → 553e9fc PR7; list/repository/tests in main | docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md records 135/175; historicalPF17-B raw on eaf2597 | New-head raw verification + actual review/CI provenance | Không có predecessor chưa DONE trong tracker | CP2 :ArchUnit/list/query exacthead raw; requestPR7review/CI record/ B09 reconciliation | Bùi Công Huy (Hoàng reviewer) |
| G4-C-01 | Baseline chứng minh đúng 1 cycle và 2 reverse imports; không exclude package để làm xanh | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | Không có predecessor chưa DONE trong tracker | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-02 | Exceptions không import service/controller, không chứa HTTP concern và giữ cause | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-01 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-03 | `MySqlAccountRepository` có 0 service import; mapping/entity/transaction behavior không đổi | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-02 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-04 | Duplicate/general errors giữ type/cause semantics; validation/login behavior không đổi | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-03 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-05 | Duplicate vẫn `409 ACCOUNT_CONFLICT`; no-store/payload policy giữ nguyên; DB message không lộ; D-owned test blocks không đổi | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-04 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-06 | 0 `repository → service`, 0 cycle; Auth tests pass; không chạm file/method A/B/D | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-01, G4-C-05 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-C-07 | Reviewer approves; A/B behavior preserved; merge SHA và architecture evidence recorded để D rebase | origin/feature/g4-c-dependency-boundaries 8d4dc39, parent base b10fbe6, not main | docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json + -surefire; detachedCD187 | External C integration/new gates/official review | G4-C-06, G4-B-09 | Huy integrates C onA+B, preserves ownership, provides C05 / C06 new head gates; Hoàng reviews C07 | Bùi Công Huy (Hoàng reviewer) |
| G4-D-01 | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/implementation-20261201T080424Z/ D01 -01-targeted-counts.json | C prerequisite + same-source verification + review | Không có predecessor chưa DONE trong tracker | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review | Nguyễn Văn Huy Hoàng |
| G4-D-02 | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D02 - D04 -authorization.json + -surefire/-cases | C prerequisite + same-source verification + review | G4-D-01 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review | Nguyễn Văn Huy Hoàng |
| G4-D-03 | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D02 - D04 -authorization.json + -surefire/-cases | C prerequisite + same-source verification + review | G4-D-01, G4-D-02 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review | Nguyễn Văn Huy Hoàng |
| G4-D-04 | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D02 - D04 -authorization.json + -surefire/-cases | C prerequisite + same-source verification + review | G4-D-02 | Preserve local proof; CP4 /5 after C handoff, integrated gates+Huy review | Nguyễn Văn Huy Hoàng |
| G4-D-05 | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D05 -owned-auth-blocks.patch + D05 -CD-compatibility.json | C prerequisite + same-source verification + review | G4-D-04, G4-C-05 | CP4 after accepted C05 handoff/correct base; scoped Auth setup, preserve C persistence | Nguyễn Văn Huy Hoàng |
| G4-D-06 | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D06 -standalone-full.json + D06 -CD-full-regression.json | C prerequisite + same-source verification + review | G4-D-03, G4-D-04, G4-D-05, G4-C-06 | CP5 :resolve fixture viaexistingD05patchonC base, runD/C+impacted A/B exacthead | Nguyễn Văn Huy Hoàng |
| G4-D-07 | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved | D work tree b10fbe6 +dirty SecurityConfiguration +untracked FailClosedAuthorizationTest | docs/huyhoang/Evidence/deferred-20261201T103453Z/ D02 - D04 -authorization.json + -surefire/-cases | C prerequisite + same-source verification + review | G4-D-06, G4-C-07 | D06 + C07 then Huy review/authorizedmergeDlast | Nguyễn Văn Huy Hoàng |
| G5-01 | Expected tests, architecture gates và authorization boundary gates pass; failures classified; no rerun-until-green | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + G5-provisional-C1-campaign.json | Integrated source + official runtime + review | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Nguyễn Văn Huy Hoàng |
| G5-02 | 18/18 behavior unchanged ngoài approved conflicts; unlisted route denied; duplicate account contract giữ nguyên; cleanup pass | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | Only task runbook; official task-specific execution pending | Integrated source + official runtime + review | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Bùi Công Huy (Hoàng reviewer) |
| G5-03 | C1 đủ ≥45 overlapping rounds và 0 oversell/lost update; 0 targeted 5xx; rollback/final DB states đúng; evidence được lưu | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | docs/huyhoang/Evidence/deferred-20261201T103453Z/ A08 -full-regression.json + G5-provisional-C1-campaign.json | Integrated source + official runtime + review | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Nguyễn Văn Huy Hoàng |
| G5-04 | Captured SELECT ≤4; contract/page assertions pass | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | Only task runbook; official task-specific execution pending | Integrated source + official runtime + review | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Bùi Công Huy (Hoàng reviewer) |
| G5-05 | Deploy/smoke/cleanup pass; explicit public/protected routes hoạt động; no config/secret drift | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | Only task runbook; official task-specific execution pending | Integrated source + official runtime + review | G5-01, G5-02 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Bùi Công Huy (Hoàng reviewer) |
| G5-06 | Không chờ toàn bộ G5 mới sửa; mỗi fix có reproducer/retest; không unresolved P0 trước freeze | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | Only task runbook; official task-specific execution pending | Integrated source + official runtime + review | G4-B-09, G4-C-07, G4-D-07 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Nguyễn Văn Huy Hoàng |
| G5-07 | All G5 gates including C architecture/Auth và D role-matrix/fail-closed pass; full SHA/JAR checksum recorded; M4 approved | A patch b10fbe6 + f4385276 …; CD compatibility; official G5 source absent | Only task runbook; official task-specific execution pending | Integrated source + official runtime + review | G5-01, G5-02, G5-03, G5-04, G5-05, G5-06 | CP6 after four merged G4/required reviews; full inventory/new source/blackbox/Docker/45eligiblecampaign/fixledger | Bùi Công Huy (Hoàng reviewer) |
| G6-01 | Source/JAR/schema/workload/dataset checksums complete; no unreviewed drift | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G5-07 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-02 | All allowed fields match BEFORE group; only approved application treatment differs | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-01 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-03 | W1/W2/W3 harness, resets, telemetry, cleanup and secret scan pass | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-02 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-04 | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-05 | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-06 | Task may be DONE once attempt was performed, evidence saved and classification recorded, even if no valid run was obtained; only G6-09 decides minimum-run gate | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-07 | Mọi run được classified; `<3` valid được phép và phải tạo explicit rerun requirement cho 08/12/2026 | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-04, G6-05, G6-06 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-08 | Root cause/effect documented; code change triggers re-freeze/rerun rule | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-03 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Nguyễn Văn Huy Hoàng |
| G6-09 | `PASS` iff ≥3 valid Intel runs same SHA; nếu thiếu ghi `NOT_MET`; no AMD/SHA mixing; failures retained | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-07 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-10 | Samples không pooled; provenance/missing telemetry đúng; artifact nêu rõ `PASS` hay `NOT_MET` | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-09 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-11 | Same locks/group; criteria chính xác; minimum status và mức độ kết luận được phân biệt rõ | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-10 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G6-12 | Mỗi criterion pass/fail/inconclusive có evidence; D gồm 18/18 matrix và unlisted-route denial; no threshold rewrite | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-10, G5-01, G5-02 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Nguyễn Văn Huy Hoàng |
| G6-13 | Report hoàn thành đúng hạn trong cả hai trường hợp; không biến `NOT_MET` thành minimum-gate PASS | ExistinglockedBEFOREIntel; no frozen AFTER source/JAR group | docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json; local A/D/CD as limited correctness only | Freeze + external benchmark data + validity/review | G6-11, G6-12 | CP7: nhận freeze/AFTER inputs từ Huy; kiểm comparability/validity/minimum≥3 và đánh giá từng criterion hoặc shortfall | Bùi Công Huy (Hoàng reviewer) |
| G7-01 | Draft may precede Code Freeze/G6 results with placeholders; final report matches four merged ADRs and incorporates architecture/security gates plus complete G6 evidence/limitations | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G4-B-09, G4-C-07, G4-D-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-02 | No fabricated result; all links target known/future evidence slots | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G5-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-03 | ADR-001…004 outcomes and trade-offs match evidence; no unapproved acceptance claim | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-01, G7-02, G6-12 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-04 | Metrics reproducible, labels/units/group/variance correct; no cherry-pick | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G6-13 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-05 | Pass/fail/inconclusive cho cả bốn cải tiến traceable to acceptance/evidence | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-03, G7-04 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-06 | No stale status/broken links; approved architecture represented accurately | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-05 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-07 | Another reviewer can follow inputs/locks/steps; secrets excluded | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G6-13 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-08 | Final runbook covers concurrency, query, dependency-boundary and fail-closed evidence, trade-offs, limitations and fallback | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G4-B-09, G4-C-07, G4-D-07 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-09 | All required items pass or limitation explicitly accepted; no secret/untracked deliverable | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-06, G7-07, G7-08 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |
| G7-10 | Demo succeeds or fallback works; answers trace evidence; links/numbers rechecked | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-09 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-11 | Package complete, opens cleanly, SHA/checksums recorded, secret scan pass | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-09, G7-10 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-12 | Correct package submitted on time; receipt verified by both | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-11 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Bùi Công Huy (Hoàng reviewer) |
| G7-13 | Submission continuity protected; any action documented and reviewed | docs/huyhoang G7 prepared reports/RTM/runbooks; no final frozen/submitted artifact | Existing A/D/CD evidence linked; final G5/G6/rehearsal/package/receipt absent | Final evidence + reviewer + package/submission external | G7-11 | CP8: cập nhật bằng actual G5/G6 source/evidence; phối hợp owner hoàn tất review, rehearsal, package và receipt | Nguyễn Văn Huy Hoàng |

## Gap chung cần ưu tiên

Documentation design/rationale/runbook đã có đủ nguồn để tiếp tục. Gap thực sự là new-head raw B reports/PR7 provenance; C handoff/integrated SHA; final D fixture/gates; official G5/freeze/AFTER/final package/receipt. Current source defect B-R01 đã hết về static; runtime closure chưa đủ. Pending evidence không được biến thành source defect, task DONE hoặc requirement reduction.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Current state và gap analysis

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

> **Current execution:** A-01/D-01 cards dưới đây đã cập nhật bằng runtime evidence mới. Các nhận định readiness/implementation aggregate ở phần lịch sử 30/11 và hardening không mô tả current execution. Nguồn hiện hành: [execution ledger](IMPLEMENTATION_EXECUTION_LOG.md). Primary30/reviewer39 không đổi; chưa có task G4 accepted mới.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: 30 primary và 39 reviewer.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Phương pháp và giới hạn

Assessment tại main snapshot; OBSERVED source không phải VERIFIED runtime. VERIFIED của hai G3 task chỉ cho decision/publication artifact đã đối chiếu ancestry. Chưa chạy Maven/container/benchmark trong khảo sát30/11. Remote refs là local cached refs, không fetch hoặc chứng minh server hiện tại.

Phân bố 30 primary: VERIFIED 2 (G3), NOT_STARTED 2 (A-01,D-01), PARTIALLY_IMPLEMENTED 1 (A-07), BLOCKED 25 (dependency chưa đủ). 16 G4 tasks đều thiếu runtime evidence của acceptance mới; trong đó 15 chưa có deliverable kỹ thuật mới, 1 có conflict handler một phần. G5–G7 còn 12 tasks thiếu deliverable verification/finalization, nhưng không gọi chúng là 12 implementation-code tasks. Tổng 28 non-G3 chưa có acceptance evidence đầy đủ; số blocked chồng lấn số thiếu implementation/evidence.

## 30 primary task cards

### G3-02 — Review implementation plans

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | DONE / **VERIFIED** |
| Dependencies / hạn | — / 2026-11-24 |
| Required deliverable | Approved plans/checklist |
| Acceptance / DoD kỹ thuật | Bốn plan `APPROVED`; không còn chi tiết implementation mơ hồ ảnh hưởng G4; owner/reviewer và C/D shared-test contract rõ |
| Existing implementation | Đủ approved plans và publication records; Git ancestry kiểm tra được, không có individual approval giả. |
| Source / existing tests / artifact | ADR/plans/tracker; commits dac1293, db39c50, 17db6ab |
| Existing evidence | Decision/publication artifacts trong Git; xem G3 review. |
| Missing implementation / deliverable | Không phát hiện thiếu deliverable G3 theo decision basis. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Không tái xác minh live GitHub; không ảnh hưởng local ancestry proof. |
| Risks / blockers | Stale publication checkbox; không reopen approval. |
| Recommended next action | Giữ DONE theo decision basis; xử lý stale checklist qua owner ở change sau, không lặp G3. |
| Hướng dẫn | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |

### G3-04 — Publish approved G3 docs

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | DONE / **VERIFIED** |
| Dependencies / hạn | G3-03 / 2026-11-24 |
| Required deliverable | Published approved G3 documentation commit |
| Acceptance / DoD kỹ thuật | Bản approved được merge/publish; links/files đúng; merge hoặc commit SHA mới được ghi |
| Existing implementation | Đủ approved plans và publication records; Git ancestry kiểm tra được, không có individual approval giả. |
| Source / existing tests / artifact | ADR/plans/tracker; commits dac1293, db39c50, 17db6ab |
| Existing evidence | Decision/publication artifacts trong Git; xem G3 review. |
| Missing implementation / deliverable | Không phát hiện thiếu deliverable G3 theo decision basis. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Không tái xác minh live GitHub; không ảnh hưởng local ancestry proof. |
| Risks / blockers | Stale publication checkbox; không reopen approval. |
| Recommended next action | Giữ DONE theo decision basis; xử lý stale checklist qua owner ở change sau, không lặp G3. |
| Hướng dẫn | [Runbook](G3/ARCHITECTURE_DECISION_REVIEW.md) |

### G4-A-01 — Targeted concurrency test skeleton

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G3-04 / 2026-11-25 |
| Required deliverable | Failing targeted test suite |
| Acceptance / DoD kỹ thuật | Tests tái hiện/bao phủ invariant, dùng barrier/latch và final DB assertions |
| Existing implementation | OrderConcurrencyIntegrationTest now includes61 invocations; BEFORE failures preserved, AFTER61PASS insideA164full. |
| Source / existing tests / artifact | src/test/java/org/example/OrderConcurrencyIntegrationTest.java; 8 invocations C1/C2/C4,2 business rollback,clear failure rollback,contention scaffold,observer preservation. |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-02 — Repository locking methods

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-01 / 2026-11-26 |
| Required deliverable | Repository lock implementation |
| Acceptance / DoD kỹ thuật | `PESSIMISTIC_WRITE`, Food IDs ascending, no unrelated repository change |
| Existing implementation | CartRepository.findByUserIdForUpdate, FoodRepository.findAllByIdForUpdate, OrderRepository.findByIdForUpdate implemented with PESSIMISTIC_WRITE/hint0; actual SQL/query coverage pass. |
| Source / existing tests / artifact | CartRepository, FoodRepository, OrderRepository |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-03 — Verify NO_WAIT on MySQL

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-02 / 2026-11-27 |
| Required deliverable | Runtime test evidence |
| Acceptance / DoD kỹ thuật | Contender không chờ DB default; conflict không thành 500; nếu fail thì ADR review |
| Existing implementation | RepositoryNowaitIntegrationTest actual Cart/Food/Order holder-contender, generatedNOWAIT SQL, typedMySQL3572->Spring->HTTP409, markerrollback and positiveelapsed/connection observations pass; provisionalbudget only. |
| Source / existing tests / artifact | PLANNED OrderConcurrencyIntegrationTest; GlobalErrors.lockConflict |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-04 — Locked cart snapshot

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-02, G4-A-03 / 2026-11-28 |
| Required deliverable | Cart checkout lock path |
| Acceptance / DoD kỹ thuật | Same-cart overlap có tối đa một commit; empty-cart semantics giữ nguyên |
| Existing implementation | CartService.getItemsForCheckoutLocked locks Cart before reading items; caller OrderService.create outertransaction retained; later emptycart400 preserved. |
| Source / existing tests / artifact | CartService.getItemsForCheckout/clearCart; OrderService.create |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-05 — Batch stock reserve/release

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-02, G4-A-03 / 2026-11-29 |
| Required deliverable | Food mutation implementation |
| Acceptance / DoD kỹ thuật | Không partial mutation; missing/inactive/insufficient codes giữ nguyên |
| Existing implementation | FoodService.reserveStocks/releaseStocks validate all before mutation,sortedbatch locks,missing/active/quantity/stock/overflow validation; adminupdate/delete locking. FoodBatchStockTest6PASS and SQL EXPLAIN PRIMARY/no-filesort verified. |
| Source / existing tests / artifact | FoodService.reserveStock/releaseStock/updateFood/deleteFood; FoodServiceTest |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-06 — Integrate mutation transactions

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-04, G4-A-05 / 2026-11-30 |
| Required deliverable | End-to-end service implementation |
| Acceptance / DoD kỹ thuật | Lock graph đúng; sequential behavior/snapshot/rollback không đổi |
| Existing implementation | OrderService.create uses locked snapshot/batchFood reservation; cancel/confirm/updateStatus lock Order; cancellation groups duplicateFood quantities using Math.addExact before batchrelease. ExistingDTO/ownership/transitions pass. |
| Source / existing tests / artifact | OrderService.create/cancel/confirm/updateStatus/moveTo; OrderServiceTest; OrderIntegrationTest |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-07 — Conflict handling and API docs

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-06 / 2026-12-01 |
| Required deliverable | Error mapping + contract diff |
| Acceptance / DoD kỹ thuật | Expected contention không 5xx; success schema không đổi; không lộ DB message |
| Existing implementation | GlobalErrors typedmapping unchanged because real contention already maps409 CONCURRENT_UPDATE/no-store. OpenAPI updated obsoletePhase1/no-wait wording. No automatic retry/native/vendorerrorleak. |
| Source / existing tests / artifact | GlobalErrors.lockConflict; OrderWebTest.lockConflictsAre409RetryableInsteadOf500; openapi.yaml |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-08 — Targeted and regression gate

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-03, G4-A-06, G4-A-07 / 2026-12-01 |
| Required deliverable | Test reports + reviewed result |
| Acceptance / DoD kỹ thuật | C1/C2/C4/rollback pass; NO_WAIT proof pass; không unresolved P0 |
| Existing implementation | A full164PASS,0failure/error/skip;61concurrencyinvocations include45eligibleC1, C2/C4, rollback,6productionroute conflicts,reversedcarts and concurrentcancellation. |
| Source / existing tests / artifact | OrderServiceTest/FoodServiceTest/OrderWebTest/OrderIntegrationTest + PLANNED concurrency suite |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-A-09 — PR review and merge

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-08, G4-B-07 / 2026-12-02 |
| Required deliverable | Merged G4-A PR |
| Acceptance / DoD kỹ thuật | Reviewer approves; CI/local required gates pass; merge SHA recorded |
| Existing implementation | Uncommitted A source/test patch+reports+consolidatedreviewbacklog ready; no PR/approval/mergeSHA exists. |
| Source / existing tests / artifact | Git history; Huy G4-B-07 |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Official integration/PR/merge prerequisites not fulfilled; only prepared/tested local package exists. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-A/04_IMPLEMENTATION_PLAN.md) |

### G4-D-01 — Authorization baseline and failing boundary tests

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G3-04 / 2026-11-26 |
| Required deliverable | BEFORE evidence + failing security tests |
| Acceptance / DoD kỹ thuật | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy |
| Existing implementation | BEFORE79cases/3ExpectedRED retained; actual D worktree FailClosedAuthorizationTest runs79PASS after fallback change. |
| Source / existing tests / artifact | D worktree: src/test/java/org/example/FailClosedAuthorizationTest.java; 72 matrix+4 unlisted+3 invalid bearer. Main/A không chứa D file; source patch trong evidence. |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-02 — Implement default-deny fallback

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-01 / 2026-11-27 |
| Required deliverable | Fail-closed production policy |
| Acceptance / DoD kỹ thuật | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production |
| Existing implementation | D worktree SecurityConfiguration.protectedApi only terminal authenticated -> denyAll; explicit matchers/JWT/handlers unchanged. |
| Source / existing tests / artifact | SecurityConfiguration.protectedApi |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-03 — Complete 18-endpoint role matrix

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-01, G4-D-02 / 2026-11-29 |
| Required deliverable | Authorization matrix tests |
| Acceptance / DoD kỹ thuật | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn |
| Existing implementation | 72approvedoperation×role invocations pass with controller/service invocation assertions and denied errorcontracts. |
| Source / existing tests / artifact | FoodCartSecurityTest, OrderWebTest; PLANNED FailClosedAuthorizationTest |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-04 — Synthetic unlisted-route and error contract

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-02 / 2026-11-30 |
| Required deliverable | Boundary/error regression evidence |
| Acceptance / DoD kỹ thuật | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list |
| Existing implementation | Registered unlistedroute anonymous401, CUSTOMER/EMPLOYEE/ADMIN403; invocation0; no-store/errorbody/401Bearer verified. |
| Source / existing tests / artifact | AuthIntegrationTest strictJsonIsLimitedToAuthButErrorBodyIsShared; PLANNED synthetic test |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | No local production gap in implemented scope; official review/publication/integration remains pending. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-05 — Integrate shared Auth test ownership

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-04, G4-C-05 / 2026-12-01 |
| Required deliverable | Conflict-free Auth test integration |
| Acceptance / DoD kỹ thuật | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi |
| Existing implementation | D-owned ScopeSecuritySetup patch prepared/tested only in detached actualC+D snapshot. C-owned fixtures/methods untouched. Applying to D branch awaits correct C integration base. |
| Source / existing tests / artifact | AuthIntegrationTest.OtherModuleController/strictJsonIsLimitedToAuthButErrorBodyIsShared |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Official integration/PR/merge prerequisites not fulfilled; only prepared/tested local package exists. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-06 — Targeted and combined authorization gate

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-03, G4-D-04, G4-D-05, G4-C-06 / 2026-12-02 |
| Required deliverable | Authorization + impacted-gate report |
| Acceptance / DoD kỹ thuật | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift |
| Existing implementation | D standalone169tests/1failure (knownscopefixture), CDcompatibility187PASS. Official integrated A+B+C+D gate pending; standalonefullPASS not claimed. |
| Source / existing tests / artifact | ArchitectureTest/AuthIntegrationTest/AuthWebAndServiceTest/FoodCartSecurityTest/OrderWebTest |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Official integration/PR/merge prerequisites not fulfilled; only prepared/tested local package exists. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G4-D-07 — Rebase, PR review and merge

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-D-06, G4-C-07 / 2026-12-02 |
| Required deliverable | Merged G4-D PR |
| Acceptance / DoD kỹ thuật | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved |
| Existing implementation | Separate D production/test patch and D05Auth patch+BEFORE/AFTER/compatibility/fullfailure reports ready; no C07/merge acceptance. |
| Source / existing tests / artifact | Git integrated A+B+C và D diff |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Official integration/PR/merge prerequisites not fulfilled; only prepared/tested local package exists. |
| Missing documentation | Current source/evidence/local scope recorded; reviewer decision and official integration records pending. |
| Missing verification | Huyreview/officialintegration acceptance pending; see local report distinctions and consolidated backlog. |
| Risks / blockers | Humanreview deferred under user exception; no local A/D02…04 technical blocker. External B-R01,C base/integration/freeze remain; D05/06 feature gap retained where applicable. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G4-D/04_IMPLEMENTATION_PLAN.md) |

### G5-01 — Combined full regression

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-09, G4-B-09, G4-C-07, G4-D-07 / 2026-12-03 |
| Required deliverable | Full regression evidence |
| Acceptance / DoD kỹ thuật | Expected tests, architecture gates và authorization boundary gates pass; failures classified; no rerun-until-green |
| Existing implementation | Có historical G2.1 90-pass report, không phải integrated A+B+C+D report. |
| Source / existing tests / artifact | Existing full JUnit suite + PLANNED A/D + branch B/C tests |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Chờ bốn merge; run full suite, archive counts/failures/skips và source/JAR provenance. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G4-A-09, G4-B-09, G4-C-07, G4-D-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |

### G5-03 — Concurrency invariant verification

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-09, G4-B-09, G4-C-07, G4-D-07 / 2026-12-03 |
| Required deliverable | Concurrency report + raw C1 round evidence |
| Acceptance / DoD kỹ thuật | C1 đủ ≥45 overlapping rounds và 0 oversell/lost update; 0 targeted 5xx; rollback/final DB states đúng; evidence được lưu |
| Existing implementation | G2.3/G2.5 có BEFORE C1/C2/C4; chưa AFTER ≥45 overlapping C1 rounds. |
| Source / existing tests / artifact | W3 run_c1/run_c2/run_c4; PLANNED concurrency integration |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Chờ bốn merge; chứng minh overlap, final DB/rollback, zero targeted 5xx. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G4-A-09, G4-B-09, G4-C-07, G4-D-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |

### G5-06 — Fix and focused retest

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **VERIFIED** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-09, G4-B-09, G4-C-07, G4-D-07 / 2026-12-04 |
| Required deliverable | Rolling fix/retest log hoặc no-fix-needed record |
| Acceptance / DoD kỹ thuật | Không chờ toàn bộ G5 mới sửa; mỗi fix có reproducer/retest; không unresolved P0 trước freeze |
| Existing implementation | Chưa integrated G5 failure/fix log; không được ghi no-fix-needed trước verification. |
| Source / existing tests / artifact | Affected owned method/test theo failure cụ thể, PENDING |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Sau entry gate, log từng failure ngay, reproducer/fix/affected retest/full rerun nếu cần; phối hợp owner B/C. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G4-A-09, G4-B-09, G4-C-07, G4-D-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G5/01_FULL_REGRESSION_PLAN.md) |

### G6-08 — Benchmark incident support

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official NOT_REVIEWED |
| Dependencies / hạn | G6-03 / 2026-12-08 |
| Required deliverable | Incident log/resolution patches if approved |
| Acceptance / DoD kỹ thuật | Root cause/effect documented; code change triggers re-freeze/rerun rule |
| Existing implementation | Harness và BEFORE artifacts tồn tại; chưa AFTER incident record. |
| Source / existing tests / artifact | KaggleSession.run_official trong kaggle_runtime.py; configuration-lock.json |
| Existing evidence | Chỉ BEFORE/historical hoặc source quan sát; không có acceptance AFTER đầy đủ cho task này. Xem Evidence/EVIDENCE_INDEX.md. |
| Missing implementation / deliverable | Chờ G6-03; điều tra khi có incident; nếu không có phải log no-incident closure, không tạo patch giả. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G6-03 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Chờ G6-03; điều tra khi có incident; nếu không có phải log no-incident closure, không tạo patch giả. |
| Hướng dẫn | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |

### G6-12 — Correctness and ADR evaluation

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official NOT_REVIEWED |
| Dependencies / hạn | G6-10, G5-01, G5-02 / 2026-12-08 |
| Required deliverable | Four-ADR acceptance assessment |
| Acceptance / DoD kỹ thuật | Mỗi criterion pass/fail/inconclusive có evidence; D gồm 18/18 matrix và unlisted-route denial; no threshold rewrite |
| Existing implementation | BEFORE Intel aggregate có thật, chưa G6-10 AFTER/evaluation evidence. |
| Source / existing tests / artifact | G3.2 QAS; source/test bốn workstream; comparator/aggregator |
| Existing evidence | Chỉ BEFORE/historical hoặc source quan sát; không có acceptance AFTER đầy đủ cho task này. Xem Evidence/EVIDENCE_INDEX.md. |
| Missing implementation / deliverable | Chờ G6-10/G5-01/G5-02; chốt mỗi criterion pass/fail/inconclusive, không claim performance khi thiếu gate. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G6-10, G5-01, G5-02 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Chờ G6-10/G5-01/G5-02; chốt mỗi criterion pass/fail/inconclusive, không claim performance khi thiếu gate. |
| Hướng dẫn | [Runbook](G6/02_CORRECTNESS_EVALUATION.md) |

### G7-01 — Pre-draft architecture improvement report

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-09, G4-B-09, G4-C-07, G4-D-07 / 2026-12-08 |
| Required deliverable | Architecture report draft and final evidence-backed report |
| Acceptance / DoD kỹ thuật | Draft may precede Code Freeze/G6 results with placeholders; final report matches four merged ADRs and incorporates architecture/security gates plus complete G6 evidence/limitations |
| Existing implementation | Đợt này tạo pre-draft hỗ trợ; task execution dependencies chưa đủ. |
| Source / existing tests / artifact | G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Sau bốn merge cập nhật source/implementation thật; final incorporate G6 evidence/limitations. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G4-A-09, G4-B-09, G4-C-07, G4-D-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-02 — Prepare ADR/diagram/evidence traceability

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G5-07 / 2026-12-07 |
| Required deliverable | Traceability draft |
| Acceptance / DoD kỹ thuật | No fabricated result; all links target known/future evidence slots |
| Existing implementation | Đợt này tạo diagrams và traceability PLANNED; chưa freeze. |
| Source / existing tests / artifact | G7/02_ARCHITECTURE_DIAGRAMS.md; G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Chờ G5-07 để chốt traceability draft vào frozen source; final map evidence thật. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G5-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-03 — Finalize architecture report

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G7-01, G7-02, G6-12 / 2026-12-08 |
| Required deliverable | Final architecture/correctness report |
| Acceptance / DoD kỹ thuật | ADR-001…004 outcomes and trade-offs match evidence; no unapproved acceptance claim |
| Existing implementation | Report hiện chỉ là pre-draft, chưa correctness/evaluation final. |
| Source / existing tests / artifact | G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Chờ G7-01/G7-02/G6-12; đưa trade-offs và evidence limitations vào final report. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G7-01, G7-02, G6-12 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-05 — Quality attribute conclusions

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G7-03, G7-04 / 2026-12-08 |
| Required deliverable | Quality attribute assessment |
| Acceptance / DoD kỹ thuật | Pass/fail/inconclusive cho cả bốn cải tiến traceable to acceptance/evidence |
| Existing implementation | Chưa AFTER data cho quality conclusion. |
| Source / existing tests / artifact | G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Chờ G7-03/G7-04; đánh giá consistency/performance/maintainability/security/modifiability theo evidence. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G7-03, G7-04 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-08 — Prepare demo and Q&A

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **NEEDS_REVIEW** local scope; official REVIEW_DEFERRED |
| Dependencies / hạn | G4-A-09, G4-B-09, G4-C-07, G4-D-07 / 2026-12-08 |
| Required deliverable | Draft and final demo/Q&A runbook |
| Acceptance / DoD kỹ thuật | Final runbook covers concurrency, query, dependency-boundary and fail-closed evidence, trade-offs, limitations and fallback |
| Existing implementation | Đợt này soạn demo/Q&A pre-draft; chưa có integrated implementation. |
| Source / existing tests / artifact | G7/05_DEMO_SCRIPT.md; G7/06_DEFENSE_QA.md |
| Existing evidence | [Current local/provisional evidence](Evidence/deferred-20261201T103453Z/completion-final.json); exact scope/source/commands at execution ledger; no official acceptance. |
| Missing implementation / deliverable | Sau bốn merge rehearsal theo scenario; dùng raw evidence fallback, final claims sau G6. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G4-A-09, G4-B-09, G4-C-07, G4-D-07 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Huy review complete workstream package; apply integration/benchmark/frozen prerequisites as applicable; no review-only local stop under user exception. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-09 — Final acceptance and requirements audit

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official NOT_REVIEWED |
| Dependencies / hạn | G7-06, G7-07, G7-08 / 2026-12-08 |
| Required deliverable | Signed final acceptance checklist |
| Acceptance / DoD kỹ thuật | All required items pass or limitation explicitly accepted; no secret/untracked deliverable |
| Existing implementation | Chưa final docs/reproduction guide/demo acceptance evidence. |
| Source / existing tests / artifact | G7/07_FINAL_ACCEPTANCE_CHECKLIST.md |
| Existing evidence | Chỉ BEFORE/historical hoặc source quan sát; không có acceptance AFTER đầy đủ cho task này. Xem Evidence/EVIDENCE_INDEX.md. |
| Missing implementation / deliverable | Chờ G7-06/G7-07/G7-08; audit package/DoD/risks, ghi review thật và limitations accepted. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G7-06, G7-07, G7-08 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Chờ G7-06/G7-07/G7-08; audit package/DoD/risks, ghi review thật và limitations accepted. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

### G7-13 — Emergency submission support

| Trường | Đánh giá |
|---|---|
| Primary / Reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| Tracker / Observed status | TODO / **BLOCKED** local scope; official NOT_REVIEWED |
| Dependencies / hạn | G7-11 / 2026-12-09 |
| Required deliverable | Emergency log or no-incident closure |
| Acceptance / DoD kỹ thuật | Submission continuity protected; any action documented and reviewed |
| Existing implementation | Chưa final package hoặc incident nộp bài. |
| Source / existing tests / artifact | G7/08_EMERGENCY_SUBMISSION_PROCEDURE.md |
| Existing evidence | Chỉ BEFORE/historical hoặc source quan sát; không có acceptance AFTER đầy đủ cho task này. Xem Evidence/EVIDENCE_INDEX.md. |
| Missing implementation / deliverable | Chờ G7-11; hỗ trợ upload/access đúng package; receipt verification/no-incident closure. |
| Missing documentation | Bộ này cung cấp hướng dẫn/pre-draft; còn phải cập nhật implementation SHA, runtime result và review thực tế. |
| Missing verification | Raw report/DB assertions/provenance tương ứng acceptance, reviewer decision và merge record nếu task yêu cầu. |
| Risks / blockers | G7-11 chưa đủ tại main; xem risk register và runbook. |
| Recommended next action | Chờ G7-11; hỗ trợ upload/access đúng package; receipt verification/no-incident closure. |
| Hướng dẫn | [Runbook](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) |

## Reviewer tasks và observed implementation

Đủ 39 task review trong [matrix](01_TASK_OWNERSHIP_MATRIX.md), mỗi hàng có dependencies, deadline và runbook. G3-01/03 có decision basis VERIFIED nội bộ. B-01…06 và C-01…06 NEEDS_REVIEW: code trên branch tương ứng đã tồn tại, main chưa có; raw runtime reports chưa xác minh độc lập ở đợt này. B-07…09 và C-07 còn chờ A/integration/review. G5 review 02/04/05/07 chờ integrated source. G6 review 01…07/09/10/11/13 chờ freeze/attempt/evaluation. G7 review 04/06/07/10/11/12 chờ upstream reports/package. Những gate này BLOCKED ở snapshot, không phải user phải cấp phép mới.

Không nhận xét B/C là NOT_STARTED chỉ từ main tracker; cũng không xác nhận runtime PASS từ prose branch tracker. [Discovery](DISCOVERY_SNAPSHOT.md) ghi branch SHA và method inventory để reviewer dùng đúng code.

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Hardening01/12 — current observations thay đổi, task acceptance giữ nguyên

Primary observedimplementationstatus30cards không đổi (A/D chưaimplement),nhưng environment/runtime gap đã được verify:main 90/90 pass;B latest26/1Archfailure,C latest39 pass;BEFOREB/CexpectedREDcóraw reports;NOWAITJDBCcapability cóthật. Những câu30/11 “chưa chạy/chưa raw reports” làhistorical;currentevidence xem preflight. G3DONE không lặp;28non-G3 vẫn thiếu task-specificacceptance đầy đủ,25 primaryassessmentBLOCKEDdependencies như trước.

[Readinessmatrix](05_IMPLEMENTATION_READINESS_GATE.md) bổ sungtừngrowrequirements/ADR/source/spec/test/environment/dependency/evidence/approval/GO. A-01/D-01READY đểviếttest,không taskDONE. Current rawbaseline không đóngG4-A-03/G4-Dnewtests/G5–G7. B-R01 từstatic thànhVERIFIEDruntimefailure;CselectedbranchgateVERIFIED nhưng chưaintegrated/merge. Eachprimary implementationcontract/steps/recovery/DoD ở [8checkpointplaybook](07_CODING_EXECUTION_PLAYBOOK.md),G5–G7input/output artifact contracts không bịaJavafiles.

Readiness là trục riêng với observed implementation: primary readiness hiện2 READY +26 BLOCKED +2 NOT_APPLICABLE(G3DONE). Con số25 BLOCKED ở phân bố implementation assessment lịch sử không gồm A-07 PARTIALLY_IMPLEMENTED; A-07 vẫn BLOCKED để bắt đầu task do A-06 chưa đạt. Không trộn hai bộ trạng thái.

</details>
