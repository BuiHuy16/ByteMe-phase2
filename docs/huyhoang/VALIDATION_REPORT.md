# Documentation validation — hardening01/12/2026

## Final deferred-execution audit

A164PASS,Dmatrix111PASS,CDfull187PASS;Dstandalone169tests/1knownsharedAuthfixturefailure retained. Allerrors/skips0. Campaign45/45eligible andPASS;vendor3572+actualcontenderFoodNOWAITSQL checked for everyround,not HTTP-start coincidence. Sourcepatch/hashes and separateworkspaces identify provisionaltreatment. No task officiallyaccepted anew,no freeze/AFTER/submission. Currentresults [completion-final](Evidence/deferred-20261201T103453Z/completion-final.json),[campaign audit](Evidence/deferred-20261201T103453Z/campaign-overlap-audit.json),[technical reviews](Evidence/deferred-20261201T103453Z/cross-workstream-technical-review.json).52Markdown,69taskrows/ACcoverage,123dependencyedges/0cycles;Mermaid8/8parseOK. Sourcefilepaths/methodownership/manualcontracts checked against actualA/D/Csources and reportcopies;not a proof of everypossibleinterleaving. Finaldocumentation/path/scope checks stored in thisrun directory;old77+153manifestsunchanged. DAuthfixturefailure remains until properintegration,not hiddenbyCDPASS.

> **Current deferred-review execution 01/12/2026:** [ledger](IMPLEMENTATION_EXECUTION_LOG.md) và [actual results](Evidence/deferred-20261201T103453Z/completion-final.json) supersede historical planning/readiness bên dưới. A full 164PASS; C+D snapshot 187PASS. D standalone 169 tests/1 failure do shared Auth fixture chưa nhận D-owned test-only policy. Không official acceptance/merge/freeze/benchmark. Human review hoãn theo yêu cầu người dùng; technical gates vẫn bắt buộc.

## Current implementation validation — 01/12/2026

Source base `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`, current branch `feature/g4-a-pessimistic-locking`; D riêng `feature/g4-d-fail-closed-authorization`. [Ledger](IMPLEMENTATION_EXECUTION_LOG.md) là resume source; phần hardening bên dưới là lịch sử. Không có acceptance mới.

| Check | Actual result / limits |
|---|---|
|A01 final target |8 invocations:5PASS/3ExpectedRED,0errors/skips; A01-04 assertion-review on current653-line test; initial harness failure retained. |
|D01 target |79 invocations:76PASS/3ExpectedRED,0errors/skips; current189-line test in D worktree. |
|Regression |A existing50/50 PASS; D existing32/32 PASS; no unexpected skip. Reports identify branch/harness snapshots; subsequent A change only strengthens assertions, final targeted8 rerun. No full integrated/frozen PASS claimed. |
|Runtime proof |C1 oversell/lostupdate,C2samecart5xx,C4lostupdate reproduced with actualtransactionoverlap. D authenticated probe200/calls1 observed. AppNOWAIT/denyAll AFTER remain PENDING. |
|Coverage |Tracker re-extract30primary/39reviewer/69unique; everytask one RTM/readiness/ledgerrow, exact AC preserved; DAG69nodes/123edges,0cycles/unknown. |
|Current gate |2NEEDS_APPROVAL(A01,D01),2PENDING_EVIDENCE(B01/C01officialpublication),61BLOCKED,4NOT_APPLICABLE(G3historicalcompleted). No codingtaskREADY;4localpackagesREVIEW_READY. |
|Documentation |52Markdown:51before+1newledger; source/class/member links plus actual D worktree references distinguished;0brokenrelativefilelinks,0unbalancedfences,0exactduplicates,0credentialpatternhits. Lexical symbol check supplements manual review, not semantic proof for every Markdown phrase. |
|Mermaid |7/7 parseOK with existingMermaid11.17.2; syntax only,not rendered architecture proof. |
|Scope |0existing trackedfile changes in bothworktrees; userarchivehashes unchanged; old77-entryhardeningmanifest unchanged. Newtests onlyA653lines/D189lines. No production/schema/POM/CI/officialdocs/benchmarkchanges,commit/push/PR/merge/rebase. |
|Provenance |UncommittedbaseSHA+sourcepatch/harnessSHA256,commands/start/end/exit and rawsanitizedXML/log/JSON retained; currentA patch corresponds A01-04. InitialA metadata branchlabel corrected explicitly in provenance,not silently overwritten. |

Raw validation: [documentation](Evidence/implementation-20261201T080424Z/documentation-validation.json), [Mermaid](Evidence/implementation-20261201T080424Z/mermaid-validation.json), [final state](Evidence/implementation-20261201T080424Z/final-state.json). Validator initial attempt incorrectly parsed `.xml` filename extensions as Java method names; fixed validator to exclude artifactextensions, kept failedattempt artifact. This was VALIDATOR_DEFECT,not source/applicationfailure. No checks weakened for real methods.

**Exit:** review-readytest-first slices,not productionimplementationacceptance. Huy approval of A01/D01 required before A02/D02 under [workflow section3](../phase2/GIT_WORKFLOW.md); user explicitly retained these gates. OD01/proofscope/B-R01/integration/freeze/AFTER gates remainopen. No fabricated reviewer signature or officialtracker update.

---

> Current source: `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Bản này thay summary validation30/11 đã lỗi thời; backup trước hardening được giữ trong generated target. Không thay official tracker/ADR hoặc acceptance.
> Scope:46 tài liệu được sửa tại chỗ +5 tài liệu tổng hợp mới; baseline/snapshot tests và isolated DB capability đã chạy thật.

## Actual runtime/preflight results

| Check | Actual result | Evidence / limit |
|---|---|---|
|Compile/test compilation |Wrapper test-compile exit0 với task-local Temurin21.0.12.1 |PF12;host Java17 vẫn giữ,không global config change |
|Main baseline |90 tests,90 pass,0failure/0error/0skip |PF14 main exact SHA;chưa A/D implementation,không G5 integrated pass |
|B latest snapshot |26 tests,25 pass,1ArchUnitfailure |PF17-B tại eaf2597…;PageRequest.of trái serviceboundary;query8/service13 pass |
|C latest snapshot |39 selected tests pass,0failure/error/skip |PF17-C tại8d4dc39…;không integrated A+B+C acceptance |
|BEFORE B-01 |8 invocations,3expectedRED failures |PF21-B01 tại5323603;retain all results,sizes5/20/50fail,size1pass |
|BEFORE C-01 |7 tests,2expectedRED failures |PF21-C01 tạibe286ed;reverse dependency vàcycle gates |
|JDBC NOWAIT capability |MySQL8.4.13/vendor3572,~124.8ms khi holder~3.5s,independentconnections/markerrollback |PF20 capability_only=true;manualHibernate/Springconversion,không application hint/HTTP proof |
|App A-03 / A/D newtests / integrated/freeze/officialAFTER |NOT_RUN/PENDING |Implementation/dependencies chưa có;elapsed approval chưa có;không fabricate |

Exact command/time/exit/source/environment và sanitized XML/logs ở [PREFLIGHT_EXECUTION_REPORT](Evidence/PREFLIGHT_EXECUTION_REPORT.md). Reviewer status PENDING,AI không approve thay Huy. Existing tests không bị sửa để pass. BEFORE/AFTER snapshot comparisons là khác SHA,không rerun-until-green cùng code. B-R01 failure vẫn được giữ và chặn B gate.

## Documentation validation rubric/results

| Check | Kết quả đã kiểm / giới hạn |
|---|---|
|Original-document audit |46/46 files theo10criteria trong [hardening report](DOCUMENTATION_HARDENING_REPORT.md);không scoring chủ quan |
|Primary/reviewer coverage |Tracker hiện tại30primary/39reviewer,69unique tasks;không mặc định số cũ mà đã extract lại |
|RTM/AC coverage |69unique task rows,mọi acceptance cell khớp nguyên văn tracker;A/D Test-ID→expected→evidence→AC matrix bổ sung |
|Readiness |69rows:2READY(A-01,D-01test-only),2READY_WITH_CONDITIONS(B01/C01review-only),61BLOCKED,4NOT_APPLICABLE(completedG3) |
|Dependency graph |69nodes/123edges,0unknown IDs,0cycles;A→B→C→D unchanged |
|Source/path links |0broken relative file/directory links trong final check;future files ghi PLANNED,không tạo fake links |
|Class/member references |Các explicit Class.member refs được check source main/branch (count trong raw validation JSON);inherited OrderRepository.save/FoodRepository.findById xác minh thêm từ resolved CrudRepository bytecode (VAL01) |
|Proposed classes/methods |Manual check distinguishes newOrderConcurrencyIntegrationTest/FailClosedAuthorizationTest,lock/batch helpers PROPOSED;không claim existing hoặc compiled |
|Mermaid syntax |7/7 blocks parse bằng Mermaid11.17.2+jsdom26/Node20.20.2;không visual render review |
|Markdown |0unbalanced fenced blocks/whitespace diagnostics;README51-file table được giữ liên tục,cáclinks tồn tại |
|Duplicate content |0exact duplicate documents;G6/G7 commonappendices rút thành task-specific notes,shared protocols link tới canonical specs |
|Evidence reproducibility |26recordedpreflight commands +structured enriched records;VAL01/VAL02 staticchecks riêng;sourceSHA/gitarchivehash/command/time/exit/rawreports/result/limitations/reviewer rõ |
|Evidence integrity |Rawrun có checksum manifest;BEFORE ZIPs/oldprojectevidence không ghi đè;XMLredaction giữ counts/failures,properties removed |
|Unsupported/stale claims |Self-review phân biệt historical30/11/current01/12;actual/planned/branch/integrated/capability/app-proof/officialAFTER không trộn. Không claim không còn mọi bug |
|Sensitive information |Pattern scan mới không phát hiện privatekey/JWT/GitHub token/BCrypt literals;raw log/XML đã redact credentials;khôngdump fullenv/DockerEnv |
|Scope hashes |744tracked-file fingerprints không đổi;user docs.zip/docs/huyhoang.zip hashes không đổi;tracked HEAD diff rỗng |
|Git operations |Không checkout/fetch/rebase/merge/commit/push/PR;branches chỉ gitshow/archive snapshots dưới ignoredtarget |
|System/dependencies |Không system package install hoặcglobalconfig/POM/CIchange;JDKexport/validatorlibraries ở ignoredtarget;Maven tải/cache artifacts theo POM existing |
|Database/Docker |Testcontainers DB cô lập;capability dùng tmpfs/newtable trong container riêng;không sharedDB/8080/8081calls,không manualvolume rm/prune/globalDBSET |

## Reproducible validation commands

Scripts generated dưới target có source copy trong rawvalidation artifacts để kiểm lại procedure;metadata records giới hạn scope,không dùng chúng thay app acceptance.

```bash
python3 target/hardening-20261201T061747Z/validate_docs.py
node target/hardening-20261201T061747Z/validate_mermaid.mjs
git status --short
git diff --name-only HEAD
```

Initial hash inventory/validation outputs và checksum manifest nằm trong [evidence run directory](Evidence/hardening-20261201T061747Z/). Các raw files ghi unique names;không cần sửa old raw reports để update prose. Validation attempt đầu phát hiện lỗi prose nối liền tên trường id với ASC và hai inherited-symbol false positives;attempt đó được giữ. Đã sửa prose thành Food.id ASC và xác minh inherited declarations bằng javap,không sửa source/rule/test. Exact AC copies được đối chiếu lại sau formatting để tránh biến Test/requirement identifiers thành prose khác.

## Findings còn mở và implementation verdict

[Hardening register](DOCUMENTATION_HARDENING_REPORT.md):19findings,16preparation gaps resolved,3actions còn mở: H02 elapsed approval,H13 Huy B-R01 patch,H16 schedule coordination. Runtime của proposed test-only interceptor chưa có vì A-01 chưa viết:đây là đầu ra đầu tiên của task READY,không claim hardening đã verify wiring. Nếu cần production hook,stop/request explicit decision theo scope.

A-03 mapping blueprint dùng actual repository +test-only transactional gateway/advice trước orchestration;production mutation HTTPcontention vẫn bắt buộc A-06/A-08. Nếu reviewer đòi production route proof tại A-03,phải clarify dependency conflict,không tự thực hiện A-04/A-05 trước gate.

**GO bắt đầu G4-A-01** theo playbook;D-01test-only cũng READY khi cócapacity. **NO-GO successors chưa đạt prerequisites**,G5/freeze/G6/G7finalization và officialbenchmark. Task readiness không bằng implementation completion;không tạo reviewer sign-off hoặc officialstatus update.

## Scope/diff summary

46existing Markdown updated,5new Markdown đúng danh sách user yêu cầu,tổng51. Raw preflight evidence mới và generated build/test/validation/JDK/snapshot artifacts được giữ riêng;không chỉnh tracked source/test/schema/build/CI/benchmark/officialdocs. `git diff HEAD` rỗng vì docs/huyhoang đã untracked từ đầu;so với backup có46updated+5created. Không stage chỉ để códiffstat. Hai userarchives giữ nguyên.

## Remaining limitations

Symbol lookup không là Java compilation của proposed tests;Mermaid parse không kiểm layout;baseline90pass không chứng minh C1/C2/C4 correctness trong mọi interleaving. PF20 dùng nativeSQL và manualconverters,không actualORMhint0/applicationouterrollback/HTTPproof. Cached refs chưa fetch server,không liveCI/GitHubapproval/receiptverification. Reviewer/team budget approval và actualintegration/benchmark evidence đều PENDING. DefaultJava17 cần per-command JDK21prefix,không coi versioncheck một invocation tựexportcho invocation sau.

- [x] Re-discovery/audit/preflight/technicalblueprint/testability/review/plan/decisions/evidence/readiness/validation đã hoàn tất trong authorizedscope.
- [x] Coverage/AC/dependencies/source refs/links/Mermaid/provenance/scope được kiểm với limits rõ.
- [ ] Production implementation/newtests/task acceptance/freeze/officialAFTER/submission:ngoài đợt này,chưa hoàn thành.
