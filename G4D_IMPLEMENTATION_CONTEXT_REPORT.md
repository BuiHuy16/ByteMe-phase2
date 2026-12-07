# G4-D Implementation Context Report — G4-B Re-review

Khảo sát: 02/12/2026, Asia/Ho_Chi_Minh. Root: `/home/hoang/ByteMe-phase2`. Phạm vi: repository analysis, static review, đọc archived evidence; **không chạy tests hoặc implementation**. Mọi status đề xuất trong báo cáo độc lập với official tracker. File này là báo cáo duy nhất của nhiệm vụ.

## 1. Executive Summary

1. **Repository có bản sửa G4-B mới nhất được remote advertise lúc khảo sát.** Live `git ls-remote --heads origin` trả B=`3398fb1c5b6cb832ace1aa1f8183b3f5f959487f`, main=`553e9fc35c6509f7980d8749931a00402bbc375b`. Main chứa pagination fix `ce68896154d41a3961c68760232c3b26612623d9`, subsequent evidence `3398fb1`, và merge PR #7 `553e9fc`. Cached `origin/feature/g4-b-two-step-fetching=eaf2597` bị cũ; review chỉ dựa ref đó sẽ bỏ sót fix. Unpublished changes trên máy Huy: NOT_VERIFIED.
2. **B-R01: FIX_CONFIRMED_BY_STATIC_REVIEW.** `OrderService.list` truyền primitive `page,size`; repository wrapper tạo `PageRequest`. Existing ArchUnit rule không đổi. Evidence mới ghi A+B targeted135/full175 pass, nhưng nhiệm vụ này không chạy lại và không tìm được raw 175 package có exact-new-head provenance trong relevant artifacts đã kiểm. Không gọi đó là newly verified runtime PASS. [Nguồn: `ce68896`; `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`, targeted/full sections.]
3. **A+B đã tích hợp trong main; C và D chưa tích hợp.** A merge `c63ece3` từ `f81378c`; B merge `553e9fc` từ `3398fb1`. C remote `8d4dc39` vẫn trên `b10fbe6`; D feature cũng trên `b10fbe6` và implementation nằm trong dirty worktree riêng. Có detached C+D experiment, không có integrated A+B+C+D source/evidence quan sát được. [Nguồn: Git refs/log/worktree list; actual source theo từng location.]
4. **D-01…04 đã local implemented/verified, chưa official acceptance.** D worktree có one-line denyAll và untracked `FailClosedAuthorizationTest`:72 matrix+4 unlisted+3 invalid-bearer=79 invocations. Archived selected run111 pass gồm79 D+32 regression. Main vẫn authenticated fallback và chưa có D test. [Nguồn: D worktree; `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json` và raw XML.]
5. **D-05 có patch đã thử, chưa nằm trên D feature/correct integrated base. D-06 chưa đạt final gate.** Detached C+D có scope fixture patch; targeted104/full187 archived pass. D standalone full169 có **1 failure** ở `strictJsonIsLimitedToAuthButErrorBodyIsShared`: expected200 got403. Không dùng187 PASS thay final A+B+C+D gate. [Nguồn: D05/CD/D06 run JSON và failed AuthIntegrationTest XML ở §14.]
6. **“Shared Auth” là shared-test ownership/compatibility, không phải permission service mới của C.** Principal/Role/TokenIssuer/JWT chains có trước C; C sửa repository exceptions, service mapping và ArchUnit/Auth regression. Không thiếu PermissionEvaluator hay Principal API mới cần Huy viết. [Nguồn: diff `b10fbe6..8d4dc39`, C plan §§1–4, D plan §2.4.]
7. Historical statement “chưa có official acceptance mới cho G4” không còn chính xác toàn bộ: main tracker A-09/B-07/B-08 **DONE**; A-01…08, B-01…06, C-01…07, D-01…07 vẫn TODO, B-09 IN_PROGRESS dù Git đã merge. Không tự reconcile/đổi status. PR6 one-time workflow exception không phải GitHub approval và không áp dụng B/C/D. [Nguồn: tracker §§2–5; B08 exception record.]
8. Critical path: new-head B review/evidence handoff → Huy tích hợp/gate/review/merge C trên A+B → D05 scoped setup trên base C đủ gate → D06 cùng source chạy D/C/impacted A+B → Huy review D → authorized D merge cuối. Không viết lại A/D đã local verified; không tự mở security scope.

Vocabulary: LOCAL_VERIFIED = evidence local đúng snapshot; REVIEW_READY = package sẵn review trong phạm vi nêu; IMPLEMENTED_NOT_VERIFIED = có code nhưng chưa verified trên base được xét; BLOCKED_EXTERNAL = chờ owner khác; BLOCKED_TECHNICAL = verified failing behavior; BLOCKED_APPROVAL = chờ decision/sign-off thật; OFFICIALLY_ACCEPTED chỉ khi canonical record chứng minh. Readiness và official acceptance là hai trục khác nhau.

## 2. Repository Baseline

### 2.1. Baseline quan sát trực tiếp

| Thuộc tính | Giá trị / ý nghĩa |
|---|---|
| Root/branch | `/home/hoang/ByteMe-phase2` / `main` |
| HEAD | `553e9fc35c6509f7980d8749931a00402bbc375b`, author timestamp `2026-12-02T16:22:14+07:00`, PR7 merge |
| Cached/live main | `origin/main` và live `refs/heads/main` cùng553e9fc tại lúc đọc |
| Initial status | `git status --short` rỗng; root tracked diff rỗng; không root untracked lúc bắt đầu |
| Index conflicts | `git ls-files -u` rỗng; không unresolved index conflict ở root |
| Integration branches | main là integration branch được quan sát, không local branch integration khác |
| Network check | Read-only `git ls-remote --heads origin`; không fetch/pull/checkout |
| Fix mới | ce68896,3files,14insertions/11deletions;3398fb1 evidence;553e9fc merge |

Latest commits newest-first: `553e9fc` B merge → `3398fb1` B08 evidence/B09 prep → `ce68896` fix → `d2fee67` B06 → `a172946` B05 → `03727bb` B04 → `ad004e3` B03 → `b381ff9` B02 → `c377e6c` B01 → `c63ece3` A merge → `f81378c` actual Aimplementation → `b10fbe6` G3 base.

### 2.2. Branches/worktrees

| Ref/location | SHA | State / interpretation |
|---|---|---|
| local feature/g4-a-pessimistic-locking | b10fbe6 | Tên branch cũ, actual A không ở head này |
| local+remote feature/huyhoang-phase2-implementation | f81378c | Actual A implementation/docs/evidence, source PR6 |
| local feature/g4-d-fail-closed-authorization | b10fbe6 | Checked out `/home/hoang/ByteMe-phase2-worktrees/g4-d`; modified SecurityConfiguration, untracked FailClosedAuthorizationTest |
| cached origin/feature/g4-b-two-step-fetching | eaf2597 | Stale trước rebase/fix; live branch3398fb1 đã nằm main |
| cached+live origin/feature/g4-c-dependency-boundaries | 8d4dc39 | C-only base b10fbe6, chưa A/B |
| detached `/home/hoang/ByteMe-phase2/target/deferred-20261201T103453Z/compatibility-CD` | 8d4dc39 | Modified config/AuthIntegrationTest + untracked Dtest; C+D experiment |
| local main / origin/main / origin/HEAD | 553e9fc | A+B integrated |
| origin/chore/setup-github-actions-ci | 72d1193 | CI branch, không C/D integration |
| origin/docs/complete-g3 | 17db6ab | Historical G3 publication |
| origin/docs/update-context | dac1293 | Approved G3docs |
| origin/feature/improve-plan | 58cce68 | Historical roadmap |
| origin/feature/test-kaggle-again | 5f5e0d0 | Historical baseline |
| origin/master | 510f641 | Legacy README |

Live remote không advertise branch D/local A tên chuẩn. Không có nghĩa dirty D không tồn tại. Không checkout/rebase/merge để khảo sát. C có documentation diffs AGENTS/workflow/tracker có thể overlap newer main; future conflict outcome NOT_VERIFIED. D dirty changes cần giữ nguyên trước mọi future Git operation. B/A owned methods cùng tồn tại main; C/D shared Auth file là ownership/integration concern, chưa phải unresolved index conflict.

### 2.3. Official record khác Git fact

Tracker A09/B07/B08 DONE; B09 IN_PROGRESS dù PR7 merge commit đã có. Không suy reviewer approval từ merge. PR7 actual CI/review events chưa được đọc live. Hoàng supporting ledger/reviews từ01/12 còn nói A chưa merge/B-R01 chưa fix; đó là historical snapshot và phải reconcile với current source, không phải lý do giữ finding kỹ thuật sai.

## 3. Documentation Inventory

### 3.1. Source of truth

- Requirements/constraints: `docs/phase2/00_REQUIREMENTS_AND_BASELINE.md`, P1-05; `docs/phase2/03_ARCHITECTURE_DECISIONS.md`, AF-10, G3.2§5/QAS-D1…D3, ADR004, G3.5 ownership/merge.
- Approved implementation/security contract: `docs/phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md` §§1–8. Exact IDs/deps/status/owners: `docs/phase2/TASK_TRACKER.md` §5. Workflow/DoD: `docs/phase2/GIT_WORKFLOW.md` §§2–5; ROADMAP §§6–7,11.
- Actual code: source ở ref/worktree cụ thể. Actual result: raw XML + run JSON + base/patch identity. `docs/huyhoang/` là supporting runbooks/evidence, không thay official acceptance. Requirements approved28/11 không đồng nghĩa implementation approved.
- Historical assignment/business README/UC18 không cho phép tự đổi CUSTOMER+EMPLOYEE order-read policy được ADR004 giữ. G1/G2 là origin/baseline, không current implementation status.

Detailed exact-path inventory with purpose, authority, status and section anchors follows in §3.2 below (generated from relevant repository documents); all important requirements are extracted separately in §§4–5/15. Không chỉ dựa filename hoặc mtime làm evidence.

### 3.2. Detailed inventory

| Exact file path | Purpose / extracted important content | Authority / last known status | Relevant sections / task IDs |
|---|---|---|---|
| `AGENTS.md` | Scope, ownership, dependency gate; no unsolicited commit | Canonical local instructions; last file commit `b381ff9 2026-11-28` | Body/instructions; G4-A/B/C/D |
| `docs/phase2/00_REQUIREMENTS_AND_BASELINE.md` | P1-05 API→business→data; business không import web/DB; preserve scope/config | Canonical requirements; historical baseline results; last file commit `24b3ace 2026-11-20` | L11 1. Project Overview; L22 2. Assignment Requirements; L26 Phase 1; L45 Phase 2 (`docs/2026.md` gọi là “Gợi ý Pha 2”); L54 3. Scope & Constraints; … task-specific sections cited in §§4–20; P1-05, G4-B/C/D |
| `docs/phase2/03_ARCHITECTURE_DECISIONS.md` | AF-10; QAS-D1…D3; ADR-002/003/004; G3.5 ownership/merge contract | ACCEPTED 28/11 decisions, not implementation acceptance; last file commit `dac1293 2026-11-28` | L143 5. G4-D — Fail-closed authorization boundary; L279 4. G4-D — So sánh chiến lược authorization fallback; L519 9. ADR-004 — Deny authorization by default for unmatched routes; L549 G3.5 — Implementation planning và coordination gate; L577 2. Method ownership trên file dùng chung; L595 3. Merge order; G4-A/B/C/D |
| `docs/phase2/TASK_TRACKER.md` | Exact IDs/dependencies/owners/acceptance; A/B partial reconciliation 02/12 | Canonical current status; D/C TODO; last file commit `3398fb1 2026-12-02` | L12 1. G3 — Approval and planning closeout; L21 Decision và publication record G3 ngày 28/11/2026; L27 2. G4-A — Pessimistic locking; L41 Integration record G4-A; L47 3. G4-B — Two-step fetching; … task-specific sections cited in §§4–20; G4-A-01…09/B-01…09/C-01…07/D-01…07 |
| `docs/phase2/GIT_WORKFLOW.md` | Branch/commit/review/DONE rules, method ownership, A→B→C→D | Canonical workflow; last file commit `b381ff9 2026-11-28` | L5 1. Branching strategy; L16 2. Method ownership và file dùng chung; L25 3. Quy trình cho mỗi task; L34 4. Commit convention; L55 5. Pull request, review và thứ tự merge G4; … task-specific sections cited in §§4–20; G4-A/B/C/D |
| `docs/phase2/ROADMAP.md` | Parallel development, sequential merge; M3-C/M3-D, G5 and DoD | Canonical schedule/exit criteria; last file commit `17db6ab 2026-11-28` | L10 1. Project objectives; L18 2. Current project status; L33 3. Team members and responsibilities; L42 4. Project timeline; L86 Calendar summary; … task-specific sections cited in §§4–20; C07/D07/G5 |
| `docs/phase2/implementation/G4-A_CONCURRENCY.md` | Lock graph/no-wait/transactions/conflict gates to preserve | APPROVED 28/11 canonical plan; publication checkbox stale; last file commit `dac1293 2026-11-28` | L10 1. Mục tiêu và phạm vi; L32 2. Các chi tiết đã chốt cho implementation; L34 2.1. Lock coverage; L48 2.2. Transaction boundary và isolation; L56 2.3. Lock timeout; … task-specific sections cited in §§4–20; G4-A all tasks; D integration |
| `docs/phase2/implementation/G4-B_DATA_ACCESS.md` | ID-only pagination/left fetch/count/assembly/API/query budget | APPROVED 28/11 canonical plan; publication checkbox stale; last file commit `dac1293 2026-11-28` | L10 1. Mục tiêu và phạm vi; L29 2. Các chi tiết đã chốt cho implementation; L31 2.1. Fetch plan và pagination consistency; L40 2.2. Transaction isolation và snapshot; L47 2.3. Query budget; … task-specific sections cited in §§4–20; G4-B all tasks; D integration |
| `docs/phase2/implementation/G4-C_DEPENDENCY_BOUNDARIES.md` | Repository exceptions, service mapping, no reverse dependency/cycle, Auth handoff | APPROVED 28/11 canonical plan; publication checkbox stale; last file commit `dac1293 2026-11-28` | L11 1. Mục tiêu và phạm vi; L32 2. Các chi tiết đã chốt cho implementation; L34 2.1. Exception boundary; L44 2.2. Dependency direction; L52 2.3. Architecture-test policy; … task-specific sections cited in §§4–20; G4-C all tasks; D integration |
| `docs/phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md` | Default deny/current18 roles/probe/headers/shared-test ownership/exact scope | APPROVED 28/11 canonical plan; publication checkbox stale; last file commit `dac1293 2026-11-28` | L11 1. Mục tiêu và phạm vi; L33 2. Các chi tiết đã chốt cho implementation; L35 2.1. Authorization policy; L45 2.2. Current-route behavior preservation; L59 2.3. Synthetic unlisted-route proof; … task-specific sections cited in §§4–20; G4-D all tasks; D integration |
| `docs/phase2/01_SYSTEM_ASSESSMENT.md` | Historical finding/root-cause inventory AF/RC; not G4 completion | Historical G1 canonical assessment; last file commit `24b3ace 2026-11-20` | L5 1. Project & Assessment Overview; L13 2. Scope & Assessment Methodology; L28 3. Assessment Documents & Completion Status; L43 4. Final System Assessment Review; L45 4.1. Overall assessment; … task-specific sections cited in §§4–20; G4-C/D origins; SEC2-03/TEST-06 |
| `docs/phase2/System Assessment/02_ARCHITECTURE_ASSESSMENT.md` | Repository/service reverse dependency/one cycle origin | Historical G1 canonical assessment; last file commit `24b3ace 2026-11-20` | L1 2. Architecture Assessment; L7 2.1. Architectural Overview; L26 2.2. Layered Architecture; L59 2.3. Component Responsibilities; L77 2.4. Dependency & Coupling Analysis; … task-specific sections cited in §§4–20; G4-C/D origins; SEC2-03/TEST-06 |
| `docs/phase2/System Assessment/05_API_ASSESSMENT.md` | 18 path-method inventory/API error/role drift reference | Historical G1 canonical assessment; last file commit `24b3ace 2026-11-20` | L1 5. API Assessment; L5 5.1. API Overview & Inventory; L42 5.2. REST Design Assessment; L53 5.3. Request & Response Contracts; L76 5.4. Authentication & Authorization Matrix; … task-specific sections cited in §§4–20; G4-C/D origins; SEC2-03/TEST-06 |
| `docs/phase2/System Assessment/06_SECURITY_ASSESSMENT.md` | SEC2-03 Medium future-route authenticated fallback exposure;18 current routes covered | Historical G1 canonical assessment; last file commit `24b3ace 2026-11-20` | L1 6. Security Assessment; L5 6.1. Security Architecture Overview; L44 6.2. Authentication Assessment; L60 6.3. JWT Security Assessment; L75 6.4. Authorization & Access Control; … task-specific sections cited in §§4–20; G4-C/D origins; SEC2-03/TEST-06 |
| `docs/phase2/System Assessment/08_TESTING_ASSESSMENT.md` | TEST-06 Medium–High security test gap; fail-closed guard missing | Historical G1 canonical assessment; last file commit `24b3ace 2026-11-20` | L1 8. Testing Assessment; L5 8.1. Test Suite Overview & Inventory; L46 8.2. Unit Testing; L62 8.3. Web & API Testing; L77 8.4. Integration & Database Testing; … task-specific sections cited in §§4–20; G4-C/D origins; SEC2-03/TEST-06 |
| `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md` | A merge/one-time exception; B rebase ce68896; recorded135/175/query 3 | Current recorded 02/12 evidence narrative, no independent new run; last file commit `3398fb1 2026-12-02` | L7 Provenance and rebase; L17 PR #6 workflow-exception decision; L26 A+B targeted integration gate; L55 Full verification; L61 Acceptance and handoff; A09/B07/B08/B-R01 |
| `docs/phase2/evidence/G4-B-09_PR_PREPARATION.md` | Draft PR title/body/checklist/B-R01 resolution; stale remaining-publication boxes after actual merge | Preparation/historical relative to Git main; last file commit `3398fb1 2026-12-02` | L3 Proposed title; L7 Proposed PR body; L9 Summary; L19 Architecture and scope; L26 B-R01 resolution; … task-specific sections cited in §§4–20; B09 |
| `docs/huyhoang/README.md` | Navigation/authority hierarchy/glossary, snapshot limitations | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Cách sử dụng; L21 Kết quả hardening hiện hành — 01/12/2026; L32 Quy ước trạng thái; L45 Cấu trúc và mục đích từng file; L104 Việc tiếp theo; G4-A/D; B/C review and integration |
| `docs/huyhoang/00_MASTER_EXECUTION_PLAN.md` | A/D execution and reviewer duties; old critical path | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Mục đích và phạm vi; L19 WBS và thứ tự thực hiện; L36 Lịch, critical path và phối hợp; L42 Chiến lược test-first và evidence; L50 Definition of Done và documentation order; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/01_TASK_OWNERSHIP_MATRIX.md` | Primary/reviewer cross-check; canonical workflow prevails | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L9 Nguồn và cách dùng; L13 Primary Owner — Nguyễn Văn Huy Hoàng; L48 Reviewer — Nguyễn Văn Huy Hoàng; Primary Owner — Bùi Công Huy; L92 Ranh giới thao tác; L98 Kiểm soát hoàn tất; L104 Hardening01/12 — ownership recheck và readiness; G4-A/D; B/C review and integration |
| `docs/huyhoang/02_CURRENT_STATE_AND_GAP_ANALYSIS.md` | Task gap cards/local updates, not new integrated result | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L13 Phương pháp và giới hạn; L19 30 primary task cards; L21 G3-02 — Review implementation plans; L40 G3-04 — Publish approved G3 docs; L59 G4-A-01 — Targeted concurrency test skeleton; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md` | Predecessor graph; reconcile new A/B merges | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Đồ thị điều phối; L51 Điểm chặn và song song; L59 Kiểm soát hoàn tất; L65 Hardening01/12 — dependency validation và ready frontier; G4-A/D; B/C review and integration |
| `docs/huyhoang/04_RISK_AND_BLOCKER_REGISTER.md` | Scope/evidence/timeline/UC18 discrepancy risks | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Quy ước; L32 Discrepancy cần giải thích, không tự sửa nguồn; L44 Open decisions; L48 Kiểm soát hoàn tất; L54 Finding bổ sung B-R01 — High / OBSERVED; L58 Hardening01/12 — risk disposition mới; G4-A/D; B/C review and integration |
| `docs/huyhoang/05_IMPLEMENTATION_READINESS_GATE.md` | Mixed historical NEEDS_APPROVAL and local execution notices, not current official status | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L10 Quy tắc đánh giá khách quan; L16 Rubric từng cột; L22 Primary Owner — Hoàng; L59 Reviewer — Hoàng; primary owner Huy; L103 GO/NO-GO và approval limits; G4-A/D; B/C review and integration |
| `docs/huyhoang/06_OPEN_DECISION_REGISTER.md` | OD01…08; pending threshold/proof scope; OD04 stale after ce68896 | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L3 Current decisions under user exception; L15 Quy tắc; L30 Interpretation checkpoint A-03 (không mở thêm task); L34 Câu hỏi cần quyết định thực sự; G4-A/D; B/C review and integration |
| `docs/huyhoang/07_CODING_EXECUTION_PLAYBOOK.md` | Task-local JDK 21, task prompts/stop conditions; not publishing authorization | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L10 Common execution contract; L25 Checkpoint 1 — G4-A-01: targeted concurrency test skeleton; L60 Checkpoint 2 — G4-A-02: repository lock methods; L81 Checkpoint 3 — G4-A-03: application NO_WAIT gate; L106 Checkpoint 4 — G4-A-04 / G4-A-05: locked snapshot và batch stock; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/DISCOVERY_SNAPSHOT.md` | Historical b10fbe6 source/branch snapshot | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L13 Scope / trạng thái ban đầu; L19 Git sources; L33 Architecture / configuration; L39 Danh mục tài liệu đã đọc và fingerprint; L76 Source / test catalogue (OBSERVED main); … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/DOCUMENTATION_HARDENING_REPORT.md` | Historical documentation/evidence gaps and handoff | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L7 Executive conclusion; L13 Severity / disposition; L24 Finding register; L50 Rubric audit cho toàn bộ46 tài liệu; L116 Technical decisions clarified; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/VALIDATION_REPORT.md` | Documentation/link validation, not runtime security proof | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L3 Final deferred-execution audit; L9 Current implementation validation — 01/12/2026; L36 Actual runtime/preflight results; L51 Documentation validation rubric/results; L75 Reproducible validation commands; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/IMPLEMENTATION_EXECUTION_LOG.md` | Actual local A164/D111/CD187/D169-1failure; source/patch resume and ownership | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L6 Current outcome; L12 Workspaces and evidence; L20 Task execution and acceptance — all69; L94 Technical evidence and self-review; L110 Consolidated human review backlog; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md` | B-R01 High on eaf2597/PF17, task-level observations and required gates; needs new-head update | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Snapshot và actual implementation; L21 Finding B-R01 — High, cần sửa trước merge; L27 Review từng task; L41 Checklist kỹ thuật và integration; L61 Reviewer closure; L67 Hardening 01/12 — independently verified finding và handoff; G4-A/D; B/C review and integration |
| `docs/huyhoang/Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md` | C39 selected/source review and CD187; integrated C handoff still pending | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L15 Snapshot và actual implementation; L21 Evidence posture; L25 Review từng task; L37 Boundary và behavior checklist; L48 D handoff; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md` | Method ownership, reject rules, cross-review/handover; not approval | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L11 Quy tắc review; L41 Cross-phase reject checklist; L47 Reviewer closure; L53 Hardening 01/12 — shared method-level integration matrix; G4-A/D; B/C review and integration |
| `docs/huyhoang/G3/ARCHITECTURE_DECISION_REVIEW.md` | Project decision/publication vs individual approval distinction | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L9 Mục tiêu; L13 Kết quả hiện trạng; L25 Review rationale; L29 Acceptance và giới hạn; L36 Kiểm soát hoàn tất; L42 Hardening01/12 — G3 gate không reopen; G4-A/D; B/C review and integration |
| `docs/huyhoang/Evidence/EVIDENCE_INDEX.md` | Actual baseline/PF/implementation/deferred artifact links; some summaries stale | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L3 Current deferred-review run `deferred-20261201T103453Z`; L10 Current implementation evidence — 01/12/2026; L31 Phân loại evidence; L47 Read-only verification trong khảo sát30/11; L61 Toàn bộ evidence documentation inventory; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/Evidence/EVIDENCE_GAP_REGISTER.md` | Review/integrated SHA gaps; old B-R01/A merge claims need reconciliation | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L11 Snapshot và priority; L29 Closure rule; L33 Hardening01/12 — closure theo evidence layer; G4-A/D; B/C review and integration |
| `docs/huyhoang/Evidence/EVIDENCE_COLLECTION_GUIDE.md` | Source+dirty patch/JVM/command/raw outcomes/redaction protocol | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L9 Evidence schema và quy trình PLANNED; L28 Commands và bảo toàn report; L44 Provenance và acceptance result; L48 Checklist; L55 Hardening01/12 — reproducible record và immutability; G4-A/D; B/C review and integration |
| `docs/huyhoang/Evidence/PREFLIGHT_EXECUTION_REPORT.md` | PF14 baseline90; PF17B26/1failure,C39; PF21 BEFORE expected RED; historical | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L6 Isolation và bảo vệ working tree; L14 Toolchain/resource kết quả thực tế; L32 Actual build/test ledger; L47 Isolated NOWAIT / harness primitive capability — PF20; L55 Exact command/timestamp/exit/artifact ledger; … task-specific sections cited in §§4–20; G4-A/D; B/C review and integration |
| `docs/huyhoang/G5/01_FULL_REGRESSION_PLAN.md` | Integrated full/API/security/architecture gates after all merges; D targeted not G5 | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L11 Entry / current state; L15 Procedure PLANNED; L32 Exit; L36 Checklist hoàn tất; L42 Hardening 01/12 — baseline không thay integrated acceptance; G4-A/D; B/C review and integration |
| `docs/huyhoang/G5/03_FIX_AND_RETEST_PROCEDURE.md` | Reproducer/impact-based retest, retain failures; no rerun-until-green | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L11 Entry và failure classification; L23 RCA record mẫu — PLANNED chưa có incident thật; L27 Workflow; L35 Sau freeze; L39 Checklist hoàn tất; L45 Hardening 01/12 — reproducible incident scope; G4-A/D; B/C review and integration |
| `docs/huyhoang/G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md` | All merges/gates before freeze, source/JAR/role matrix review | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L11 Vai trò và entry; L28 Manifest tối thiểu — PENDING values; L32 Reject conditions; L36 Checklist hoàn tất; L42 Hardening 01/12 — freeze hard stops; G4-A/D; B/C review and integration |
| `docs/huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md` | Four ADR evidence and limitations; local proof vs official acceptance | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L3 Provisional evaluation from actual local implementation; L23 Ledger theo từng criterion; L42 Cách chốt; L46 Checklist hoàn tất; L52 Hardening 01/12 — evidence layers và entry gate; G4-A/D; B/C review and integration |
| `docs/huyhoang/G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md` | Requirement→ADR→source→test→evidence/status; provisional refs | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L8 Cách đọc; L84 Finalization checklist; L91 Hardening 01/12 — actual observations và finalization boundary; L97 Hardening01/12 — Test-ID coverage và actual evidence; G4-A/D; B/C review and integration |
| `docs/huyhoang/G7/07_FINAL_ACCEPTANCE_CHECKLIST.md` | Downstream final evidence/acceptance handover, not completed sign-off | Supporting / historical snapshot with local updates; not canonical acceptance; last file commit `f81378c 2026-12-01` | L3 Provisional acceptance audit — not final sign-off; L23 Entry và phân biệt completion; L40 Audit procedure; L46 Completion checklist; L52 Hardening 01/12 — actual observations và finalization boundary; G4-A/D; B/C review and integration |
| `docs/huyhoang/G4-A/01_CONCURRENCY_PROBLEM_ANALYSIS.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L9 Hiện trạng và nguyên nhân; L21 Bằng chứng đã có; L25 Phạm vi và giới hạn kết luận; L29 Checklist sử dụng; L35 Hardening 01/12 — readiness và evidence mới; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Design đã duyệt, chưa implement trên main; L30 Locked snapshot và batch mutation; L36 Acceptance và rủi ro; L40 Checklist sử dụng; L46 Hardening 01/12 — signatures, contracts và framework boundary; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Lock graph bắt buộc; L32 Sequence checkout cạnh tranh — PLANNED; L49 Admin versus checkout; L53 Verification; L57 Checklist sử dụng; L63 Hardening 01/12 — proxy, persistence context, flush và commit; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/04_IMPLEMENTATION_PLAN.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L13 Entry và branch; L29 Shared files và fixtures; L33 Definition of Done; L37 Checklist sử dụng; L43 Hardening 01/12 — executable checkpoint và GO/NO-GO; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L13 Hạ tầng và harness PLANNED; L21 Cases cụ thể; L35 Existing regression source cần giữ; L39 Evidence và acceptance; L43 Checklist sử dụng; … task-specific sections cited in §§4–20; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Câu hỏi cần chứng minh; L15 Procedure có thể tái lập sau implementation; L25 Record cần lưu — PENDING; L36 Go/no-go; L40 Checklist sử dụng; … task-specific sections cited in §§4–20; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/07_CONFLICT_HANDLING_API_CONTRACT.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Existing contract quan sát được; L27 Assertions; L31 Giới hạn thay đổi; L35 Checklist sử dụng; L41 Hardening 01/12 — exception timing và mapping assertions; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/08_REGRESSION_AND_ACCEPTANCE_PLAN.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Gates theo thứ tự; L23 Acceptance ledger; L35 Failure policy; L39 Checklist sử dụng; L45 Hardening 01/12 — readiness và evidence mới; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-A/09_PR_REVIEW_CHECKLIST.md` | Preserve A lock order/no-wait/conflict/proof/regression; used only for D impacted gates or A03 decisions | Supporting A runbook, mixed historical/local evidence; last file commit `f81378c 2026-12-01` | L11 Review package cần chuẩn bị; L26 Handoff cho B; L30 Checklist sử dụng; L36 Hardening 01/12 — readiness và evidence mới; L43 Concrete PR/commit proposal — chưa publish; G4-A; D06 impacted regression |
| `docs/huyhoang/G4-D/01_AUTHORIZATION_BASELINE.md` | BEFORE chain semantics, actual shared test name and UC18 discrepancy | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L9 Current configuration; L15 Source-level BEFORE proof; L19 Inventory bổ sung ngoài 18 business operations; L23 Discrepancy và phạm vi; L27 Checklist sử dụng; L33 Hardening 01/12 — verified baseline và matcher inventory; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md` | Default-deny design, registered probe/context isolation and local D/CD results | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L11 Thay đổi production duy nhất — PLANNED; L28 Security boundary cần chứng minh; L32 Phân biệt allow qua security và business success; L36 Risks/open issues; L40 Checklist sử dụng; … task-specific sections cited in §§4–20; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/03_ENDPOINT_ROLE_MATRIX.md` | 18×4 role rows and valid fixtures/public token nuances; PENDING prose not current results | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L9 Ma trận 18 patterns × 4 caller classes; L36 Test data / expected positive behavior; L45 Public infrastructure / token nuances; L49 Checklist sử dụng; L55 Hardening 01/12 — path-method và acceptance mapping; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/04_IMPLEMENTATION_PLAN.md` | Task breakdown/approved scope, local patches vs official gate | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L13 Entry và branch; L27 Source references và ownership; L31 Review checkpoints; L35 Checklist sử dụng; L41 Hardening 01/12 — task execution contract; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/05_SECURITY_TEST_SPECIFICATION.md` | TEST_SPEC matrix/probe/error/precedence/ownership/evidence contract | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L13 Test IDs đề xuất, chưa là methods hiện hữu; L23 Cách chứng minh không controller invocation; L29 Hạ tầng và execution; L42 Checklist sử dụng; L48 Hardening 01/12 — complete executable case contract; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md` | C/D shared-test procedure/scoped fixture patch; no production bypass | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L11 Shared test contract; L15 Integration procedure PLANNED; L23 Acceptance record — PENDING; L27 Checklist sử dụng; L33 Hardening 01/12 — C evidence và integration boundary; G4-D01…07 (see document task header) |
| `docs/huyhoang/G4-D/07_PR_REVIEW_CHECKLIST.md` | PR/checklist/proposal/commit slices/handover limits; Huy review required | Supporting detailed D runbook; mixed historical/local execution; last file commit `f81378c 2026-12-01` | L11 Checklist gate; L24 Reviewer package và limitations; L28 Checklist sử dụng; L34 Hardening 01/12 — review evidence bắt buộc; L45 Concrete PR/commit proposal — chưa publish; G4-D01…07 (see document task header) |

Additional historical references: `docs/2026.md` assignment/layering constraints; `docs/Project KTPM.md` business UC18 prose; `README.md` user-facing role summary; `src/main/resources/static/openapi.yaml` actual operation/schema reference. These are not current G4 acceptance records. `docs/phase2/02_BASELINE_BENCHMARK.md` G2.3 query diagnostics and G2.5 immutable BEFORE locks supply B plan baseline references; no re-benchmark analysis needed for D. Branch `8d4dc39:docs/phase2/TASK_TRACKER.md` local C dependency evidence documents C01…05 technical runs; main C table does not contain that handoff detail and both retain TODO official status.

## 4. Original G4-D Requirements

Origin: G1 SEC2-03 + TEST-06 → AF-10 → ADR004 ACCEPTED28/11 → QAS-D1/D2/D3 → approved D plan → tracker§5. SEC2-03 is future-route policy exposure, không chứng minh existing18 endpoints đang bị exploit. TEST-06 có thêm JWT lifecycle/negative-matrix concerns; D chỉ nhận fail-closed route-registration subset.

| Requirement | Original objective / measurable output | Source |
|---|---|---|
| QAS-D1 | Developer adds route without authorization matcher; filter refuses before controller;3/3 authenticated CUSTOMER/EMPLOYEE/ADMIN403, anonymous401, controller invocation 0 | ADR document:143–151; ADR004:519–535 |
| QAS-D2 | Preserve public/role policy on18 current operations, four caller classes;18/18 matrix rows,0 unintended allow/deny drift; allowed caller reaches valid mocked boundary | ADR document:150; plan D§2.2/4.2/7 |
| QAS-D3 | Preserve401/403 ApiError, WWW-Authenticate and Cache-Control:no-store; no business/API payload change; representative header/body regression,0 new production endpoint/matcher | ADR document:151,164–169; plan D§4.3/7 |
| D05 shared Auth | Keep outside-Auth JSON/global-error test meaningful; C-owned persistence/duplicate/race/fixture untouched | plan D§2.4/3/8; trackerD05 |
| Architecture/scope | Only terminal protectedApi fallback authenticated→denyAll; preserve two chains, explicit matcher order/public roles/JWT converter/errors; no service/repository/database/config/business redesign | plan D§1–4/7; ADR004 |
| Integration | Parallel work, merge A→B→C→D; D05 afterC05, final D on integrated A+B+C; rerun C/Auth/security and impacted checks | GIT_WORKFLOW§5; G3.5:595–604; trackerD05…07 |

Nguyên văn acceptance G3.2§5 (`docs/phase2/03_ARCHITECTURE_DECISIONS.md:163–169`):

> 1. Protected chain kết thúc bằng `.anyRequest().denyAll()`; explicit matcher của 18 endpoint giữ nguyên.
> 2. Role matrix bao phủ **18/18** endpoint và bốn caller classes; public/role behavior không drift.
> 3. Synthetic test-only unlisted route trả 403 cho valid CUSTOMER/EMPLOYEE/ADMIN, 401 cho anonymous và controller invocation bằng 0.
> 4. Existing Auth/Food/Cart/Order security regression, C architecture/Auth gates và 401/403/no-store contract pass sau integration.
> 5. Không thêm endpoint production, wildcard allow-list, JWT key rotation/revocation, observability hoặc business/database change.

Functional scope: Auth register/token public; Food GET list/search/detail public; Food writes ADMIN; Cart CUSTOMER; Order create/cancel CUSTOMER, list/detail CUSTOMER+EMPLOYEE, confirm/status EMPLOYEE. ADMIN không implicit hierarchy. Keep positive HTTP statuses (201register/create,204Fooddelete,200other fixtures) và principal actor identity/ownership.

Nonfunctional/security constraints: no production route19, no permissive fallback on errors, no JWT lifecycle/key rotation/audit/rate-limit redesign/TLS/proxy work, no business/payload/schema/config/topology/transaction change, no ArchUnit weakening or cross-owner edits. Role matrix is MVC boundary proof; not DB/BOLA/cryptography proof.

Deliverables: immutable BEFORE/source/expected RED; one-line production policy; matrix/boundary/header tests; scoped sharedAuth test integration; same-source D+C+impacted evidence and ownership diff; real reviewed merged D PR/SHA. D07 DoD additionally requires C07/D06, Huy approval and merge metadata. Phase2 DoD at ROADMAP§11 is broader (G5/freeze/AFTER/final package); no benchmark work authorized here.

Canonical dependency graph: D01←G3-04(DONE); D02←D01; D03←D01,D02; D04←D02; D05←D04,C05; D06←D03,D04,D05,C06; D07←D06,C07. Supporting local verification does not self-close official predecessors.

## 5. D-01 to D-07 Task Matrix

Exact IDs `G4-D-01`…`G4-D-07`; plan labels D0…D7 are steps, not new task IDs. Owner all D: Nguyễn Văn Huy Hoàng; reviewer Bùi Công Huy. All main tracker D rows currently TODO, none OFFICIALLY_ACCEPTED. Detailed17-field task cards follow.

### G4-D-01 — Authorization baseline and failing boundary tests

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-01 |
| 2. Original requirement | Lưu source-level BEFORE; tạo skeleton 18-endpoint role matrix và synthetic-unlisted-route proof trước implementation |
| 3. Objective | Authorization baseline and failing boundary tests |
| 4. Expected output | BEFORE evidence + failing security tests |
| 5. Original acceptance criteria | Chứng minh authenticated fallback hiện cho test-only unlisted route đi qua; không ghi runtime pass khi chưa chạy |
| 6. Dependencies | G3-04 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | Existing test-first skeleton, BEFORE79/3 expected RED valid-role unlisted; original source patch archived. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json` + source patch/raw XML |
| 12. Remaining implementation | No new baseline production work; preserve original RED instead of re-creating it on current main. |
| 13. Remaining documentation | Link BEFORE source/patch/raw reports and actual D01 technical review; no automatic official closure. |
| 14. Local status | LOCAL_VERIFIED / REVIEW_READY (BEFORE only) |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | Huy review/acceptance, D source unpublished. |
| 17. Next action | Review original artifacts/provenance before successor acceptance. |

### G4-D-02 — Implement default-deny fallback

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-02 |
| 2. Original requirement | Đổi terminal rule trong `SecurityConfiguration.protectedApi` từ authenticated fallback sang `denyAll` |
| 3. Objective | Implement default-deny fallback |
| 4. Expected output | Fail-closed production policy |
| 5. Original acceptance criteria | Chỉ terminal fallback đổi; public routes và explicit role matchers không đổi; không thêm endpoint production |
| 6. Dependencies | G4-D-01 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | D protectedApi line38 denyAll; one-line tracked config diff against b10fbe6. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json` (111 selected) |
| 12. Remaining implementation | Reuse existing fallback patch on correct integrated base when authorized; no alternative auth subsystem. |
| 13. Remaining documentation | Record new head/base/dirty patch and narrow ownership diff. |
| 14. Local status | LOCAL_VERIFIED / REVIEW_READY on D; NOT_IMPLEMENTED main |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | D01 official TODO; main has not integrated D. |
| 17. Next action | Preserve feature worktree and prepare exact reviewed patch for ready C base. |

### G4-D-03 — Complete 18-endpoint role matrix

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-03 |
| 2. Original requirement | Data-driven regression cho anonymous, CUSTOMER, EMPLOYEE, ADMIN trên đủ 18 endpoint patterns |
| 3. Objective | Complete 18-endpoint role matrix |
| 4. Expected output | Authorization matrix tests |
| 5. Original acceptance criteria | 18/18 route policy rows; current public/role permissions và valid behavior được bảo toàn |
| 6. Dependencies | G4-D-01, G4-D-02 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | approvedOperationsPreserveRolePolicy 72 cases; actual chains/controller spies, mocked services/decoder. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json` (111 selected) |
| 12. Remaining implementation | Keep matrix; recheck inventory on integrated base; add only confirmed missing representative TEST_SPEC cases. |
| 13. Remaining documentation | Trace 18 rows×4 to case evidence; label old vs final integrated results. |
| 14. Local status | LOCAL_VERIFIED / REVIEW_READY old D snapshot |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | D01/02 official TODO; current A+B+C runtime absent. |
| 17. Next action | Review rows/valid fixtures then rerun after ready C integration. |

### G4-D-04 — Synthetic unlisted-route and error contract

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-04 |
| 2. Original requirement | Xác minh unlisted test route fail closed và 401/403/no-store/WWW-Authenticate giữ nguyên |
| 3. Objective | Synthetic unlisted-route and error contract |
| 4. Expected output | Boundary/error regression evidence |
| 5. Original acceptance criteria | Valid CUSTOMER/EMPLOYEE/ADMIN đều 403, anonymous 401, controller invocation 0; không production allow-list |
| 6. Dependencies | G4-D-02 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | registeredUnlistedRouteMustNeverInvokeController4 + invalidBearerNeverReachesControllerInProtectedChain3; code/path/headers/counters. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json` (111 selected) |
| 12. Remaining implementation | Keep registered probe outside matchers; assess exact body/message/infra/precedence coverage, no matcher bypass. |
| 13. Remaining documentation | Attach handler presence, counters, response and context isolation evidence. |
| 14. Local status | LOCAL_VERIFIED / REVIEW_READY old D snapshot |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | D02 official TODO; final integrated results absent. |
| 17. Next action | Retain existing7 cases; close bounded test coverage gaps only if demonstrated. |

### G4-D-05 — Integrate shared Auth test ownership

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-05 |
| 2. Original requirement | Sau C-05, cập nhật đúng `OtherModuleController`/`scope-check` blocks hoặc test-only security setup; không sửa persistence cases |
| 3. Objective | Integrate shared Auth test ownership |
| 4. Expected output | Conflict-free Auth test integration |
| 5. Original acceptance criteria | Global JSON/error coverage còn hiệu lực; C-owned duplicate/persistence assertions và fixtures không đổi |
| 6. Dependencies | G4-D-04, G4-C-05 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | D05-owned-auth-blocks.patch tested on8d4dc39+exactD; not applied featureD; adds scoped chain/import. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-CD-compatibility.json`, `D06-CD-full-regression.json`, `D06-standalone-full.json` (different scopes) |
| 12. Remaining implementation | Apply/reconcile D-owned setup only after C05 handoff/correct C base; leave persistence fixtures/assertions. |
| 13. Remaining documentation | C05 source/evidence/handoff and final owned diff/context separation. |
| 14. Local status | BLOCKED_EXTERNAL feature integration; LOCAL_VERIFIED detached CD patch |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | C05 TODO; C not integrated A+B; D feature missing scope policy. |
| 17. Next action | Huy provides C handoff; Hoàng uses prepared narrow patch on ready base. |

### G4-D-06 — Targeted and combined authorization gate

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-06 |
| 2. Original requirement | Chạy D matrix/boundary tests, existing security/web/Auth regression và impacted C gates trên branch cập nhật |
| 3. Objective | Targeted and combined authorization gate |
| 4. Expected output | Authorization + impacted-gate report |
| 5. Original acceptance criteria | 18/18 matrix, unlisted denial, C architecture/Auth và existing security regression pass; không scope drift |
| 6. Dependencies | G4-D-03, G4-D-04, G4-D-05, G4-C-06 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | D selected111 pass; CD104 targeted/full187 pass; standalone 169/1failure. None final A+B+C+D. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-CD-compatibility.json`, `D06-CD-full-regression.json`, `D06-standalone-full.json` (different scopes) |
| 12. Remaining implementation | After D05/C integration run D/C/impacted A+B exact-source gates; only D-owned fixes if actual failure. |
| 13. Remaining documentation | Raw XML/case JSON/command/JVM/UTC/exit/skips/source+patch identity, retain169failure. |
| 14. Local status | BLOCKED_INTEGRATION / BLOCKED_EXTERNAL; standalone BLOCKED_TECHNICAL fixture |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | D05+C06 TODO; same-source combined base absent. |
| 17. Next action | Execute §14 commands only in future implementation phase with prerequisites evidenced. |

### G4-D-07 — Rebase, PR review and merge

| Field | Requirement / observed context |
|---|---|
| 1. Exact task ID | G4-D-07 |
| 2. Original requirement | Sau C merge, rebase D lên integrated A+B+C, rerun gates, review và merge cuối |
| 3. Objective | Rebase, PR review and merge |
| 4. Expected output | Merged G4-D PR |
| 5. Original acceptance criteria | Reviewer approves; merge SHA recorded; A/B/C behavior và test ownership preserved |
| 6. Dependencies | G4-D-06, G4-C-07 |
| 7. Owner / reviewer | Nguyễn Văn Huy Hoàng / Bùi Công Huy |
| 8. Existing implementation | No D task commit or merged PR; feature headb10fbe6 dirty, proposed PR body exists. |
| 9. Relevant source files | `src/main/java/org/example/config/SecurityConfiguration.java:19–49`; main BEFORE vs D worktree AFTER; existing Auth contracts §§8/13 |
| 10. Relevant test files | D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java:34–188`; D05+ adds D-owned `src/test/java/org/example/AuthIntegrationTest.java` setup/blocks; C tests §14 read-only |
| 11. Existing evidence | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-CD-compatibility.json`, `D06-CD-full-regression.json`, `D06-standalone-full.json` (different scopes) |
| 12. Remaining implementation | Future authorized integration/rebase must preserve dirty work and A/B/C; no Git mutations now. |
| 13. Remaining documentation | Real final head/base/CI/approval/merge SHA, scoped evidence/checklist/tracker only authorized. |
| 14. Local status | BLOCKED_EXTERNAL / BLOCKED_REVIEW; proposal partially REVIEW_READY |
| 15. Official acceptance status | TODO in main tracker; not OFFICIALLY_ACCEPTED |
| 16. Blocker | D06 incomplete,C07 not merged; no publishing authorization in this task. |
| 17. Next action | Huy closes C integration; Hoàng completes D gate; Huy reviews D; publish only when explicitly instructed. |

## 6. Current G4-D Implementation

One Maven Spring Boot layered monolith under `org.example`, not four deployable modules. `Application` scans components. D adds no domain/application service, repository, DB migration, configuration property, custom auth filter/interceptor or permission port. Existing collaborators are read-only dependencies.

| Exact path / class | Responsibility, contract and dependencies | Behavior/status/limitation / requirement |
|---|---|---|
| `src/main/java/org/example/config/SecurityConfiguration.java` | publicAuth/protectedApi package-private @Bean methods return SecurityFilterChain, consume HttpSecurity/ObjectMapper/LoginRateLimiter; JWT→AuthenticatedUser+ROLE_* | Mainline38authenticated; D/CD dirty denyAll. Only terminal rule D-owned; QAS-D1…D3 |
| `src/main/java/org/example/shared/api/AuthenticatedUser.java` | record(String userId,Role role); rejects blank/null identity and null role | Existing beforeC; not positive numeric ID validation; QAS-D2 |
| `src/main/java/org/example/shared/api/Role.java` | CUSTOMER,EMPLOYEE,ADMIN enum | No hierarchy/permissions collection; existing beforeC |
| `src/main/java/org/example/common/CurrentUser.java` | static id(AuthenticatedUser)→positive long or BusinessException.forbidden | Consumer identity boundary, no repository lookup; preserve actor/BOLA behavior |
| `src/main/java/org/example/platform/config/AdapterConfiguration.java` | Clock/passwordHasher/RSAKey/tokenIssuer/jwtDecoder/limiter beans; RS256 and times/issuer/audience/sub/role validation | Inherited infrastructure, no D property or C auth redesign; no key material copied |
| `src/main/java/org/example/platform/security/LocalRsaTokenIssuer.java` | TokenIssuer adapter, issue(AuthenticatedUser)→AccessToken; subject,role,issuer,audience,time claims | Existing RSA>=2048/TTL>0; D decoder mocked so no crypto claim |
| `src/main/java/org/example/platform/security/LoginIpFilter.java` | OncePerRequestFilter only POST/api/auth/token; limiter.ip or429/no-store/Retry-After | Existing publicAuth filter; D doesn't change |
| `src/main/java/org/example/platform/security/LoginRateLimiter.java` | Clock/config-based email/IP limits; LimitExceeded | Matrix mocks limiter; existing limiter tests remain needed |
| `src/main/java/org/example/controller/AuthController.java` | register(RegisterRequest)→201AccountRecord; login(LoginRequest)→200TokenResponse; services+email quota | UC01/02 public, strict JSON via AuthJsonAdvice, unchanged by D |
| `src/main/java/org/example/controller/FoodController.java` | getFoods/getFoodById/searchFoods/createFood/updateFood/deleteFood→FoodService | UC03…08; public reads,ADMIN writes in filter, no D edit |
| `src/main/java/org/example/controller/CartController.java` | getCart/addToCart/updateCartItem/removeCartItem; @AuthenticationPrincipal→CurrentUser.id→CartService | UC09…12 CUSTOMER/owner identity; no D edit |
| `src/main/java/org/example/controller/OrderController.java` | create/list/get/cancel/confirm/updateStatus; principal+role→OrderService; no-store,Location | UC13…18; service owner/scope checks unchanged by D |
| `src/main/java/org/example/common/ApiError.java` | status/code/message/path/optional field errors shared DTO | QAS-D3, no schema change |
| `src/main/java/org/example/common/GlobalErrors.java` | business400/403/404/409, validation/method/media/integrity, typed lock409CONCURRENT_UPDATE, generic500INTERNAL_ERROR, no-store | Preserve A conflict and C generic error contract, no D edit |
| `src/main/java/org/example/controller/AuthErrors.java` | AuthFailure401invalid/403inactive/400validation, duplicate409ACCOUNT_CONFLICT, quota429 | C outward contract unchanged; D read-only |
| `src/main/java/org/example/controller/AuthJsonAdvice.java` | Strict mapper copy scoped AuthController; unknown/trailing/scalar coercion rejected | D05 must keep other-controller lenientJSON/shared500 coverage |
| `src/main/java/org/example/service/RegisterService.java`, `LoginService.java` | Auth use cases; repository/password/token ports; C maps repo exceptions to existing service errors | Main pre-C, branchC implementations; no permission evaluator, C-owned |
| `src/main/java/org/example/repository/AccountRepository.java`, `MySqlAccountRepository.java`, `UserRepository.java` | Account port/adapter/JPA storage; C cleans reverse dependency | Main still imports two service exceptions in adapter; C has local exceptions |
| D worktree `src/test/java/org/example/FailClosedAuthorizationTest.java` | MVC actual chains/controller spies, mocked services/JwtDecoder/limiter, registered probe/counters | 79 local invocations, untracked not main; D01…04/06 |
| CD worktree `src/test/java/org/example/AuthIntegrationTest.java`, ScopeSecuritySetup | Nested @TestConfiguration/@Order0 chain for exactly two JSON/error fixtures | D05 prepared patch, not featureD/main; must not enter boundary context |

Public signatures/critical code at §13; exact methods/results at §14. No custom interceptor, method-security annotations or PermissionEvaluator were observed in relevant production search. Domain services/ports/adapters remain existing layered application, not new D framework.

## 7. DenyAll Implementation

1. **Location:** `SecurityConfiguration.protectedApi` terminal `.anyRequest()` line38. Main/B=`authenticated`; D/CD dirty source=`denyAll`. No D commit exists in observed history.
2. **Denied scope:** unmatched requests reaching protected chain after explicit policies. Test `/phase2-unlisted/probe`, legacy `/scope-check/echo,error` without test-only setup qualify. Existing18 operations not globally denied. Existing wildcard paths still match; “unlisted” means outside matcher set, not merely absent from OpenAPI.
3. **Temporary?: No.** ADR004 permanently establishes fail-safe default. C readiness does not authorize replacing denyAll with authenticated/permitAll. No temporary module shutdown design found.
4. **Future route opening conditions:** actual approved endpoint/policy requirement, explicit authorization matcher and role-matrix evidence/review. D scope forbids new production matchers/routes. Widening fallback requires ADR/plan review, not integration workaround.
5. **Error contracts:** anonymous protected/unlisted401UNAUTHENTICATED/Bearer/no-store; valid wrong-role/unmatched403FORBIDDEN/no-store; invocation 0. Protected invalid bearer401 even public FoodGET. Auth path chain has no resource-server filter and preserves different public bearer nuance. 403 handler does not promise WWW-Authenticate.
6. **Remain fail closed:** all unmatched routes; invalid/missing/expired protected token; invalid role claim via decoder; forbidden roles; invalid/nonpositive DB ID at CurrentUser consumer. No grant on repository/permission exception. Existing service business403 remains separate from filter authz403.
7. **D05 exact gap:** feature D lacks scoped Auth fixture policy and accepted C05 handoff/correct base. Existing patch fixes expected legacy200→403 fixture failure in isolatedCD while retaining JSON200/generic500 assertions. No production bypass needed.
8. **D06 exact gap:** final D+C+impacted A+B same-source gate/raw evidence/ownership review; check body/infrastructure/precedence test completeness. Isolated187 is insufficient. Standalone169/1failure must remain recorded.
9. **D07 dependence:** D06 andC07 direct; D05 transitive throughD06. Requires shared fixture compatibility, C merged, Huy review, authorized publish/merge/SHA record.

Comparison `b10fbe6..8d4dc39` for SecurityConfiguration/shared.api/TokenIssuer is empty: C did not redesign shared auth or invalidate denyAll contract.

## 8. Shared Auth Integration Contract

### 8.1. Authentication and authorization flow

POSTtoken → publicAuth/LoginIpFilter → AuthController email limiter/validation → LoginService credential/password/account-state → TokenIssuer.issue(AuthenticatedUser) → signed token. Protected request → resource-server decoder/validator → converter creates UsernamePasswordAuthenticationToken principal AuthenticatedUser + ROLE_* → ordered requestMatchers→controller @AuthenticationPrincipal→CurrentUser.id→service owner/scope.

Spring Security request context carries Authentication. No custom principal bus, PermissionService, AuthorizationService, PermissionEvaluator, @PreAuthorize/@Secured/@RolesAllowed/@EnableMethodSecurity observed. C only translates repository exceptions; no new permission evaluation flow. Auth service invalid credentials/inactive errors differ from filter authentication/authorization handlers; preserve both.

### 8.2. Public contracts (existing before C)

```java
public record AuthenticatedUser(String userId, Role role) {
    public AuthenticatedUser {
        if (userId == null || userId.isBlank()) throw new IllegalArgumentException("userId không được rỗng");
        Objects.requireNonNull(role, "role");
    }
}
public enum Role { CUSTOMER, EMPLOYEE, ADMIN }
public interface TokenIssuer { AccessToken issue(AuthenticatedUser user); }
public interface AccountRepository {
    boolean existsByEmailOrPhone(String email, String phone);
    AccountRecord createCustomer(NewCustomer input);
    Optional<AccountCredential> findCredentialByEmail(String email);
}
```

Sources: `src/main/java/org/example/shared/api/{AuthenticatedUser,Role}.java`; `service/TokenIssuer.java`; `repository/AccountRepository.java`. Exact package roots are `src/main/java/org/example/`. Contract unchanged in Cdiff. AuthenticatedUser only requires nonblank subject, numeric validation is downstream CurrentUser.

C exceptions at `8d4dc39:src/main/java/org/example/repository/{AccountRepositoryException,DuplicateAccountRecordException}.java:1–7` (not yet main):

```java
public class AccountRepositoryException extends RuntimeException {
    public AccountRepositoryException(Throwable cause) { super(cause); }
}
public class DuplicateAccountRecordException extends AccountRepositoryException {
    public DuplicateAccountRecordException(Throwable cause) { super(cause); }
}
```

C RegisterService catches duplicate before generic, translates to existing DuplicateAccountException and initCause; general→AccountPersistenceException. LoginService wraps credential lookup; validation/hash outside repository catch; outward behavior retained. No HTTP concern in repo errors.

### 8.3. D→C dependency matrix

| D task | C component / required behavior | Actual source | Evidence / readiness |
|---|---|---|---|
| D01…04 | No C dependency for isolated fallback proof | Existing chains/principal; D patch independent | D111 local verified; official D predecessors still TODO |
| D05 | Stable C AuthIntegrationTest persistence fixtures; D-owned scope blocks unchanged | C8d4dc39 has C tests, no ScopeSecuritySetup; detachedCD adds it | C39/CD104/187; snapshot compatible, BLOCKED_EXTERNAL for accepted handoff/base |
| D06 | ArchitectureTest0 reverse dependency/0 cycle; retain all rules | C7 rules,main5 rules; main still reverse imports | PF17C7/7 andCD7/7; BLOCKED_INTEGRATION on A+B+C+D |
| D06 | C repository/service mapping/Auth web/MySQL cause/no-leak409/generic500/no-store | C implemented, no new principal/permission API | C39/CD187; final source unverified |
| D07 | C07 merged source/evidence with A+B preserved | remoteC stillb10fbe6-based, not main | Git refs/ancestry; BLOCKED_EXTERNAL/REVIEW |

**C component snapshot đủ; official integrated C base chưa đủ.** Missing actual C rebase/integration on A+B, exact-head C/Auth+impacted gates, accepted C05/C06 handoff andC07 merge/record. Không thiếu permission/principal interface hay DB migration. Hoàng có thể review/prepare D package ngay; Huy cần thực hiện C-owned integration, Hoàng review C. Không chuyển C implementation cho Hoàng trong nhiệm vụ này.

## 9. G4-B Re-review Findings

Scope current main553e9fc contains B3398fb1/fixce68896; old eaf2597 is BEFORE only. Sources: approved B plan, existing review, PF17B/PF21B01, cross-workstream review JSON, new B08 evidence, current source/tests.

| Finding | Original severity/problem/evidence | Current implementation/evidence | Proposed status / remainder |
|---|---|---|---|
| B-R01 | High; PageRequest.of in OrderService.list violates P1-05/ArchUnit DB-library ban. eaf2597:88; PF17B26tests/1Arch failure,query 8/service 13otherwisepass | ce68896 removes service import/call, primitive wrapper in repository; Arch rule unchanged. B08 records Arch 5/A+B135/full175 | **FIX_CONFIRMED_BY_STATIC_REVIEW**. New-head independent runtime NOT_VERIFIED; rerun Arch/list/query on chosen head + preserveA. Not FIX_CONFIRMED_BY_TEST of this session |
| B review/integration provenance (no historical B-R ID assigned) | Prior A merge/rebase/approval/handoff pending | A/B merges present; B08DONE; B09IN_PROGRESS/draft unchecked after PR7 merge | **PARTIALLY_FIXED** process/evidence, not code defect; actual PR7 approval/CI NOT_VERIFIED. Later reconcile real records, no automatic sign-off |
| B02/03/05 task-level review observations | Prior review JSON: no extra blocker for IDpage/left fetch/scope/page/DTO | Current query/assembly matches approved plan and wrapper preserves | No additional named technical finding found. Static reviewed, runtime regressions unrun here. Existing exact tests in§14 |

No static REGRESSION_FOUND in fix scope. Không suy full application PASS, W1 latency improvement, C architecture cycle resolution hoặc official B acceptance. Main pre-C cycle is known C scope; B Arch 5 does not check C's added 2 rules.

## 10. B-R01 Before/After Analysis

P1-05 (`00_REQUIREMENTS_AND_BASELINE.md:34`) requires API→business→data, business no web/DB libraries. `ArchitectureTest.businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries` bans `org.springframework.data..`. ADR002 requires pagination on ID query, not PageRequest in service. Primitive wrapper satisfies both.

Before (`ce68896^`, equivalent oldeaf2597list):

```java
import org.springframework.data.domain.PageRequest;
List<Long> pageIds = orders.findPageIds(ownerId, statuses, type, PageRequest.of(page, size));
```

After main `OrderService.java:75–94`, `OrderRepository.java:41–47`:

```java
// @Transactional(readOnly = true) on unchanged public OrderService.list signature
List<Long> pageIds = orders.findPageIds(ownerId, statuses, type, page, size);
default List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type,
                               int page, int size) {
    return findPageIds(userId, statuses, type, PageRequest.of(page, size));
}
```

Exact diff `git show ce68896 -- src/main/java src/test/java` below; only3files, no architecture/query/config/A mutation edits. Subsequent3398fb1 records docs/evidence.

```diff
diff --git a/src/main/java/org/example/repository/OrderRepository.java b/src/main/java/org/example/repository/OrderRepository.java
index 1f696f8..0ff78a2 100644
--- a/src/main/java/org/example/repository/OrderRepository.java
+++ b/src/main/java/org/example/repository/OrderRepository.java
@@ -41,6 +41,11 @@ public interface OrderRepository extends JpaRepository<Order, Long> {
     @Query("select o.id " + FILTER + " order by o.createdAt desc, o.id desc")
     List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type, Pageable pageable);
 
+    default List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type,
+                                   int page, int size) {
+        return findPageIds(userId, statuses, type, PageRequest.of(page, size));
+    }
+
     @Query("select distinct o from Order o left join fetch o.items where o.id in :ids")
     List<Order> findWithItemsByIdIn(Collection<Long> ids);
 
diff --git a/src/main/java/org/example/service/OrderService.java b/src/main/java/org/example/service/OrderService.java
index d1d8a53..6304205 100644
--- a/src/main/java/org/example/service/OrderService.java
+++ b/src/main/java/org/example/service/OrderService.java
@@ -9,7 +9,6 @@ import org.example.dto.OrderPage;
 import org.example.entity.*;
 import org.example.repository.OrderRepository;
 import org.example.shared.api.Role;
-import org.springframework.data.domain.PageRequest;
 import org.springframework.stereotype.Service;
 import org.springframework.transaction.annotation.Transactional;
 
@@ -86,7 +85,7 @@ public class OrderService {
         // Customers only see their own orders.
         Long ownerId = role == Role.CUSTOMER ? userId : null;
 
-        List<Long> pageIds = orders.findPageIds(ownerId, statuses, type, PageRequest.of(page, size));
+        List<Long> pageIds = orders.findPageIds(ownerId, statuses, type, page, size);
         List<Order> fetched = pageIds.isEmpty()
                 ? List.of()
                 : orders.findWithItemsByIdIn(pageIds);
diff --git a/src/test/java/org/example/OrderServiceTest.java b/src/test/java/org/example/OrderServiceTest.java
index 55a4e5d..b70b157 100644
--- a/src/test/java/org/example/OrderServiceTest.java
+++ b/src/test/java/org/example/OrderServiceTest.java
@@ -19,7 +19,6 @@ import org.example.entity.*;
 import org.example.repository.OrderRepository;
 import org.example.service.OrderService;
 import org.example.shared.api.Role;
-import org.springframework.data.domain.PageRequest;
 import static org.junit.jupiter.api.Assertions.*;
 import static org.mockito.ArgumentMatchers.*;
 import static org.mockito.Mockito.*;
@@ -150,7 +149,7 @@ class OrderServiceTest {
     }
 
     @Test void customerListIsAlwaysScopedAndEmployeeDefaultsToActiveOrders() {
-        when(orders.findPageIds(any(), any(), any(), any())).thenReturn(List.of(1001L));
+        when(orders.findPageIds(any(), any(), any(), anyInt(), anyInt())).thenReturn(List.of(1001L));
         when(orders.findWithItemsByIdIn(List.of(1001L)))
                 .thenReturn(List.of(order(OrderType.DINE_IN, OrderStatus.PENDING)));
         when(orders.countMatching(any(), any(), any())).thenReturn(7L);
@@ -158,16 +157,16 @@ class OrderServiceTest {
         assertEquals(7L, page.totalElements());
         assertEquals(1, page.content().size());
         assertEquals(new BigDecimal("130000.00"), page.content().getFirst().totalAmount());
-        verify(orders).findPageIds(4L, List.of(OrderStatus.values()), null, PageRequest.of(0, 20));
+        verify(orders).findPageIds(4L, List.of(OrderStatus.values()), null, 0, 20);
         verify(orders).countMatching(4L, List.of(OrderStatus.values()), null);
 
         var active = List.of(OrderStatus.PENDING, OrderStatus.CONFIRMED, OrderStatus.PROCESSING, OrderStatus.SHIPPING);
         service.list(EMPLOYEE, Role.EMPLOYEE, null, null, 0, 20);
-        verify(orders).findPageIds(null, active, null, PageRequest.of(0, 20));
+        verify(orders).findPageIds(null, active, null, 0, 20);
         service.list(EMPLOYEE, Role.EMPLOYEE, OrderStatus.PENDING, OrderType.DINE_IN, 1, 5);
-        verify(orders).findPageIds(null, List.of(OrderStatus.PENDING), OrderType.DINE_IN, PageRequest.of(1, 5));
+        verify(orders).findPageIds(null, List.of(OrderStatus.PENDING), OrderType.DINE_IN, 1, 5);
         service.list(CUSTOMER, Role.CUSTOMER, OrderStatus.COMPLETED, OrderType.DELIVERY, 2, 100);
-        verify(orders).findPageIds(4L, List.of(OrderStatus.COMPLETED), OrderType.DELIVERY, PageRequest.of(2, 100));
+        verify(orders).findPageIds(4L, List.of(OrderStatus.COMPLETED), OrderType.DELIVERY, 2, 100);
 
         assertCode("VALIDATION_ERROR", () -> service.list(CUSTOMER, Role.CUSTOMER, null, null, -1, 20));
         assertCode("VALIDATION_ERROR", () -> service.list(CUSTOMER, Role.CUSTOMER, null, null, 0, 0));
@@ -181,7 +180,7 @@ class OrderServiceTest {
         first.setId(1001L);
         Order second = order(OrderType.DELIVERY, OrderStatus.CONFIRMED);
         second.setId(1002L);
-        when(orders.findPageIds(4L, List.of(OrderStatus.values()), null, PageRequest.of(0, 20)))
+        when(orders.findPageIds(4L, List.of(OrderStatus.values()), null, 0, 20))
                 .thenReturn(List.of(1002L, 1001L));
         when(orders.findWithItemsByIdIn(List.of(1002L, 1001L))).thenReturn(List.of(first, second));
         when(orders.countMatching(4L, List.of(OrderStatus.values()), null)).thenReturn(2L);
@@ -193,7 +192,7 @@ class OrderServiceTest {
     }
 
     @Test void emptyPageSkipsBulkFetchButStillCounts() {
-        when(orders.findPageIds(4L, List.of(OrderStatus.values()), null, PageRequest.of(3, 20)))
+        when(orders.findPageIds(4L, List.of(OrderStatus.values()), null, 3, 20))
                 .thenReturn(List.of());
         when(orders.countMatching(4L, List.of(OrderStatus.values()), null)).thenReturn(47L);
 
@@ -209,7 +208,7 @@ class OrderServiceTest {
         first.setId(1001L);
         Order second = order(OrderType.DINE_IN, OrderStatus.PENDING);
         second.setId(1002L);
-        when(orders.findPageIds(any(), any(), any(), any()))
+        when(orders.findPageIds(any(), any(), any(), anyInt(), anyInt()))
                 .thenReturn(List.of(1001L, 1002L), List.of(1001L), List.of(1001L));
         when(orders.findWithItemsByIdIn(List.of(1001L, 1002L))).thenReturn(List.of(first));
         when(orders.findWithItemsByIdIn(List.of(1001L)))
```

Pagination preserved: page≥0,size1…100, overflow bound; CUSTOMER owner=userId, EMPLOYEE default active queue, status/type unchanged. IDquery FILTER + createdAtDESC,idDESC, List<Long> no hiddencount. Fetch distinctLEFTJOINitems/IDs noPageable preserveszero-item. assemblePageContent rejects duplicate page IDs/unexpected IDs/duplicate roots/missing IDs then reorder. Count sameFILTER, empty skipsfetch stillcounts. Mapping within readOnly/default-isolation transaction; no changed snapshot boundary. Itemorder Order.items @OrderBy("id") preserved. [OrderService:75–123; OrderRepository:30–56; plan B§§2–4.]

Budget unchanged: nonempty 3 applicationSELECT/≤4captured; empty 2. Real wrapper exercised via service in MySQL query test, not merely mock. Unit stubs move to five-argument overload. Risks to verify later: overload/stubbing error, pagination/snapshot drift, A-owned methods overwritten in integration. None introduced deliberately by this static diff; runtime still required. No latency claim from wrapper.

## 11. G4-C Dependency Readiness

C commits: be286ed(C01failingrules)→098a757(C02exceptions)→91e7ad7(C03adapter)→dfb9817(C04mapping)→8216dea(C05Authregression)→8d4dc39(C06evidence). Baseb10fbe6; noC07merge. Main C01…07TODO; branch local dependency prose does not close them.

| C component at8d4dc39 | Behavior / boundaries | Readiness/evidence |
|---|---|---|
| repository/AccountRepositoryException.java; DuplicateAccountRecordException.java | unchecked, cause-preserving, no service/controller/HTTP | Static implemented; PF17C2exceptiontests |
| repository/MySqlAccountRepository.java |0 service imports; exists/findwrap; create saveAndFlush;1062+uq_users_email/phone→duplicatewrapper; general→repoerror | PF17C6adaptertests/Auth race; snapshot ready |
| service/RegisterService.java | repository-only catches, duplicateprecheck/postcreate invariant retained, causechain |6mappingtests +Auth; C-owned |
| service/LoginService.java | lookupwrap; dummyhash/invalid/inactive/tokenissue retained | Mapping/Auth verifiedsnapshot |
| test ArchitectureTest.java | Existing5+repository→serviceban+top-levelslicesnocycle; all production classes, tests excluded | PF17C7/7, C01BEFORE7/2RED; integrated gate pending |
| test AuthIntegrationTest.java | duplicate409/no-leak, real concurrentrepoexception cause1062; Dscope-check unchanged | C8/8, CD8/8withDpolicy; not A+B+C |
| test AuthWebAndServiceTest.java | duplicate/general persistence no-leak/no-store, outwardserviceexceptions | C10/10; main only8 |
| test repository/RepositoryExceptionTest.java; MySqlAccountRepositoryTest.java | Types/causes/vendor/general/entitymapping |2+6pass; absent main |
| test service/AuthServiceExceptionMappingTest.java |6cases, no accidental hashcatch |6pass; absent main |

Path prefixes production=`src/main/java/org/example/`, test=`src/test/java/org/example/`; table paths relative to them. Exact signatures/body at§13 and methods§14. C does not change shared.api, TokenIssuer, SecurityConfiguration, Order/Cart/Food, schema/config/DTO. AccountRepository port shape unchanged. C tests use inherited MySQL8.4/TestAuthKeys fixtures, not new D infrastructure.

Potential documentation conflicts: CdiffAGENTS/workflow/tracker versus newer main A/B reconciliation. Preserve newer records, don't whole-file overwrite. Code scopes generally disjoint; future merge/conflict/runtime outcome NOT_VERIFIED. No new cycle in isolatedC evidence; don't weaken rules for unknown integratedcycle.

## 12. A/B/C/D Integration Matrix

Canonical merge **A→B→C→D** agrees ADR G3.5:595–604, workflow§5, trackerdeps andROADMAP§§5–8. Parallelcoding not parallelmerge. ActualmainA+B; detachedCD not A+B+C+D.

```mermaid
flowchart TD
    G3[Approved plans / M1 DONE] --> A[G4-A locking]
    G3 --> B[G4-B two-step list]
    G3 --> C[G4-C Auth persistence boundary]
    G3 --> D[G4-D terminal denyAll]
    A --> AB[main553e9fc / A+B integrated]
    B --> AB
    AB --> C7[C07 integrate and merge C / pending]
    C --> C7
    C --> C5[C05 accepted shared-test handoff]
    C5 --> D5[D05 scope fixture integration]
    D --> D5
    C7 --> D6[D06 same-source D+C+impacted A/B gates]
    D5 --> D6
    D6 --> D7[D07 Huy review / D merge last]
    D7 --> G5[Integrated G5 verification / freeze later]
```

| Provider→consumer | Component / signature | Expected / current behavior | Compatibility/readiness/blocker |
|---|---|---|---|
| Authplatform→HTTPsecurity | JwtDecoder.decode(String)→Jwt; converter→AuthenticatedUser/ROLE_* | Existing RS256/claimvalidation/role | Stable; matrix mockeddecoder notcrypto |
| sharedAPI→Cart/Ordercontroller | AuthenticatedUser(String,Role); CurrentUser.id(AuthenticatedUser)→long | @AuthenticationPrincipal→positive DB ID→service | Stable, actor/ownershipregression preserve |
| A→B/C/Dregression | CartRepository.findByUserIdForUpdate(Long); FoodRepository.findAllByIdForUpdate(Collection<Long>); OrderRepository.findByIdForUpdate(Long) | PESSIMISTIC_WRITE/hint0; Cart/Order→FoodASC; typed409 | Mainintegrated; no D edit; impactedgates later |
| Amutation→controllers | OrderService.create/cancel/confirm/updateStatus; Foodupdate/delete/reserveStocks/releaseStocks | Same transactions/rollback/invariants | A+B135recorded; nofinalDproof |
| Brepository→OrderService | primitive findPageIds + findWithItemsByIdIn + countMatching | Scoped stable page/items/count in readOnlytx | Staticfixcompatible, recordedB8pass, raw new headgap |
| Bservice→OrderController | OrderPage list(long,Role,OrderStatus,OrderType,int,int) | Signatureunchanged; D onlyHTTPpolicy | Stable, no D code change |
| Crepository→Authservices | AccountRepository methods + localexceptions |0 reversedep, outwardserviceexceptionpreservation | C implemented, not main |
| Cservices→AuthErrors/GlobalErrors | DuplicateAccountException/AccountPersistenceException |409ACCOUNT_CONFLICT/generic500,no-store,no leak | C/CDsnapshot pass, integratedpending |
| Ctests→D05 | Stablepersistencefixture + Dscopeblocks | JSON/globalerrorsreachable onlytestcontext | Preparedpatchworks8d4dc39; C05/C07pending |
| CArchitecture→D06 | repositoriesDoNotDependOnServices/topLevelPackagesAreFreeOfCycles |0 reverse/0 cycle,7 rules | Needintegratednew head runtime |
| Dsecurity→allcontrollers | existingchains + terminal denyAll | Same18 policy/unmatcheddenybeforecontroller | DirtyDlocalverified/not main |
| Dtests→review/CI |79 D cases +security/Auth/C+impactedA/B | Oneactual source/ownership/realreports | Finalgate/approvalmissing |

Layer direction controller→service→repository; sharedAPI consumed across config/platform/services/controllers. Main still known Authrepository→serviceexceptionreverse imports/onecycle targeted byC; Cisolatedcleanup/gates address it. D has no runtime dependency cycle withC: dependency is shared-test/integrationorder only.

Configuration inherited Java21/Boot 3.5.16, auth key-file/TTL/limiterbeans, existing testprofile/Testcontainers MySQL. D adds no property/key/schema/index/migration/data requirement. Dmatrix MVCmock; CAuth/A/B DB tests actualcontainers. Preserve config/schema/benchmarklocks. Runtimeenvironment current readiness not retested here.

## 13. Relevant Source Code and Method Signatures

Exact source excerpts, public/package bean signatures and D05 patch follow; ref-qualified paths refer Git objects; Dabsolute paths dirty worktree. No key/token/password values included. Dependency signatures are read-only integration context, not authorization to edit other owners.

### `src/main/java/org/example/config/SecurityConfiguration.java:19–49`

```java
    @Bean @Order(1) SecurityFilterChain publicAuth(HttpSecurity http,LoginRateLimiter limiter,ObjectMapper json) throws Exception {
        return http.securityMatcher("/api/auth/register","/api/auth/token")
          .csrf(csrf->csrf.disable()).sessionManagement(s->s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
          .authorizeHttpRequests(auth->auth.anyRequest().permitAll())
          .addFilterBefore(new LoginIpFilter(limiter,json),UsernamePasswordAuthenticationFilter.class).build();
    }
    @Bean @Order(2) SecurityFilterChain protectedApi(HttpSecurity http,ObjectMapper json) throws Exception {
        return http.csrf(csrf->csrf.disable()).sessionManagement(s->s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
          .authorizeHttpRequests(auth->auth.requestMatchers("/error", "/openapi.yaml","/swagger-ui.html","/swagger-ui/**", "/v3/api-docs/swagger-config", "/actuator/health", "/actuator/health/**").permitAll()
              .requestMatchers(HttpMethod.GET, "/api/foods", "/api/foods/**").permitAll()
              .requestMatchers(HttpMethod.POST, "/api/foods").hasRole("ADMIN")
              .requestMatchers(HttpMethod.PUT, "/api/foods/*").hasRole("ADMIN")
              .requestMatchers(HttpMethod.DELETE, "/api/foods/*").hasRole("ADMIN")
              .requestMatchers("/api/cart", "/api/cart/**").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.POST, "/api/orders").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.DELETE, "/api/orders/*").hasRole("CUSTOMER")
              .requestMatchers(HttpMethod.POST, "/api/orders/*/confirm").hasRole("EMPLOYEE")
              .requestMatchers(HttpMethod.PUT, "/api/orders/*/status").hasRole("EMPLOYEE")
              .requestMatchers(HttpMethod.GET, "/api/orders", "/api/orders/**").hasAnyRole("CUSTOMER", "EMPLOYEE")
              .anyRequest().authenticated())
          .oauth2ResourceServer(resource->resource.jwt(jwt->jwt.jwtAuthenticationConverter(token->{
              Role role=Role.valueOf(token.getClaimAsString("role"));
              return UsernamePasswordAuthenticationToken.authenticated(new AuthenticatedUser(token.getSubject(),role),"",
                  List.of(new SimpleGrantedAuthority("ROLE_"+role.name())));
          })).authenticationEntryPoint((r,s,e)->{
              s.setStatus(401);s.setContentType("application/json");s.setHeader("WWW-Authenticate","Bearer");s.setHeader("Cache-Control","no-store");
              json.writeValue(s.getOutputStream(),new ApiError(401,"UNAUTHENTICATED","Cần token hợp lệ.",r.getRequestURI()));
          }).accessDeniedHandler((r,s,e)->{
              s.setStatus(403);s.setContentType("application/json");s.setHeader("Cache-Control","no-store");
              json.writeValue(s.getOutputStream(),new ApiError(403,"FORBIDDEN","Không có quyền truy cập.",r.getRequestURI()));
          })).build();
```

Actual publicAuth matcher is path-only (not restricted POST as plan operation summary suggests); Cart matcher also any-method. Preserve existing semantics. Main terminal line38 authenticated, D dirty source changes only this to denyAll. PublicAuth/protectedApi package-private bean methods are not new public module ports.

### `src/main/java/org/example/repository/OrderRepository.java:24–56`

```java
public interface OrderRepository extends JpaRepository<Order, Long> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "0"))
    @Query("select o from Order o where o.id = :id")
    Optional<Order> findByIdForUpdate(Long id);

    // Null owner or type disables that filter.
    String FILTER = """
            from Order o
            where (:userId is null or o.userId = :userId)
              and (:type is null or o.orderType = :type)
              and o.status in :statuses
            """;

    @Query("select o " + FILTER + " order by o.createdAt desc, o.id desc")
    List<Order> search(Long userId, Collection<OrderStatus> statuses, OrderType type, Pageable pageable);

    @Query("select o.id " + FILTER + " order by o.createdAt desc, o.id desc")
    List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type, Pageable pageable);

    default List<Long> findPageIds(Long userId, Collection<OrderStatus> statuses, OrderType type,
                                   int page, int size) {
        return findPageIds(userId, statuses, type, PageRequest.of(page, size));
    }

    @Query("select distinct o from Order o left join fetch o.items where o.id in :ids")
    List<Order> findWithItemsByIdIn(Collection<Long> ids);

    @Query("select count(o) " + FILTER)
    long countMatching(Long userId, Collection<OrderStatus> statuses, OrderType type);

    default List<Order> findPage(Long userId, Collection<OrderStatus> statuses, OrderType type, int page, int size) {
        return search(userId, statuses, type, PageRequest.of(page, size));
```

### `src/main/java/org/example/service/OrderService.java:75–123`

```java
    @Transactional(readOnly = true)
    public OrderPage list(long userId, Role role, OrderStatus status, OrderType type, int page, int size) {
        // Check page bounds and prevent offset overflow.
        if (page < 0 || size < 1 || size > 100 || page > Integer.MAX_VALUE / size) {
            throw BusinessException.invalid("VALIDATION_ERROR", "page >= 0; size từ 1 đến 100.");
        }
        List<OrderStatus> statuses;
        if (status != null) statuses = List.of(status);
        else if (role == Role.EMPLOYEE) statuses = EMPLOYEE_QUEUE;
        else statuses = List.of(OrderStatus.values());
        // Customers only see their own orders.
        Long ownerId = role == Role.CUSTOMER ? userId : null;

        List<Long> pageIds = orders.findPageIds(ownerId, statuses, type, page, size);
        List<Order> fetched = pageIds.isEmpty()
                ? List.of()
                : orders.findWithItemsByIdIn(pageIds);
        List<OrderDto> content = assemblePageContent(pageIds, fetched);
        long total = orders.countMatching(ownerId, statuses, type);
        return new OrderPage(content, page, size, total);
    }

    private static List<OrderDto> assemblePageContent(List<Long> pageIds, List<Order> fetched) {
        Set<Long> expectedIds = new HashSet<>(pageIds);
        if (expectedIds.size() != pageIds.size()) {
            throw new IllegalStateException("Order list invariant violated: duplicate page IDs");
        }

        Map<Long, Order> byId = new HashMap<>();
        for (Order order : fetched) {
            Long orderId = order == null ? null : order.getId();
            if (!expectedIds.contains(orderId)) {
                throw new IllegalStateException("Order list invariant violated: unexpected fetched Order ID " + orderId);
            }
            if (byId.put(orderId, order) != null) {
                throw new IllegalStateException("Order list invariant violated: duplicate fetched Order ID " + orderId);
            }
        }

        Set<Long> missingIds = new HashSet<>(expectedIds);
        missingIds.removeAll(byId.keySet());
        if (!missingIds.isEmpty()) {
            throw new IllegalStateException("Order list invariant violated: missing fetched Order IDs " + missingIds);
        }

        return pageIds.stream()
                .map(byId::get)
                .map(OrderDto::fromEntity)
                .toList();
```

### Exact prepared D05 patch

`docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch` (test-only, no change applied in this task):

```diff
diff --git a/src/test/java/org/example/AuthIntegrationTest.java b/src/test/java/org/example/AuthIntegrationTest.java
index ef1714b..efea138 100644
--- a/src/test/java/org/example/AuthIntegrationTest.java
+++ b/src/test/java/org/example/AuthIntegrationTest.java
@@ -26,7 +26,7 @@ import static org.junit.jupiter.api.Assertions.*;
 import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
 
 @org.springframework.test.context.ActiveProfiles("test")
-@org.springframework.context.annotation.Import(AuthIntegrationTest.OtherModuleController.class)
+@org.springframework.context.annotation.Import({AuthIntegrationTest.OtherModuleController.class, AuthIntegrationTest.ScopeSecuritySetup.class})
 @SpringBootTest @AutoConfigureMockMvc(print=MockMvcPrint.NONE) @Testcontainers
 class AuthIntegrationTest {
     @Container static final MySQLContainer<?> MYSQL=new MySQLContainer<>("mysql:8.4")
@@ -138,6 +138,20 @@ class AuthIntegrationTest {
         assertEquals(401,http.perform(get("/api/cart").header("Authorization","Bearer broken")).andReturn().getResponse().getStatus());
     }
     @Autowired TokenIssuer tokens;
+    // Test-only policy for the JSON/global-error fixture; independent of D unlisted-route proof.
+    @org.springframework.boot.test.context.TestConfiguration(proxyBeanMethods = false)
+    static class ScopeSecuritySetup {
+        @org.springframework.context.annotation.Bean
+        @org.springframework.core.annotation.Order(0)
+        org.springframework.security.web.SecurityFilterChain scopeFixturePolicy(
+                org.springframework.security.config.annotation.web.builders.HttpSecurity http) throws Exception {
+            return http.securityMatcher("/scope-check/echo", "/scope-check/error")
+                    .csrf(csrf -> csrf.disable())
+                    .authorizeHttpRequests(auth -> auth.anyRequest().authenticated())
+                    .oauth2ResourceServer(server -> server.jwt(org.springframework.security.config.Customizer.withDefaults()))
+                    .build();
+        }
+    }
     @org.springframework.web.bind.annotation.RestController
     static class OtherModuleController {
         record Input(String value) {}
```

This adds only @Import and ScopeSecuritySetup, leaving C persistence/fixture methods intact. scopeFixturePolicy uses default JWT converter; sufficient for these fixture routes which do not consume AuthenticatedUser, but not proof of production converter contract. Boundary test imports SecurityConfiguration+UnlistedProbe and no ScopeSecuritySetup. Verify context discovery/isolation on final source, not just nested-class placement. Actual D-owned test name is strictJsonIsLimitedToAuthButErrorBodyIsShared (not stale plan name sharedJsonRulesAndGlobalErrorsApplyOutsideAuth); preserve echo200/generic500/trailingAuthJSON400 assertions.

### `/home/hoang/ByteMe-phase2-worktrees/g4-d/src/test/java/org/example/FailClosedAuthorizationTest.java:110–144`

```java
    @ParameterizedTest(name = "{0} caller={1}") @MethodSource("matrix")
    void approvedOperationsPreserveRolePolicy(Operation op, String role) throws Exception {
        int expected = op.roles.contains(role) ? op.success : role.equals("ANONYMOUS") ? 401 : 403;
        var response = http.perform(request(op.method, op.path, op.body, role)).andReturn().getResponse();
        int invocations = controllerCalls();
        record(op.id, role, op.method, op.path, expected, response.getStatus(), invocations, response.getHeader("Cache-Control"));
        assertEquals(expected, response.getStatus(), op.id + " " + role);
        assertEquals(expected < 400 ? 1 : 0, invocations, "actual production controller invocation count");
        if (expected >= 400) {
            denied(response, expected, op.path);
            verifyNoInteractions(foods, carts, orders, register, login);
        } else {
            assertEquals(1, mockingDetails(serviceFor(op.id)).getInvocations().size(), "delegate exactly once");
            if (op.id.equals("UC09")) verify(carts).getCart(4L);
            if (op.id.equals("UC13")) { verify(orders).create(eq(4L), any()); assertEquals("/api/orders/1001", response.getHeader("Location")); }
            if (op.id.equals("UC18")) verify(orders).list(role.equals("CUSTOMER") ? 4L : 2L, Role.valueOf(role), null, null, 0, 20);
        }
    }
    @ParameterizedTest @ValueSource(strings = {"ANONYMOUS", "CUSTOMER", "EMPLOYEE", "ADMIN"})
    void registeredUnlistedRouteMustNeverInvokeController(String role) throws Exception {
        assertTrue(mappings.getHandlerMethods().values().stream().anyMatch(h -> h.getBeanType() == UnlistedProbe.class), "route must be registered, not a 404");
        int expected = role.equals("ANONYMOUS") ? 401 : 403;
        var response = http.perform(request("GET", "/phase2-unlisted/probe", null, role)).andReturn().getResponse();
        record("D-UNLISTED", role, "GET", "/phase2-unlisted/probe", expected, response.getStatus(), probe.calls.get(), response.getHeader("Cache-Control"));
        assertAll(() -> assertEquals(expected, response.getStatus()), () -> assertEquals(0, probe.calls.get()),
                () -> denied(response, expected, "/phase2-unlisted/probe"));
        verifyNoInteractions(foods, carts, orders, register, login);
    }
    @ParameterizedTest @ValueSource(strings = {"/api/cart", "/phase2-unlisted/probe", "/api/foods"})
    void invalidBearerNeverReachesControllerInProtectedChain(String path) throws Exception {
        var response = http.perform(request("GET", path, null, "invalid")).andReturn().getResponse();
        record("D-INVALID", "INVALID", "GET", path, 401, response.getStatus(), controllerCalls() + probe.calls.get(), response.getHeader("Cache-Control"));
        denied(response, 401, path);
        assertEquals(0, controllerCalls() + probe.calls.get());
        verifyNoInteractions(foods, carts, orders, register, login);
```

### `/home/hoang/ByteMe-phase2-worktrees/g4-d/src/test/java/org/example/FailClosedAuthorizationTest.java:161–169`

```java
    private void denied(org.springframework.mock.web.MockHttpServletResponse response, int status, String path) throws Exception {
        assertEquals(status, response.getStatus());
        assertEquals("no-store", response.getHeader("Cache-Control"));
        if (status == 401) assertEquals("Bearer", response.getHeader("WWW-Authenticate"));
        var error = json.readTree(response.getContentAsString());
        assertEquals(status, error.path("status").asInt());
        assertEquals(status == 401 ? "UNAUTHENTICATED" : "FORBIDDEN", error.path("code").asText());
        assertEquals(path, error.path("path").asText());
    }
```

D 79 counters check actual controller invocations, verify no service interactions on deny, registered handler mapping, valid caller delegation. denied() checks status/code/path/no-store and401challenge; it does not assert every ApiError field/message. fixture payload/credential literals intentionally excluded.

### `src/main/java/org/example/common/CurrentUser.java` — exact method signatures (main)

```java
// L8
public static long id(AuthenticatedUser user);
```

### `src/main/java/org/example/controller/AuthController.java` — exact method signatures (main)

```java
// L22
public ResponseEntity<AccountRecord> register(@RequestBody RegisterRequest request);
// L28
public ResponseEntity<TokenResponse> login(@RequestBody LoginRequest request);
```

### `src/main/java/org/example/controller/FoodController.java` — exact method signatures (main)

```java
// L22
public ResponseEntity<List<FoodDto>> getFoods(@RequestParam(required = false) Long categoryId);
// L27
public ResponseEntity<FoodDto> getFoodById(@PathVariable Long id);
// L32
public ResponseEntity<List<FoodDto>> searchFoods(
@RequestParam String q,
@RequestParam(required = false) Long categoryId);
// L39
public ResponseEntity<FoodDto> createFood(@Valid @RequestBody FoodRequest request);
// L44
public ResponseEntity<FoodDto> updateFood(@PathVariable Long id, @Valid @RequestBody FoodRequest request);
// L49
public ResponseEntity<Void> deleteFood(@PathVariable Long id);
```

### `src/main/java/org/example/controller/CartController.java` — exact method signatures (main)

```java
// L23
public ResponseEntity<CartDto> getCart(@AuthenticationPrincipal AuthenticatedUser user);
// L29
public ResponseEntity<CartDto> addToCart(
@AuthenticationPrincipal AuthenticatedUser user,
@Valid @RequestBody AddToCartRequest request);
// L37
public ResponseEntity<CartDto> updateCartItem(
@AuthenticationPrincipal AuthenticatedUser user,
@PathVariable Long cartItemId,
@Valid @RequestBody UpdateCartItemRequest request);
// L46
public ResponseEntity<CartDto> removeCartItem(
@AuthenticationPrincipal AuthenticatedUser user,
@PathVariable Long cartItemId);
```

### `src/main/java/org/example/controller/OrderController.java` — exact method signatures (main)

```java
// L30
public ResponseEntity<OrderDto> create(@AuthenticationPrincipal AuthenticatedUser user,
@Valid @RequestBody CreateOrderRequest request);
// L40
public ResponseEntity<OrderPage> list(@AuthenticationPrincipal AuthenticatedUser user,
@RequestParam(required = false) OrderStatus status, @RequestParam(required = false) OrderType orderType,
@RequestParam(defaultValue = "0") int page, @RequestParam(defaultValue = "20") int size);
// L48
public ResponseEntity<OrderDto> get(@AuthenticationPrincipal AuthenticatedUser user, @PathVariable long orderId);
// L53
public ResponseEntity<OrderDto> cancel(@AuthenticationPrincipal AuthenticatedUser user, @PathVariable long orderId);
// L58
public ResponseEntity<OrderDto> confirm(@AuthenticationPrincipal AuthenticatedUser user, @PathVariable long orderId);
// L63
public ResponseEntity<OrderDto> updateStatus(@AuthenticationPrincipal AuthenticatedUser user,
@PathVariable long orderId, @Valid @RequestBody StatusRequest request);
```

### `src/main/java/org/example/service/CartService.java` — exact method signatures (main)

```java
// L29
public CartDto getCart(long userId);
// L36
public CartDto addToCart(long userId, AddToCartRequest request);
// L66
public CartDto updateCartItem(long userId, Long cartItemId, UpdateCartItemRequest request);
// L80
public CartDto removeCartItem(long userId, Long cartItemId);
// L94
public Map<Long, Integer> getItemsForCheckoutLocked(long userId);
// L102
public void clearCart(long userId);
```

### `src/main/java/org/example/service/FoodService.java` — exact method signatures (main)

```java
// L31
public List<FoodDto> getActiveFoods(Long categoryId);
// L37
public FoodDto getFoodById(Long id);
// L46
public List<FoodDto> searchFoods(String keyword, Long categoryId);
// L57
public FoodDto createFood(FoodRequest request);
// L78
public FoodDto updateFood(Long id, FoodRequest request);
// L98
public void deleteFood(Long id);
// L104
public FoodDto getAvailableFood(long id);
// L111
public Map<Long, FoodDto> findByIds(Collection<Long> ids);
// L119
public FoodDto reserveStock(long id, int quantity);
// L124
public void releaseStock(long id, int quantity);
// L129
public Map<Long, FoodDto> reserveStocks(Map<Long, Integer> quantities);
// L147
public void releaseStocks(Map<Long, Integer> quantities);
```

### `src/main/java/org/example/service/OrderService.java` — exact method signatures (main)

```java
// L38
public OrderDto create(long customerId, CreateOrderRequest request);
// L76
public OrderPage list(long userId, Role role, OrderStatus status, OrderType type, int page, int size);
// L127
public OrderDto get(long userId, Role role, long orderId);
// L134
public OrderDto cancel(long customerId, long orderId);
// L143
public OrderDto confirm(long employeeId, long orderId);
// L148
public OrderDto updateStatus(long employeeId, long orderId, OrderStatus next);
```

### `src/main/java/org/example/repository/CartRepository.java` — exact method signatures (main)

```java
// L25
default void saveChanges(Cart cart);
```

### `src/main/java/org/example/platform/config/AdapterConfiguration.java` — exact method signatures (main)

```java
// L22
@Bean RSAKey rsaKey(@Value("$;
// L32
@Bean TokenIssuer tokenIssuer(RSAKey key,Clock clock,@Value("$;
// L35
@Bean JwtDecoder jwtDecoder(RSAKey key,Clock clock) throws Exception;
// L50
@Bean LoginRateLimiter loginRateLimiter(Clock clock,@Value("$;
```

### `src/main/java/org/example/platform/security/LocalRsaTokenIssuer.java` — exact method signatures (main)

```java
// L29
@Override public AccessToken issue(AuthenticatedUser user);
```

### `src/main/java/org/example/platform/security/LoginIpFilter.java` — exact method signatures (main)

```java
// L11
@Override protected boolean shouldNotFilter(HttpServletRequest r);
// L14
@Override protected void doFilterInternal(HttpServletRequest r,HttpServletResponse s,FilterChain chain) throws ServletException,IOException;
```

### `src/main/java/org/example/platform/security/LoginRateLimiter.java` — exact method signatures (main)

```java
// L18
public void email(String email);
// L19
public void ip(String ip);
```

`src/main/java/org/example/repository/CartRepository.java` locking contract:

```java
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "0"))
    Optional<Cart> findByUserIdForUpdate(Long userId);
```

`src/main/java/org/example/repository/FoodRepository.java` locking contract:

```java
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @QueryHints(@QueryHint(name = "jakarta.persistence.lock.timeout", value = "0"))
    @Query("select f from Food f where f.id in :ids order by f.id asc")
    List<Food> findAllByIdForUpdate(Collection<Long> ids);
```

### `8d4dc39:src/main/java/org/example/service/RegisterService.java` — exact exception integration method

```java
public AccountRecord register(RegisterCommand command) {
        String name = AuthValidation.text(command.fullName(), "fullName", 150);
        String email = AuthValidation.email(command.email());
        String phone = AuthValidation.phone(command.phone());
        AuthValidation.password(command.password(), "password", 8);
        AuthValidation.password(command.confirmPassword(), "confirmPassword", 8);
        if (!Objects.equals(command.password(), command.confirmPassword()))
            throw new AuthFailure("PASSWORD_MISMATCH", "Mật khẩu xác nhận không khớp.", List.of(new ApiError.FieldError("confirmPassword", "Phải trùng password.")));
        boolean duplicate;
        try {
            duplicate = repository.existsByEmailOrPhone(email, phone);
        } catch (DuplicateAccountRecordException e) {
            throw duplicateAccount(e);
        } catch (AccountRepositoryException e) {
            throw new AccountPersistenceException(e);
        }
        if (duplicate) throw new DuplicateAccountException();

        var input = new NewCustomer(name, email, phone, passwords.hash(command.password()));
        AccountRecord result;
        try {
            result = repository.createCustomer(input);
        } catch (DuplicateAccountRecordException e) {
            throw duplicateAccount(e);
        } catch (AccountRepositoryException e) {
            throw new AccountPersistenceException(e);
        }
        if (result.role() != Role.CUSTOMER || result.status() != AccountStatus.ACTIVE)
            throw new AccountPersistenceException(new IllegalStateException("Repository vi phạm createCustomer"));
        return result;
    }

    private static DuplicateAccountException duplicateAccount(DuplicateAccountRecordException cause) {
        var failure = new DuplicateAccountException();
        failure.initCause(cause);
        return failure;
    }
}
```

### `8d4dc39:src/main/java/org/example/service/LoginService.java` — exact exception integration method

```java
public LoginResult login(LoginCommand command) {
        String email = AuthValidation.email(command.email());
        AuthValidation.password(command.password(), "password", 1);
        Optional<AccountCredential> found;
        try {
            found = repository.findCredentialByEmail(email);
        } catch (AccountRepositoryException e) {
            throw new AccountPersistenceException(e);
        }
        boolean matched = passwords.matches(command.password(), found.map(AccountCredential::passwordHash).orElse(dummyHash));
        if (found.isEmpty() || !matched) throw new AuthFailure("INVALID_CREDENTIALS", "Email hoặc mật khẩu không chính xác.");
        AccountRecord user = found.get().account();
        if (user.status() != AccountStatus.ACTIVE) throw new AuthFailure("ACCOUNT_NOT_ACTIVE", "Tài khoản không hoạt động.");
        try {
            AuthValidation.text(user.fullName(), "fullName", 150);
            AuthValidation.email(user.email());
            AuthValidation.phone(user.phone());
        } catch (AuthFailure e) {
            throw new AccountPersistenceException(e);
        }
        return new LoginResult(tokens.issue(new AuthenticatedUser(user.id(), user.role())), user);
    }
}
```

## 14. Test Inventory

**Không chạy tests trong nhiệm vụ này.** Existing results below are archived or recorded, by exact source/date. Counts cannot be combined across sources to claim integratedPASS. Dmatrix uses mockeddecoder/services, not DB/crypto/ownershipproof. No dedicated integrated A+B+C+D testartifact observed; combinedgate means relevant suites on sameintegrated source.

### 14.1. Evidence ledger / exact dates and source identity

| Evidence | Date/source | Observed or recorded result / limitation |
|---|---|---|
| `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-B-counts.json` and `PF17-B-surefire/` |01/12; eaf2597 |26 tests: Arch 5/1failure, service 13pass, query 8pass; historical B-R01 runtime failure |
| `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF21-B01-counts.json` |01/12;5323603 |8 invocations/3 expected RED sizes5/20/50; size1budget couldpass, not AFTER |
| `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF21-C01-counts.json` |01/12;be286ed |7 rules/2 expected RED reverse dependency/cycle |
| `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-counts.json` and `PF17-C-surefire/` |01/12;8d4dc39 |39selectedPASS:Arch 7,AuthIntegration8,AuthWeb10,repo6+2,mapping6; not A+B+C |
| `docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json` and `D01-01-targeted-surefire/` |01/12;b10fbe6+testpatch |79/3 expected RED valid-roleunlisted; original BEFORE preserved |
| `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json` and `A08-full-regression-surefire/` |01/12;Apatch subsequentlypublishedf81378c |164PASS includingA61concurrency; not D/B/C combined |
| `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md` |Executed02/12,3398fb1recordsce68896 |**Recorded**target135/full175,Arch 5/query 8, sizes1/5/20/50application 3/captured 3/collection fetch 0. Raw175exactnew headpackage notfound among inspectedrelevantartifacts; not rerun here |

`docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json`: UTC 2026-12-01T10:36:24.777760+00:00 → 2026-12-01T10:37:05.280786+00:00; base `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; patch SHA256 `b13ed478591705f96f39b1f6c3fd81ee316547f923642c34b3e15217585f2c2a`; tests=111, failures=0, errors=0, skips=0; exit=0; official_acceptance=REVIEW_DEFERRED. Raw XML directory `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization-surefire/`.

`docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-CD-compatibility.json`: UTC 2026-12-01T10:38:11.528194+00:00 → 2026-12-01T10:39:33.265411+00:00; base `8d4dc396650f660e146fa557a70c9606e6368292`; patch SHA256 `468c8588eb6ba805a65217a590a5d3a0c5e5af879920f730d784bef8ca9f33bb`; tests=104, failures=0, errors=0, skips=0; exit=0; official_acceptance=REVIEW_DEFERRED. Raw XML directory `docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-CD-compatibility-surefire/`.

`docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`: UTC 2026-12-01T10:45:01.651771+00:00 → 2026-12-01T10:47:16.253366+00:00; base `8d4dc396650f660e146fa557a70c9606e6368292`; patch SHA256 `468c8588eb6ba805a65217a590a5d3a0c5e5af879920f730d784bef8ca9f33bb`; tests=187, failures=0, errors=0, skips=0; exit=0; official_acceptance=REVIEW_DEFERRED. Raw XML directory `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/`.

`docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-standalone-full.json`: UTC 2026-12-01T10:48:21.284828+00:00 → 2026-12-01T10:50:18.060501+00:00; base `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`; patch SHA256 `b13ed478591705f96f39b1f6c3fd81ee316547f923642c34b3e15217585f2c2a`; tests=169, failures=1, errors=0, skips=0; exit=1; official_acceptance=REVIEW_DEFERRED. Raw XML directory `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-standalone-full-surefire/`.

D02-D04 actual patch SHA256 matches recorded b13ed4…; CDcompat/full actualpatch SHA both468c85… matchmetadata. CurrentDsource SHA256 SecurityConfiguration=`20c7e7c009af5ce9e0896ca853a994f50b10200b8a5811b8c2788ee997bac85a`; FailClosedAuthorizationTest=`851c0462c9b2fe4d1f918577f6bd69d5e653c5494b1343c105fdf620a5a1440f`. Content identities are analysis observations, not new test results.

Root `target/surefire-reports` currently sums164 (OrderServiceTest10, noOrderQueryCountIntegrationTest, Arch 5), XML roots have no timestamp. It is stale versus currentA+B175 narrative, cannot prove new headPASS. Do not `mvn clean`: target contains historical evidence/worktree. Source+complete dirty patch/runmetadata/raw XML outrank prose or filename/mtime.

### 14.2. Test classes/methods/requirement/result inventory

Methods below parsed from source; @ParameterizedTest/@RepeatedTest creates more invocations than methods. Defaultsource main; CexplicitGitref, Ddirtyabsolutepath. No test fixture payload/secret literals reproduced.

**`/home/hoang/ByteMe-phase2-worktrees/g4-d/src/test/java/org/example/FailClosedAuthorizationTest.java` — FailClosedAuthorizationTest**

- Covered requirement/tasks: QAS-D1/D2/D3; D01…04/06. Expected behavior: 72 role rows+4registered boundary+3invalid bearer; actual chains/counters.
- Test methods: `approvedOperationsPreserveRolePolicy` (L110), `registeredUnlistedRouteMustNeverInvokeController` (L128), `invalidBearerNeverReachesControllerInProtectedChain` (L138).
- Latest relevant available result: tests=79, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization-surefire/TEST-org.example.FailClosedAuthorizationTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/FoodCartSecurityTest.java` — FoodCartSecurityTest**

- Covered requirement/tasks: QAS-D2/D3; D06. Expected behavior: Public Food/ADMIN writes/CUSTOMER cart/actor/validation/shared errors.
- Test methods: `publicMenuWorksWithoutTokenButFoodWritesRequireAuthentication` (L51), `onlyAdminCanWriteFoods` (L61), `cartUsesJwtOwnerAndIgnoresSpoofedOwnerHeader` (L77), `onlyCustomersCanUseAnyCartEndpoint` (L84), `invalidQuantitiesAndFoodIdsNeverReachCartService` (L99), `foodInputBeyondColumnLimitsIs400AndNeverReachesService` (L108), `invalidPriceStockOrStatusIs400AndNeverReachesService` (L128), `uniqueViolationIs409Conflict` (L144), `foodAndCartErrorsUseTheSharedErrorBody` (L152).
- Latest relevant available result: tests=9, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization-surefire/TEST-org.example.FoodCartSecurityTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderWebTest.java` — OrderWebTest**

- Covered requirement/tasks: QAS-D2/D3; A/BAPIpreservation. Expected behavior: Wrongroles/anonymous/ID/Location/list/status/shared409.
- Test methods: `unauthenticatedAndWrongRolesNeverReachService` (L57), `subjectThatIsNotADatabaseIdIsForbidden` (L73), `creationReturnsLocationAndServerCalculatedSnapshot` (L79), `listAndDetailReturnPageAndSnapshot` (L94), `allThreeStatusEndpointsCallTheCorrectUseCase` (L113), `businessFailuresHaveExplicitJsonStatus` (L130), `lockConflictsAre409RetryableInsteadOf500` (L155), `numericEnumsAre400AndNeverReachService` (L168), `malformedBodiesIdsAndEnumsAre400` (L186), `missingOrTooLongFieldsAre400WithFieldErrors` (L203).
- Latest relevant available result: tests=10, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization-surefire/TEST-org.example.OrderWebTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/AuthIntegrationTest.java` — AuthIntegrationTest**

- Covered requirement/tasks: C05; QAS-D3; D05/06. Expected behavior: Real MySQL/Auth, duplicate/race, public bearer, strict JSONoutside Auth/global500.
- Test methods: `registerThenLoginAgainstRealMysql` (L54), `seedRolesAndAccountStatuses` (L68), `validationDoesNotCreatePrivilegedOrMalformedAccounts` (L83), `duplicateEmailAndPhoneAre409` (L96), `databaseUniqueProtectsConcurrentInserts` (L107), `loginEmailQuotaAndPublicBearerBehaviour` (L128), `protectedUnknownRouteRejectsInvalidJwt` (L136), `strictJsonIsLimitedToAuthButErrorBodyIsShared` (L149).
- Latest relevant available result: tests=8, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.AuthIntegrationTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Main/D standaloneold base has8 methods and1knownscope fixture failure; CD8pass includes narrowDpolicy. Main does not yet include C assertions. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/AuthWebAndServiceTest.java` — AuthWebAndServiceTest**

- Covered requirement/tasks: C05; D06. Expected behavior: Registration/login/validation +409duplicate/500generic no-leak/no-store.
- Test methods: `registerServiceSuccess` (L64), `registerServicePasswordMismatch` (L76), `registerServiceDuplicateAccount` (L84), `webDuplicateAccountKeepsConflictContractWithoutLeakingDatabaseCause` (L92), `webPersistenceFailureKeepsGenericContractWithoutLeakingDatabaseCause` (L114), `loginServiceSuccess` (L134), `loginServiceInvalidCredentials` (L146), `loginServiceAccountLocked` (L158), `webRegisterEndpoint` (L170), `webLoginEndpoint` (L192).
- Latest relevant available result: tests=10, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.AuthWebAndServiceTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Mainold8cases; C10 cases; no currentA+B+C+Dresult. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/ArchitectureTest.java` — ArchitectureTest**

- Covered requirement/tasks: P1-05/ADR003; D06. Expected behavior: Full production import, DBban/controller/repo direction,0 reverse/0 cycle.
- Test methods: `businessLayerDoesNotUseWebFrameworkOrDatabaseLibraries` (L18), `businessLayerDoesNotCallJpaSpecificRepositoryMethods` (L28), `controllersGoThroughServices` (L37), `repositoriesDoNotDependOnControllers` (L44), `repositoriesDoNotDependOnServices` (L51), `topLevelPackagesAreFreeOfCycles` (L58), `servicesDoNotDependOnControllers` (L65).
- Latest relevant available result: tests=7, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.ArchitectureTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Main only5 rules; B08 recorded5pass does not prove C added 2 rules. HistoricalBactual5/1failure on eaf2597; CBEFORE7/2RED. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/repository/RepositoryExceptionTest.java` — RepositoryExceptionTest**

- Covered requirement/tasks: C02/C06; D06. Expected behavior: Uncheckedlocaltypes/cause.
- Test methods: `accountRepositoryExceptionPreservesCause` (L9), `duplicateAccountRecordExceptionPreservesCauseAndRepositoryContract` (L17).
- Latest relevant available result: tests=2, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.repository.RepositoryExceptionTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Class exists on Cbranch, absent main; snapshot only. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/repository/MySqlAccountRepositoryTest.java` — MySqlAccountRepositoryTest**

- Covered requirement/tasks: C03/C05; D06. Expected behavior: Vendor1062email/phone duplicate/generalerror/entitymapping/cause.
- Test methods: `existsFailureUsesRepositoryExceptionAndPreservesCause` (L33), `credentialLookupFailureUsesRepositoryExceptionAndPreservesCause` (L44), `createCustomerDetectsMySqlDuplicateAndPreservesCause` (L55), `createCustomerOtherFailureUsesGeneralRepositoryException` (L68), `createCustomerKeepsEntityAndResultMapping` (L81).
- Latest relevant available result: tests=6, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.repository.MySqlAccountRepositoryTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Class exists on Cbranch, absent main; snapshot only. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`8d4dc39:src/test/java/org/example/service/AuthServiceExceptionMappingTest.java` — AuthServiceExceptionMappingTest**

- Covered requirement/tasks: C04/C05; D06. Expected behavior: Precheck/create/lookupmapping, nohashfailurecatch.
- Test methods: `registerMapsDuplicateRepositorySignalToExistingServiceException` (L33), `registerKeepsPrecheckDuplicateBehavior` (L46), `registerMapsExistsFailureToPersistenceException` (L57), `registerMapsCreateFailureToPersistenceException` (L68), `loginMapsLookupFailureToPersistenceException` (L80), `registerDoesNotMapPasswordHasherFailure` (L92).
- Latest relevant available result: tests=6, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.service.AuthServiceExceptionMappingTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Class exists on Cbranch, absent main; snapshot only. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderQueryCountIntegrationTest.java` — OrderQueryCountIntegrationTest**

- Covered requirement/tasks: B01…06; D06impactedB. Expected behavior: No implicit count, distinctleft fetch 0/multiitems, stableowner/filter/page/DTO,1/5/20/50budget.
- Test methods: `pageIdQueryAppliesScopeFiltersStableOrderAndNoImplicitCount` (L99), `bulkFetchReturnsDistinctRootsIncludingZeroItemOrderWithoutLazySelects` (L124), `listContractPreservesScopedFiltersStablePagesAndTotals` (L152), `listContractPreservesZeroAndMultiItemOrderDtos` (L206), `orderListMustUseAtMostFourSelects` (L247).
- Latest relevant available result: Recorded8/8; independentraw new headNOT_VERIFIED. Evidence/date: `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`, A+B targeted/full sections, executed02/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderServiceTest.java` — OrderServiceTest**

- Covered requirement/tasks: B04/05; A06; D06. Expected behavior: Scope/reorder/missingduplicate invariants/mutationvalidation.
- Test methods: `checkoutUsesServerPricesInCartOrderAndClearsCartLast` (L71), `missingCartIsEmptyCartAndDoesNotTouchFoodsOrOrders` (L102), `appliesOrderTypeRulesBeforeCallingCart` (L109), `deliveryKeepsTrimmedRecipientAndBlankNoteBecomesNull` (L124), `emptyCartOrFoodFailureNeverSavesOrClears` (L137), `customerListIsAlwaysScopedAndEmployeeDefaultsToActiveOrders` (L151), `listRestoresPageIdOrderBeforeMappingAndCounting` (L178), `emptyPageSkipsBulkFetchButStillCounts` (L194), `listRejectsMissingUnexpectedAndDuplicateFetchedOrders` (L206), `ownershipIsCheckedBeforeAnyMutation` (L229), `everyStatusTransitionMatchesServingTypeAndConfirmationMetadata` (L249), `confirmIsPendingToConfirmedOnly` (L282), `customerCanOnlyCancelPendingAndStockIsRestoredOnceInSortedBatch` (L291).
- Latest relevant available result: Recorded13/13; independentraw new headNOT_VERIFIED. Evidence/date: `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`, A+B targeted/full sections, executed02/12. RootstaleXML 10 cases notcurrent B 13; current list methods use primitivewrapper mocks. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderIntegrationTest.java` — OrderIntegrationTest**

- Covered requirement/tasks: A/BAPI/transaction; QAS-D2. Expected behavior: MySQLowner/list/filter/details/lifecycle.
- Test methods: `checkoutPersistsSnapshotsUpdatesStockAndClearsCart` (L72), `timestampsAreStoredAsUtcWallClock` (L92), `cartClearFailureRollsBackHeaderItemsStockAndCart` (L104), `unavailableOrMissingFoodRollsBackEarlierReservations` (L118), `customerScopeEmployeeFiltersAndBothServingFlowsUseRealMysql` (L131), `employeeCancellationKeepsConfirmationAndRollsBackIfSavingFails` (L164), `cancellationRestoresStockOfFoodThatStoppedSelling` (L181), `missingOrEmptyCartsDoNotCreateOrders` (L189), `userWithoutCartSeesEmptyCartAndReadsDoNotInsertRows` (L198), `cartCrudFeedsDeliveryCheckoutAndProtectsOtherOwners` (L215), `cartShowsFoodThatStoppedSellingButCannotAddIt` (L237), `cartTimestampsComeFromMysql` (L246), `quantityOverflowDoesNotChangeCart` (L262), `cartWriteAndCheckoutRollBackTogether` (L269).
- Latest relevant available result: Recorded14/14; independentraw new headNOT_VERIFIED. Evidence/date: `docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`, A+B targeted/full sections, executed02/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderConcurrencyIntegrationTest.java` — OrderConcurrencyIntegrationTest**

- Covered requirement/tasks: A01/A08; D06impactedA. Expected behavior: C1/C2/C4 overlap/rollback/real409/reversedFood/cancel/45rounds.
- Test methods: `c1DistinctCartsCannotCommitMoreUnitsThanInitialStock` (L157), `c2SameCartCommitsAtMostOnceWithoutServerError` (L187), `c4AdminAbsoluteAssignmentAndCheckoutHaveSerializableOutcome` (L210), `laterFoodRejectionRollsBackEarlierReservation` (L241), `clearFailureAfterOrderSaveRollsBackAllDatabaseEffects` (L259), `holderContenderSkeletonUsesIndependentConnectionsAndBoundedRelease` (L276), `observerKeepsOriginalProxiesAndDelegatesReadExactlyOnce` (L318), `reversedMultiFoodCartsHaveConsistentStockAndNoDeadlock` (L341), `concurrentCancellationReleasesStockAtMostOnce` (L399).
- Latest relevant available result: tests=61, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.OrderConcurrencyIntegrationTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/RepositoryNowaitIntegrationTest.java` — RepositoryNowaitIntegrationTest**

- Covered requirement/tasks: A02/A03; D06impactedA. Expected behavior: Realrepo hint0, independentconnections/rollback/HTTP409testgateway.
- Test methods: `lockingQueriesReturnAscendingDistinctFoodsAndMissingOptionals` (L59), `actualRepositoriesFailFastRollbackAndMapTo409` (L85).
- Latest relevant available result: tests=4, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.RepositoryNowaitIntegrationTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/FoodBatchStockTest.java` — FoodBatchStockTest**

- Covered requirement/tasks: A05/A08; D06impactedA. Expected behavior: Sortedlocks/validatebeforemutate/inactiverelease/overflow.
- Test methods: `laterRowFailureDoesNotMutateEarlierManagedRow` (L22), `reserveLocksSortedIdsOnceAndReturnsImmutableSnapshots` (L31), `releasePermitsInactiveButOverflowDoesNotPartiallyMutate` (L38), `invalidQuantityRejectedBeforeDatabaseAccessAndEmptyBatchIsNoop` (L45).
- Latest relevant available result: tests=6, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.FoodBatchStockTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/OrderMutationBatchTest.java` — OrderMutationBatchTest**

- Covered requirement/tasks: A06/A08; D06impactedA. Expected behavior: OrderbeforeFood/groupedrelease/rollback/state/overflow.
- Test methods: `cancellationAggregatesRepeatedFoodAndLocksOrderBeforeOneRelease` (L23), `releaseFailureLeavesStatusAndCancellationTimestampUnchanged` (L28), `quantityAggregationOverflowRejectsBeforeFoodMutation` (L32).
- Latest relevant available result: tests=3, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.OrderMutationBatchTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/FoodServiceTest.java` — FoodServiceTest**

- Covered requirement/tasks: A05/A06; D06regression. Expected behavior: Stock/admin/mutation/availability semantics.
- Test methods: `updateWithoutStockOrStatusKeepsCurrentValues` (L42), `updateChecksFoodCategoryAndNameOfOtherFoods` (L55), `deleteOnlyStopsSelling` (L65), `createUsesDefaultsAndChecksNameAcrossWholeMenu` (L73), `missingCategoryOrFoodIsNotFound` (L87), `searchEscapesLikeWildcardsAndRejectsBadKeywords` (L96), `cartCanOnlyAddExistingActiveFood` (L104), `findByIdsReturnsDisplayInfoKeyedById` (L112), `reserveStockChecksAndDecrements` (L119), `checkoutErrorsNameTheFood` (L134), `releaseStockRestoresEvenForInactiveFood` (L143).
- Latest relevant available result: tests=11, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression-surefire/TEST-org.example.FoodServiceTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/A08-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/AdaptersTest.java` — AdaptersTest**

- Covered requirement/tasks: Existing Auth; D06. Expected behavior: HashUTF8 limits, signedJWTidentity/expiry/decodingnegative samples.
- Test methods: `bcryptRoundTripAndUtf8Limit` (L20), `signedTokenContainsServerIdentityAndExpiresExactly` (L28).
- Latest relevant available result: tests=2, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.AdaptersTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/LoginIpFilterTest.java` — LoginIpFilterTest**

- Covered requirement/tasks: Existing Auth limiter; QAS-D3. Expected behavior: Correctquota route/method/rejection.
- Test methods: `countsMalformedBodiesBeforeControllerAndDoesNotTrustForwardedIp` (L14).
- Latest relevant available result: tests=1, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.LoginIpFilterTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

**`src/test/java/org/example/RateLimiterTest.java` — RateLimiterTest**

- Covered requirement/tasks: Existing Auth limiter; D06. Expected behavior: Window/email/IP/cap behavior.
- Test methods: `fixedWindowAndIndependentBuckets` (L13), `concurrentRequestsCannotOverrunQuota` (L21).
- Latest relevant available result: tests=2, failures=0, errors=0, skipped=0. Evidence/date: `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.RateLimiterTest.xml` and `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json`, UTC01/12. Verification limitation: old/snapshot or recordedsource stated; no new run in this task.

`src/test/java/org/example/TestAuthKeys.java` is a temporaryRSA fixture, not a permission provider/result; do not copy/outputkeys. DatabaseDesignTests remains inherited schema regression; D creates no DBdesign test/change. No separate integratedA+B+C+Dclass/evidence found; execute existing relevant suites together on actual integrated source.

### 14.3. Missing/remaining test and verification work

- D 79 mockeddecoder proves filter role/fallback and representative errors, not cryptography/DB/BOLA. Existing AuthIntegrationTest/AdaptersTest and business owner tests must pass on finalsource.
- TEST_SPEC asks docs/health, Auth-vs-Food invalid bearer, wrong-method/precedence and body contract representative coverage. D 79 includes invalid Food bearer but has no dedicated infrastructure/wrong-method method; AuthIntegrationTest already covers publicAuth bearer. Map combinedcoverage before adding tests. This is a coverage gap to assess, not observed production failure. denied() asserts status/code/path/no-store/401challenge, not every field/message/no-new-fields.
- D05 test-only chain isolation and JSON200/generic500 preserved, C-owned blocks unchanged; separate boundary context still actual production chains and registered route outside all wildcards. No changeexpected200/500→403 to conceal regression.
- AfterHuy fix: Arch/list/query scopes/page/empty/zero/multi/ties/owner/sizes1/5/20/50 on actualnew head. AfterC: added2Archrules + repo/service/Auth race/no-leak + impactedAlocks/mutation/API/Bquery. RawSQL/statistics needed for no N+1; page size alone insufficient.
- CD187 not finalD06. D07 requires D06+C07. Full officialG5 afterfourmerges; do not label targetedDgate G5PASS.

### 14.4. Exact future test commands — NOT EXECUTED

Select intendedready worktree/base explicitly. pom requires Java 21; ledger task JDK path below must be checked at execution time. Docker/Testcontainers needed forMySQL suites. No Maven clean: target contains evidence/worktree. No skipTests/exclusions/failIfNoSpecifiedTests=false/rerun-until-green.

```bash
TASK_JDK=/home/hoang/ByteMe-phase2/target/hardening-20261201T061747Z/jdk21
# Fixed B / A+B re-review:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=ArchitectureTest,OrderServiceTest,OrderQueryCountIntegrationTest' test
# D matrix and boundary, D file must exist:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress -Dtest=FailClosedAuthorizationTest test
# D+C Auth/security, C test classes must exist on ready C-integrated source:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=FailClosedAuthorizationTest,FoodCartSecurityTest,OrderWebTest,AuthWebAndServiceTest,AuthIntegrationTest,ArchitectureTest,org.example.repository.RepositoryExceptionTest,org.example.repository.MySqlAccountRepositoryTest,org.example.service.AuthServiceExceptionMappingTest,AdaptersTest,LoginIpFilterTest,RateLimiterTest' test
# Impacted A+B gate on integrated D candidate:
env JAVA_HOME="$TASK_JDK" PATH="$TASK_JDK/bin:$PATH" ./mvnw --batch-mode --no-transfer-progress '-Dtest=ArchitectureTest,RepositoryNowaitIntegrationTest,OrderConcurrencyIntegrationTest,FoodBatchStockTest,OrderMutationBatchTest,FoodServiceTest,OrderServiceTest,OrderIntegrationTest,OrderWebTest,OrderQueryCountIntegrationTest' test
```

Evidence-gradeD invocation additionally uses populated real properties `-Dbyteme.evidence.dir=<unique-run-dir> -Dbyteme.source.sha=<actual-head-or-base> -Dbyteme.patch.sha256=<complete-dirty-patch-sha256>`; placeholders not literal commands/evidence. Archive UTC/exit/JVM/source+tracked/untrackedpatchidentity, raw XML/cases without authorization headers/payload secrets. Copyreports uniquely between runs to avoid Surefire overwrites.

`./mvnw --batch-mode --no-transfer-progress verify` is broad A+Brecordedgate and appropriate for full integrated G5 whenrequired; D acceptance needs targeted/combined/impacted gates, no unsolicited repeated broad tests. Host Java/Docker current readiness not revalidated in analysis.


## 15. Acceptance Criteria

| Criterion/source | Existing proof | Current acceptance conclusion |
|---|---|---|
| QAS-D1/ADR004/plan D§7 terminal deny,3 roles 403/anonymous 401/counter 0 | Ddirty source/D 79 archived; mainold fallback | LOCAL_VERIFIEDonD; NOT_IMPLEMENTEDmain; official TODO |
| QAS-D2 18×4 same policy/positive call | D 72 matrix/controller spies +existingsecurity | LOCAL_VERIFIEDold base; final integratedNOT_VERIFIED |
| QAS-D3 ApiError/headers/publicnuances | deniedhelper,invalid3,Auth/Food/Orderregression | Representativeold snapshot; exhaustivebody/infra/precedencecoverageauditpending |
| D05JSON/globalerrors and C persistenceownership | Preparedpatch/CD104/full187; standalone fixturefails | Patchlocalverified, featureintegrationBLOCKED_EXTERNAL |
| D06 security/Auth/CArch+impactedA/B same base | C39,CD187,A+B135/full175 distinctsources | NoA+B+C+Dgate; BLOCKED_INTEGRATION |
| Narrowdiff/no endpoint/schema/configchange | Dfeatureone-line fallback+newtest,D05scoped patch | Staticappropriate; inspectagainfuture integrated diff |
| D07/roadmapM3-D C mergedbeforeD/review/merge/SHA | C not merged,Duncommitted | BLOCKED_EXTERNAL/REVIEW; notOFFICIALLY_ACCEPTED |

DoD includes real review/publishing conditions; localtests/PRdraft cannot create approval. A09/B07/B08 currentDONE records acknowledged exactly, not generalized to everyG4task or used to waive C/Dgate.

## 16. Pending Decisions

Source: `docs/huyhoang/06_OPEN_DECISION_REGISTER.md`, ODtable/provisionalupdates; canonicalADR/workflow alreadyaccepted. No decision approved by report.

| ID | Problem/requirement/currentstate | Options/recommendation | Blockingtasks/approver/evidence |
|---|---|---|---|
| OD01 | ADR001no numericthreshold; provisionalcontender<1000ms/holder>3000ms HUMAN_APPROVAL_PENDING. A mergeexception doesn't explicitlyapprove numericbudget | Proposedtarget vs justifiedalternative; retainprovisionalmeasurement untilactual decision, no inventedSLO | A03acceptance/reconciliation, notnewdirectD01…04gate. Hoàngproposes/Huy reviewer/authorityifADRchange. Register+A03correctionJSON+PR6 decision |
| A03proofscope/OD02interpretation | Test-onlyactualrepo/transactional gateway vs productionHTTPproof; laterA08realroutesexist, explicitindividualscopeacceptanceNOT_VERIFIED | PlanstagedA03proof+laterA06/A08, or requestedadditionalproofwithdependencyimpactreview; nonative/globaltimeoutbypass | Huy reviewer, A03acceptancerecord; don'trepeatAimplementation or inventDpermissiondependency |
| OD03 | Test-onlyobserver/proxypreservation LOCAL_RUNTIME_FEASIBLE, lateractualoverlapproof; initialfailurepreserved | Existingtest-onlyapproach; noproductionhookwithoutreview | A01/A08review, notmissingDcomponent. Ledger/A08reports |
| OD04/B-R01 | RegisteroldOWNER_ACTION_REQUIRED/eaf2597; ce68896implementswrapper | Ownerrecommendedfiximplemented; proposeclosureafterappropriatenew headevidencereview; noruleweakening/fullportrefactor | B04/B06staticallyresolved, new head runtime/provenance/B09reviewremain. Huy owner/Hoàng reviewer; ce68896+B08 |
| OD05 | Sharedownership/orderRESOLVED_CONSTRAINT, actualintegrationpending | ExistingD05 patchonC ready base, no whole-file overwrite/production bypass | D05…07/C07; HuyC owner/D reviewer+HoàngD owner/C reviewer; plans/patch/CDreports |
| OD06 | Schedule02/12priorHIGH RISK; A/B merge reducesoldwait, no newdeadlineapproval | ReforecastC/Dgates/review; authorityifdatechange, nevercutacceptance | Huy/Hoàngcoordination/projectauthority; roadmap/currentGit |
| OD07 | Exact-source/evidencepartlyresolvedsnapshot; integratedC/Dmissing | Newbase raw reports/provenance, nomixedSHA/prosesubstitute | C06/D06/D07/G5; owner+reviewer; §14 |
| OD08 | Freezeall G4/G5/source/JAR/signoff; noactualfreezeestablishedhere | Followexistingrule, norefreezeinferencefromdate/template | DownstreamG5/G6, notnewDcodechange; tracker/roadmapDoD |

No new D security/business decision required: ADR004currentroles/default deny/ownership alreadyaccepted. UC18historicalemployee-only prose conflict must be recorded; retainapprovedCUSTOMER+EMPLOYEE, noAIpolicy choice. Unknowncycle/newpermissiondesignbeyondscope requires actual owner/ADRreview.

## 17. Remaining Blockers

| Type/blocker | Evidence/impact | Owner/action | Resolved by Huy B fix? |
|---|---|---|---|
| BLOCKED_TECHNICAL historicalB-R01 | OldPF17Arch failure/PageRequestservice | ce68896implemented, Hoàngnew headreview/evidence | Yesstatic, independent runtimeNOT_VERIFIED |
| BLOCKED_REVIEW B09 provenance | PR7 merged/trackerIN_PROGRESS/draftunchecked/actual CI/review unread | Owner/reviewerreconcileactual records later | Nopreview/approvalinferencefromfix |
| BLOCKED_EXTERNAL C05/C06handoff | Snapshotswork/canonical TODO/noA+Bnewgate | Huyintegratessource/evidence, Hoàng reviews | UpstreamBcodeunblocked, Cstillpending |
| BLOCKED_INTEGRATION C07 | RemoteCnotbasedA+B/not main | Huyintegrates/preservesA/B/review/authorizedmerge | No |
| BLOCKED_TECHNICAL D standalone fixture |169/1failure, expected200got403scope-check | D05 prepared patchoncorrectbase, noallowlist | No |
| BLOCKED_EXTERNAL D05 | FeatureDmissingtest policy,detachedCD only | HoàngafterCgate/handoff | No |
| BLOCKED_INTEGRATION D06 | Noexact-sourceA+B+C+Dgate | HoàngD/C/impactedA/Btests/Huy review | No |
| BLOCKED_APPROVAL/REVIEW D official | D01…07TODO/noDtaskcommit/PR/merge | Huyactual review, future publishing authorization | No |
| BLOCKED_APPROVAL OD01/A03record | Pendingindividualproofdecision, A09exceptiondistinct | Huy reviewer/authorityrecordrealdisposition | No |

No unresolved indexconflict/newprovenproductionsecurityregression found in examineddiff. Futureconflict-freeintegration notverified.

## 18. Documentation Gaps

Requirements/design/TEST_SPEC largely sufficient. Main missing current-source reconciliation and genuine integratedevidence, not another architecture design. Prefer update existing canonical/supporting docs in a later authorized docsphase. This task changes none of them.

| Existing document | Missing/stale information / impact | Relatedtasks/priority | Recommendedupdate |
|---|---|---|---|
| phase2/TASK_TRACKER.md§2/3 | A01…08/B01…06TODOafterimplementationmerged; B09IN_PROGRESSaftermerge; Gitnot approval | A/B→C07/D07,P0 | Reconcileactual decisions/PR7CIreviewmerge withoutinferredDONE |
| phase2Ctracker/planhandoff | C05/C06snapshotvsacceptedintegratedevidence/C07 new baseunknown | C05…07/D05…07,P0 | ExactC readyhandoff/base/head/rawgate/merge |
| Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md | Staleeaf2597/currentB-R01open/A unmerged | B-R01/B09,P0 | Appendce68896diff/staticclosure/newresultlimits, no fake approval |
| 06_OPEN_DECISION_REGISTER.md | OD04stale; OD01/A03dispositionabsent; OD05pendingintegration | A03/D05…07,P1 | Factsupdated, unresolvedsignoffsretained |
| IMPLEMENTATION_EXECUTION_LOG.md | Publication/sourceworktreefactsolderthanmain; Dstilldirty | D01…07,P0 | Currentlocations/ownership/predecessorhandoff, preserveoldruns |
| G4-D/01baseline,02design,04plan,07checklist | ContradictoryhistoricalAFTERpendingvsactualworktreeupdates | D01…04/07,P1 | Labelhistorical/local/integrated; correctsharedtestmethodname |
| G4-D/03_ENDPOINT_ROLE_MATRIX.md | RowsPENDINGdespiteold 72-case evidence; nofinalsourceproof | D03/06,P1 | Linkscopedoldcases+newintegratedresultwhenrun |
| G4-D/05_SECURITY_TEST_SPECIFICATION.md | Infrastructure/precedence/exactbody fieldsnotclearlymappedactualmethods | D03/04/06,P0 | Criterion→method→evidence; addboundedDcasesonlyifgapconfirmed |
| G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md | PreparedpatchbutnoacceptedCbase/handoff/isolation/finalgate | D05/06,P0 | ExactCSHA/scopeddiff/context isolation/newreports |
| Evidence/EVIDENCE_INDEX.md/EVIDENCE_GAP_REGISTER.md | StaleB-R01/A merge; missingraw 175exact head; CD187scopeambiguity | B/C/D,P0 | Trueprovenance/raw reports, retainfailures/distinguishprose |
| phase2Dplanapprovalchecklist | PublicationuncheckedthoughG3DONE; POSTdescriptionvspath-only source | D01/02,P1 | Referenceactualpublication, clarifysemantics, no matcherchange |
| 05readiness/dependency/riskdocs | ObsoleteB fix/A mergewaits/no-readywarnings | D05…07,P1 | ActualA+Bstatus/C/Dgaps, don'textendB-onlylocalgateexceptiontoD |
| Creview/cross-phasechecklist | NoA+B-integratedC/Dactualhandoff/signoff | C07/D07,P0 | Actualhead/base/gates/owner review |
| G6ADRacceptancematrix/G7RTM | Provisionalref/source/test/statusmapping | D06/07downstream,P1 | Updateexistingmatricesafterverification, no benchmark inference |
| G4-D/07PRchecklist/handover | Proposedbodybutnorealcommits/CI/reviewer/mergeidentity | D07,P0 | Truefinalmetadataonlywhenavailable |

Supporting paths in table rooted `docs/huyhoang/` unless phase2explicit. No need newSharedAuthservice spec/newADR/newtracker; existing D06integration runbook and Cplan contain correct handoff destination. Requirements, implementationplan, securitydesign, architecture, TEST_SPEC, acceptance/RTM, regressionplan, review/handoverchecklists, evidenceindex alreadyexist.

## 19. Remaining Work

Readiness recommendations for future phase, not permission to bypass official dependencies. Localdone means preserve/review existingwork, not recode/accept. Publishingrequires separateexplicitinstruction.

| Task/work | Objective/dependencies | Likelyfiles/change | Tests/acceptance | Readiness/order/owner |
|---|---|---|---|---|
| Bre-reviewhandoff | Newfix/evidence/B09 record→C07 | Existingreview/tracker/evidenceindexlater, noBcode | Arch/list/querynew headasneeded; actual PRprovenance | READY_NOWstatic; READY_AFTER_G4B_REVIEWupstreamhandoff,1,Hoàng/Huy |
| D01 | PreserveBEFORE,G3DONE | ExistingDtest/BEFOREevidence, no new production change | Original3 REDrightreason/provenance | LOCAL_VERIFIED/REVIEW_READY,reviewnow |
| D02 | Reuseone-linedeny,dependsD01 | DSecurityConfigurationterminal only |79oldproof+integratedrerun/noexplicitdrift | LOCAL_VERIFIED/REVIEW_READYold base |
| D03 | Preserve18×4/assessspecgaps,D01/02 | ExistingFailClosedAuthorizationTest; boundednewcasesifneeded |72 role/delegation+representativepubliccoverage | LOCAL_VERIFIEDold base; prepREADY_NOW |
| D04 | Preserveprobe/errorproof,D02 | D test only, no matcher |3 roles 403/anonymous 401/counter 0/headers/body | LOCAL_VERIFIEDold base; body/infraauditpending |
| C05/C06 | StableAuth/ArchhandoffonA+B | Huy-ownedCfiles/tests/docs | Arch 7/Auth/cause/no-leak/impactedA/B | READY_AFTER_G4B_REVIEWtoHuy; BLOCKED_EXTERNALtoHoàng,2 |
| C07 | IntegratedC/review/merge | Csource/docs/PRmetadata | NewA+B+Chead/allgates/realreview | BLOCKED_INTEGRATION/REVIEW,3,Huy owner/Hoàngreview |
| D05 | Applyalreadytestedfixture, D04+C05 | AuthIntegrationTestD-only@Import/ScopeSecuritySetup | JSON200/generic500,C persistenceunchanged/context isolation | READY_AFTER_G4C_INTEGRATION/BLOCKED_EXTERNAL,4,Hoàng |
| D06 | Same-sourceD+C+impactedA/B,D03/04/05+C06 | D-ownedtestfixifverifiedneed; evidenceindex/ledger | Exact§14commands/matrix/Arch 7/Auth/locks/query/no scope drift | READY_AFTER_G4C_INTEGRATION; currentlyBLOCKED_INTEGRATION/standalone fixture,5 |
| D07 | Finalreview/merge,D06+C07 | Checklist/PR/evidence/trackerwithauthorization | Huyapproval/CI/sourceSHaveal/allupstreampreserved | BLOCKED_EXTERNAL/REVIEW,6; noneACCEPTED |
| OD01/A03records | Pendingproofacceptance, no redo A | Decisionregister/proofrefs | Realreviewer disposition | BLOCKED_APPROVALparallel, notDproductiondependency |

Remaining D code work mainly reuses existing patch and integrates D05. No services/repositories/config/database change needed by approvedDplan.

## 20. Recommended Critical Path

1. **Hoàng ngay:** review ce68896/current main+B08 and evidence limits; prepare proposed B-R01 staticclosure, notsignoff. Review D01…04 existing proof/D05 patch; map TEST_SPEC to actualcoverage. No redoA orold baseline.
2. **Huy owner, Hoàng reviewer:** reconcile real PR7CI/review/merge/B09 record later; integrate C on A+B preserving newer main docs and all A/Bmethods; exact-head C/Auth+impactedgates, C05/C06handoff, actualC07review/authorizedmerge. Unknowncycle→review, noexclusion.
3. **Hoàng after Cgate:** preserve dirtyD before any authorizedGitoperation; use integratedA+B+Cbase, transferD onlyfallback/test/D05setup withscopeddiff; preserve C-ownedassertions/fixture. Verifyisolation; same-sourceD/C/impactedA+Btests/evidence.
4. **Huy/Dreview + both:** finalscope/security/JSON/error/Cproof, realapproval/CI, authorizedpublish/mergeDlast andtrueSHA/statusrecord. OfficialG5afterfourmerges; no freeze/benchmarkinference.

Shortestchain: A+B alreadymerged → C readyhandoff/integrated gate → D05 → D06 → C07/D07reviewmergeconditions. D05preparationcanfollowC05beforeC merge, but finalbase/rebase/merge waitsC07. Plan wording mixes “afterC05”/“afterC merge”; use actualintegratedC for finalapplication, do not inferofficial gatefromCD187. No new security approval flow needed for alreadyapprovedone-line policy.

### Master Prompt draft for NEXT implementation phase

Proposed handoff only; **not execution authorization during this context task**. Futureuser must authorizeimplementation/Gitactions separately. Revalidateactual source first.

```text
Tiếp tục G4-D trong /home/hoang/ByteMe-phase2. Đọc report này, AGENTS.md,
canonicaltracker§5, workflow§§2–5, ADR004/QAS-D1…D3/G3.5, planD và relevantCplan.
Không audit/reimplement A/B/C hoặc thay owner code.

Analysisbaseline: main553e9fc=A(c63ece3/f81378c)+B(3398fb1/ce68896).
CachedB eaf2597 stale; liveB3398fb1 confirmed. B-R01 wrapper fixed statically;
B08 records135targeted/full175, independentnewheadruntime/raw175provenance chưa đủ.
Đừng lặp staleclaim “Huy chưa fix PageRequest” nếu current source đã đổi.

Revalidate gitstatus/worktrees/refs/canonicalprerequisites first. C8d4dc39 chưa
integratedA+B tại khảo sát; cần actual C05/C06handoff/C07mergebase. Dworktree
/home/hoang/ByteMe-phase2-worktrees/g4-d=b10fbe6+dirtydenyAll+untrackedDtest.
Giữ mọi dirty/untrackedchanges. DetachedCD trong target là experimentonly.
Không clean/reset/stash/delete/overwrite; không commit/push/rebase/merge nếu
futureuser chưa explicitlyauthorize các Gitactions đó.

Không redoD01…04: BEFORE79/3ExpectedRED; AFTER79+32regression=111PASSarchived.
D05-owned-auth-blocks.patch thêm scoped AuthIntegrationTest-onlychain/import cho
/scope-check/echo,/scope-check/error, giữJSON200/error500 và C-ownedfixture/tests.
CDtarget104/full187PASS, Dstandalone169/1knownscopefailure; không officialintegratedproof.
Mainvẫn authenticatedfallback until D integrated; denyAll là permanentADR004policy.

Khi implementationauthorization/prerequisites đủ:
1. Dùng readyintegratedA+B+Cbase, bảo toàn Ddirtywork.
2. Reuse terminaldenyAll+existing79test; giữ path-onlypublicAuth/matchers/JWT/errors,
   roles/principal/services/schema/config. Không newpermissionservice/allowlist.
3. Apply D05only-ownedsetup sau Chand-off; không sửa Cpersistence/race/fixture/Archrules.
4. ScopeSecuritySetup chỉ ở AuthIntegrationTest; boundarysuite actualproductionchains,
   registeredprobe outsideallmatchers, counter0. Verifycontextisolation explicitly.
5. Map TEST_SPEC publicinfra/precedence/errorbody coverage, add boundedDcases onlyifneeded.
6. Java21 perinvocation, actualSHA/dirtypatchprovenance; run §14D/CsecurityAuthArch+
   impactedA/Bsame-source suites, archive rawXML/UTC/exit/skips/caseJSONwithoutsecrets.
   Retainfailures, no testskips/ruleweakening/productionbypass.
7. ReviewableDdiff/evidence/checklist; HuyreviewsD, CmergedbeforeDfinalmerge.
   Localverification không tự đổi officialTODO/approval/acceptance.

Nếu actualCgate chưa đủ, unknowncycle/out-of-scopeedit, policy drift hoặc testbypass,
report concreteblocker và tiếp tục independentreview/prep. Không tựapproveOD01/A03,
business/securitypolicy; không ownertakeover. Final:files/behavior/tests/exactsourceevidence,
criterionstatus/blockers, realreview/publicationlimits.
```

## 21. Exact Relevant File Paths

Paths in §§3/6/8/11/13/14 are exact; ref:path means committed Gitversion, Dabsolute means dirty source. Critical artifacts:

| Purpose | Exact path |
|---|---|
| Dproductionafter | `/home/hoang/ByteMe-phase2-worktrees/g4-d/src/main/java/org/example/config/SecurityConfiguration.java:38` |
| Dactualtests | `/home/hoang/ByteMe-phase2-worktrees/g4-d/src/test/java/org/example/FailClosedAuthorizationTest.java:34–188` |
| CDsharedtest | `/home/hoang/ByteMe-phase2/target/deferred-20261201T103453Z/compatibility-CD/src/test/java/org/example/AuthIntegrationTest.java` |
| DBEFORE patch | `docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-source.patch` |
| DBEFOREcounts | `docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-counts.json` |
| Dafterpatch/run | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization.patch` and `.json` |
| D05-only patch | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch` |
| CDfullpatch/run | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression.patch` and `.json` |
| Failedstandalonereport | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-standalone-full-surefire/TEST-org.example.AuthIntegrationTest.xml` |
| Dmatrixraw XML | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D02-D04-authorization-surefire/TEST-org.example.FailClosedAuthorizationTest.xml` |
| CDArchraw XML | `docs/huyhoang/Evidence/deferred-20261201T103453Z/D06-CD-full-regression-surefire/TEST-org.example.ArchitectureTest.xml` |
| Provenance/handoff | `docs/huyhoang/Evidence/deferred-20261201T103453Z/final-provenance.json`, `completion-final.json`, `ownership-check.json`, `cross-workstream-technical-review.json` |
| Cisolatedreports | `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-C-surefire/` |
| Boriginalfailures | `docs/huyhoang/Evidence/hardening-20261201T061747Z/PF17-B-surefire/` |
| A03correctedproof | `docs/huyhoang/Evidence/deferred-20261201T103453Z/A03-measurement-correction.json` |
| APIcontracts | `src/main/resources/static/openapi.yaml`, `docs/2026.md`, `docs/Project KTPM.md`, `README.md` |
| Build/test | `pom.xml`, `mvnw`, `src/main/resources/application-test.yml`; no secretvalues reproduced |

Read-only references useful for reviewer:

```bash
git show ce68896 -- src/main/java/org/example/service/OrderService.java src/main/java/org/example/repository/OrderRepository.java src/test/java/org/example/OrderServiceTest.java
git diff b10fbe6 8d4dc39 -- src/main/java src/test/java
git show 8d4dc39:src/test/java/org/example/ArchitectureTest.java
git show 8d4dc39:src/test/java/org/example/AuthIntegrationTest.java
git -C /home/hoang/ByteMe-phase2-worktrees/g4-d diff -- src/main/java/org/example/config/SecurityConfiguration.java
git ls-remote --heads origin
```

## 22. Verification Limitations and Change Confirmation

- Staticanalysis/artifactreadingonly. **Không tests/build/application/databaseconnection/benchmark**. Existing results labeled exact source/date; no newlyexecutedPASS.
- ls-remote confirms advertisedheads onlyat read time, not unpublished Huy changes orlaterremoteupdates. No fetch/pull, cachedBref intentionallyunchanged. PR7actual review/CIevents unread; mergecommit not approval.
- B135/full175 is recordedcanonical narrative; rawexactnew head175package notfound among relevantinspectedartifacts. Root target164XML is stale. Independentnew headFIX_CONFIRMED_BY_TEST NOT_VERIFIED; staticfixconfirmed.
- C/CDsnapshotcompatible, but C/A+Bintegration/merge, DfinalA+B+C+Dgate/review/merge andfutureconflictsNOT_VERIFIED. Ddirty work notpublishedtaskcommits.
- Historicaldocs mixedstatuses; report distinguishesfacts, nothumanapproval. OD01/A03explicitindividualdisposition remains pending/NOT_VERIFIED despite actualA merge/narrow workflow exception.
- Dtestsmockdecoder/services, notcrypto/DB/BOLAproof; finalbody/infra/precedencecoverageassessmentremains. No claimfullsecurityaudit.
- No destructivecommands/checkout/merge/rebase/stash/reset/config/schemaedits/secretmaterialdump/networkmutation. Read-onlyGit/network/Pythonparsing; onlynewreport written.

**Xác nhận:** Production code **không thay đổi**; test code **không thay đổi**; database/migrations **không thay đổi**; configuration **không thay đổi**; Git history/refs **không thay đổi**, không commit/push/merge/rebase/fetch; official acceptance/tracker **không thay đổi**. ExistingHuy/Hoàngdirty/untrackedworktreesgiữnguyên. File mới duy nhất `G4D_IMPLEMENTATION_CONTEXT_REPORT.md`.

**Chưa xác minh:** independent new head runtime/raw 175 provenance; PR7actual CI/approval; C integratedacceptance/merge; finalDsame-sourceA+B+C+Dgate/approval/merge; current runtime environment readiness; unpublished Huy changes; OD01/A03explicit reviewer disposition.
