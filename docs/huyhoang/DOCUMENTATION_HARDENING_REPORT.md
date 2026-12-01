# Documentation Hardening Report

> Thực hiện01/12/2026; main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Audit46 tài liệu ban đầu; ưu tiên sửa tại chỗ, chỉ thêm5 tài liệu tổng hợp được yêu cầu.
> Findings là gap tài liệu/readiness hoặc actual source/evidence issue; không gọi mọi rủi ro là production bug. Reviewer sign-off chưa được giả lập.

## Executive conclusion

Tài liệu đã đủ cụ thể để bắt đầu **G4-A-01**, và **G4-D-01** trong scope test-only độc lập. Environment development đã kiểm bằng task-local JDK21, Maven Wrapper và MySQL Testcontainers: main90/90 tests pass. Không tuyên bố toànproject IMPLEMENTATION READY: successors giữ prerequisites,OD01 budget cần Huy duyệt, B-R01 cần Huy sửa, integration/freeze/AFTER chưa có.

[Readiness matrix](05_IMPLEMENTATION_READINESS_GATE.md) có69rows:2READY,2READY_WITH_CONDITIONS review-only,61BLOCKED,4NOT_APPLICABLE(completedG3). [Playbook](07_CODING_EXECUTION_PLAYBOOK.md) có8prompts để dùng phiên coding sau,không tự chạy ở hardening. [Open decisions](06_OPEN_DECISION_REGISTER.md) tách approval thật khỏi approvedfailurepolicy/routine owneraction.

## Severity / disposition

Resolved ở đây nghĩa gap preparation đã sửa bằng tài liệu/evidence đúng scope; không có nghĩa task implementation/acceptance đã DONE. Runtime của test-only interceptor thuộc A-01 vẫn phải kiểm khi tạo tests; code B chưa sửa và elapsed budget chưa approve.

| Severity | Findings before | Resolved | Remaining |
|---|---:|---:|---:|
| P0 | 3 | 2 | 1 |
| P1 | 14 | 12 | 2 |
| P2 | 2 | 2 | 0 |
| P3 | 0 | 0 | 0 |

## Finding register

Mỗi row có FindingID,severity,affectedTask/document,sourceevidence,problem,impact,resolution,requiredapproval và status. Evidence thực tế ở [preflight report](Evidence/PREFLIGHT_EXECUTION_REPORT.md), raw execution records có command/time/exit/source. Source cho observation là actual file/method hoặc approved plan đã nêu; không sửa official docs để “đóng” finding.

| ID | Severity | Tasks / document | Source evidence | Problem / impact | Proposed or applied resolution | Required approval | Status |
|---|---|---|---|---|---|---|---|
| H01 | P0 | G4-A-01,G4-D-01; [DISCOVERY_SNAPSHOT.md](DISCOVERY_SNAPSHOT.md) | PF01 Java17 vs POM Java21 | Java mặc định không compile target21; Chặn baseline/coding nếu chọn sai JDK | Dùng JDK21 sẵn trong image, export task-local;PF12/PF14 pass | Không approval mới;không system install | RESOLVED |
| H02 | P0 | G4-A-03/04/05; [G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md](G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md) | Approved plan A mục2.3/6 không có threshold số | Thiếu approved elapsed budget; Không đủ acceptance G4-A-03 | OD01 đề xuất<1s lock-attempt/holder>3s,measurement boundary rõ;giữ NEEDS_APPROVAL | Huy/team reviewer phải duyệt trướcA-03 | OPEN_APPROVAL |
| H03 | P0 | G4-A-01,G5-03; [G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md](G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md) | Existing OrderIntegrationTest proxies/transactions;PF20 primitives | Observer vị trí/two profiles chưa cụ thể;HTTP overlap không làtx overlap; Có thể falsePASS/treo trên post-lockbarrier | Scoped test-only repository interceptor,baseline-read vs target-lock scheduling,txcompletion/connection IDs,cleanup;appwiring là taskA-01 | Không approval thêm cho test-only;productionhook nếu bắt buộc cần approval riêng | RESOLVED_DESIGN |
| H04 | P1 | G4-A-01,G4-D-01; [Evidence/PREFLIGHT_EXECUTION_REPORT.md](Evidence/PREFLIGHT_EXECUTION_REPORT.md) | PF12/PF14 current actual runs | Thiếu baseline build/test độc lập hiện tại; Không biết environment/source regression | Compile/testcompilepass,full90/90 zero errors/skips trongisolatedMySQL | Không approval mới trong authorized preflight | RESOLVED |
| H05 | P1 | G4-A-01,G4-D-01; [G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md](G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md) | Old prose yêu cầu suite fail;approved invariants không hứa race mọi run | Dễ épRED hoặc coi compile failure làrace proof; Sai evidence/harnessdiagnosis | ExpectedRED/UnexpectedPASS/harness/infra/missingoverlap taxonomy;compile existing APIs;không épRED | Reviewer công nhậnactualevidence,không đổiAC | RESOLVED |
| H06 | P1 | G4-A-04/05/06/07; [G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md](G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md) | OrderService.confirm/updateStatus;CartService readOnly;GlobalErrors | Proxy/self-invocation/stale managed entity/flush-commit exceptions chưa đủ rõ; Có thểlock ngoàitx,quyết định stale hoặcrollback thiếu | Active proxiedentry,firstlockedread,no preload,txcompletion/freshDB,query/flush/commit errorassertions | Không approval mới;architecture change nếu cần gửiowner | RESOLVED |
| H07 | P1 | G4-A-02/05/08; [G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md](G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md) | Approved Food.id ASC;existing nonlocking repos | Sorted input/ORDER BY bị hiểu thành proof physical lock acquisition; Saiassurance/deadlock/partialmutation | SQL+plan+reversedcarts evidence;managed all-before-mutate riêng vớiDBrollback;NO-GO nếu không đáp ứng | ADR review nếu cần native/index/lockpolicy khác | RESOLVED |
| H08 | P1 | G4-A-01/08,G4-D-01/03/04/06; [G4-D/05_SECURITY_TEST_SPECIFICATION.md](G4-D/05_SECURITY_TEST_SPECIFICATION.md) | Old case tables thiếu fields common | Thiếu timeout/cleanup/exception/negativeassertion/case-levelresult contract; Harness hang hoặcstatus-only proof | Common completecaseprotocol+caseID mapping,latch/future protection vàcleanupquiescence,securitybody/header/invocation checks | Không approval mới ngoàiOD01acceptancebudget | RESOLVED |
| H09 | P1 | G5-03,G6-12; [G5/02_CONCURRENCY_VERIFICATION_PLAN.md](G5/02_CONCURRENCY_VERIFICATION_PLAN.md) | G3.2≥45 actualoverlapping rounds | Eligibility/invalid/violation denominator chưa rõ; Loạifailedrounds vô tình làmđẹpkết quả | PredeclareIDs;genuine violation remainseligible;allattempts+inconclusive preserved;≥45eligible ANDzero violation/5xx | Không approval đổiAC | RESOLVED |
| H10 | P1 | G4-D-01/03/04/06; [G4-D/01_AUTHORIZATION_BASELINE.md](G4-D/01_AUTHORIZATION_BASELINE.md) | SecurityConfiguration twochains/source/OpenAPI/currentPF14 | Matcher path-vs-method,token nuance,UC18/ownership dễ hiểu sai; Sai quyền hoặc test sai chain | 18normalizedoperations×4callers,exactprecedence/401vs403headers,role≠owner,UC18 discrepancy giữapprovedpolicy | Policy change mới phảiowner/ADRreview;không tựđổi | RESOLVED |
| H11 | P1 | G4-D-01/04/05/06; [G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md](G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md) | AuthIntegrationTest.OtherModuleController/scope-check | Probe chưa chắc registered hoặc permissive testchain leak; False securityproof/currentAuthpurpose bịmất | Explicit probe registration/counter0/actualchains;JSONcontext tách,giữCpersistenceblocks | Cross-owner reviewHuy cho sharedsetup | RESOLVED |
| H12 | P1 | G3–G7 documentation; [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | Old docs30/11 nói chưa runtime;current actual PF14/PF17 | Stale statements/46file count/current evidence scope; Ngườicode dùng trạngthái cũ | Dated historicalscope+currentdelta/link/readiness,updatedREADME/validation/evidence | Không approval mới;giữofficialdocsunchanged | RESOLVED |
| H13 | P1 | Review G4-B-04/06/08/09; [Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) | PF17-B1Archfailure at OrderService.java:88 | B-R01 PageRequest.of trongservicevi phạm existing rule; Chặn Barchitecture/integration gate | Huy chuyển PageRequest construction sangrepository primitive-wrapper;rerunArchUnit/query/page+impactedA | Huy owner patch/Hoàng review;khôngnớirule | OPEN_OWNER_ACTION |
| H14 | P1 | Review G4-B-01…06,G4-C-01…06; [Evidence/EVIDENCE_INDEX.md](Evidence/EVIDENCE_INDEX.md) | PF17/PF21 exact gitarchive snapshots | Chỉ prose branchlocalgate,thiếu independently verifiedrawreports; Reviewkhông đủprovenance | CaptureB/CBEFOREexpectedRED vàlatestselectedtests,XML/log/sourcehash/counts;integratedevidencevẫnfuture | Reviewer signoff thậtvẫnpending | RESOLVED_PREFLIGHT |
| H15 | P1 | G4-B-08,G4-C-07,G4-D-05/06/07; [Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md](Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) | Approved workflow methodownership/mergeorder | Shared Order/Auth integrationmatrix chưa đủmethod/conflict/gates; Overwritelocks/queries/Authcoverage | Method-levelmatrix,owner/expectedchanges/conflicts/mergeorder/requiredimpactedtests | Giữapprovedownership;crossownerchange cầnreview | RESOLVED |
| H16 | P1 | G4-A/D criticalpath,G5–G7; [00_MASTER_EXECUTION_PLAN.md](00_MASTER_EXECUTION_PLAN.md) | Current01/12 vs officialmerge02/12;55.5–90h estimate | Lịch còn lại không có cơ sởcamkết theo plannedavailability; Compressedmerges/freeze/benchmark/reportwindow | OD06 checkpoint/coordination/forecast;ưu tiênP0A,paralleltestD cócapacity,bỏpolish trướcacceptance | Huy coordination;authority nếu thayofficialdates | OPEN_COORDINATION |
| H17 | P2 | All69 task/testtraceability; [G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) | Original69taskrows,generictestreferences | TestID→expected→evidence→AC chưa rõ choeverycase; Dễthiếucase hoặc orphan test | BổsungA/Dfullcasecontracts+test-IDRTM;69officialAC retained;per-taskreadiness | Không approval đổirequirements | RESOLVED |
| H18 | P2 | G4-A-01,G4-D-01 coding readiness; [07_CODING_EXECUTION_PLAYBOOK.md](07_CODING_EXECUTION_PLAYBOOK.md) | PF04envpresence/PF05ports/PF10selectedJDK | Không có exactsafeexecutioncheckpoint/chosenJDK guidance; Code chạyJava17 hoặc shared8080/DB | 8nonexecutedprompts,allowed/forbidden/commands/evidence/stop/recovery,nextgate | Không approval system install;reuse tasklocalonly | RESOLVED |
| H19 | P1 | G4/G5/G6/G7 cross-phase; [05_IMPLEMENTATION_READINESS_GATE.md](05_IMPLEMENTATION_READINESS_GATE.md) | Tracker dependencies;PF20capability_only;PF17snapshots | Có thể đồng nhất docspec/template/capability/baseline vớiappacceptanceREADY; Mởdependentwork hoặc performanceclaim sai | 69-rowgate,scope/readiness/predecessor/environment/evidence/approvalchecks;no blanketREADY | Không approval giả/đổiofficialstatus | RESOLVED |

## Rubric audit cho toàn bộ46 tài liệu

Không chấm điểm chủ quan. Mỗi tiêu chí là phép kiểm cụ thể trong purpose của file:

1. R:requirements/TaskID/AC có nguồn,không thiếu scope mà tài liệu nhận trách nhiệm.
2. T:technical claims phân biệt source/planned/runtime,đối chiếu source/actual evidence.
3. A:không đổi approved ADR/architecture/ownership.
4. I:implementation specificity có file/method/contract/steps hoặc N/A đối với index/report.
5. Q:testability có fixture/action/assertion/cleanup/diagnosis hoặc link spec chính xác.
6. M:acceptance có thể đo,không tự PASS hoặc đổi threshold.
7. L:traceability/link/symbol/artifact references đúng scope.
8. D:dependency/prerequisite không bypass hoặc cycle.
9. E:evidence có provenance/reproduciblecommand hoặc clearly PENDING/NOT_CAPTURED.
10. U:maintainability,single-source references,giảm lặp và giữ historicalscope rõ.

C=đã kiểm và tài liệu đủ trong purpose;D=đã kiểm,còn decision/evidence/owneraction được ghi rõ ngoài scope docs;N/A=không có implementation mới trong file. Các D không tự block A-01 nếu thuộc futuretask/owner khác. Findings runtime/approval không bị che bằng dấu C của documentation correctness.

| Document reviewed | R | T | A | I | Q | M | L | D | E | U | Finding focus / changes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [04_RISK_AND_BLOCKER_REGISTER.md](04_RISK_AND_BLOCKER_REGISTER.md) | C | C | C | C | C | C | C | D | D | C | H12,H18,H19,H16; dated metadata/current observations + task-specific hardening |
| [README.md](README.md) | C | C | C | N/A | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [02_CURRENT_STATE_AND_GAP_ANALYSIS.md](02_CURRENT_STATE_AND_GAP_ANALYSIS.md) | C | C | C | C | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | C | C | C | N/A | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [01_TASK_OWNERSHIP_MATRIX.md](01_TASK_OWNERSHIP_MATRIX.md) | C | C | C | C | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [00_MASTER_EXECUTION_PLAN.md](00_MASTER_EXECUTION_PLAN.md) | C | C | C | C | C | C | C | D | D | C | H12,H18,H19,H16; dated metadata/current observations + task-specific hardening |
| [03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md](03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md) | C | C | C | C | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [DISCOVERY_SNAPSHOT.md](DISCOVERY_SNAPSHOT.md) | C | C | C | N/A | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [G7/08_EMERGENCY_SUBMISSION_PROCEDURE.md](G7/08_EMERGENCY_SUBMISSION_PROCEDURE.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/07_FINAL_ACCEPTANCE_CHECKLIST.md](G7/07_FINAL_ACCEPTANCE_CHECKLIST.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md](G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md](G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/02_ARCHITECTURE_DIAGRAMS.md](G7/02_ARCHITECTURE_DIAGRAMS.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/05_DEMO_SCRIPT.md](G7/05_DEMO_SCRIPT.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/06_DEFENSE_QA.md](G7/06_DEFENSE_QA.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md](G7/03_REQUIREMENTS_TRACEABILITY_MATRIX.md) | C | C | C | C | C | C | C | D | D | C | H17,H19; dated metadata/current observations + task-specific hardening |
| [G3/ARCHITECTURE_DECISION_REVIEW.md](G3/ARCHITECTURE_DECISION_REVIEW.md) | C | C | C | N/A | C | C | C | D | D | C | H12,H18,H19; dated metadata/current observations + task-specific hardening |
| [G6/01_BENCHMARK_INCIDENT_PROCEDURE.md](G6/01_BENCHMARK_INCIDENT_PROCEDURE.md) | C | C | C | C | C | C | C | D | D | C | H19; dated metadata/current observations + task-specific hardening |
| [G6/02_CORRECTNESS_EVALUATION.md](G6/02_CORRECTNESS_EVALUATION.md) | C | C | C | C | C | C | C | D | D | C | H19; dated metadata/current observations + task-specific hardening |
| [G6/03_ADR_ACCEPTANCE_MATRIX.md](G6/03_ADR_ACCEPTANCE_MATRIX.md) | C | C | C | C | C | C | C | D | D | C | H19; dated metadata/current observations + task-specific hardening |
| [G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md](G5/04_CODE_FREEZE_REVIEW_CHECKLIST.md) | C | C | C | C | C | C | C | D | D | C | H09,H19; dated metadata/current observations + task-specific hardening |
| [G5/01_FULL_REGRESSION_PLAN.md](G5/01_FULL_REGRESSION_PLAN.md) | C | C | C | C | C | C | C | D | D | C | H09,H19; dated metadata/current observations + task-specific hardening |
| [G5/03_FIX_AND_RETEST_PROCEDURE.md](G5/03_FIX_AND_RETEST_PROCEDURE.md) | C | C | C | C | C | C | C | D | D | C | H09,H19; dated metadata/current observations + task-specific hardening |
| [G5/02_CONCURRENCY_VERIFICATION_PLAN.md](G5/02_CONCURRENCY_VERIFICATION_PLAN.md) | C | C | C | C | C | C | C | D | D | C | H09,H19; dated metadata/current observations + task-specific hardening |
| [G4-D/07_PR_REVIEW_CHECKLIST.md](G4-D/07_PR_REVIEW_CHECKLIST.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md](G4-D/06_AUTH_REGRESSION_AND_INTEGRATION.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/04_IMPLEMENTATION_PLAN.md](G4-D/04_IMPLEMENTATION_PLAN.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/03_ENDPOINT_ROLE_MATRIX.md](G4-D/03_ENDPOINT_ROLE_MATRIX.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/05_SECURITY_TEST_SPECIFICATION.md](G4-D/05_SECURITY_TEST_SPECIFICATION.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md](G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [G4-D/01_AUTHORIZATION_BASELINE.md](G4-D/01_AUTHORIZATION_BASELINE.md) | C | C | C | C | C | C | C | C | C | C | H08,H10,H11; dated metadata/current observations + task-specific hardening |
| [Evidence/EVIDENCE_COLLECTION_GUIDE.md](Evidence/EVIDENCE_COLLECTION_GUIDE.md) | C | C | C | N/A | C | C | C | D | D | C | H04,H14,H19; dated metadata/current observations + task-specific hardening |
| [Evidence/EVIDENCE_GAP_REGISTER.md](Evidence/EVIDENCE_GAP_REGISTER.md) | C | C | C | N/A | C | C | C | D | D | C | H04,H14,H19; dated metadata/current observations + task-specific hardening |
| [Evidence/EVIDENCE_INDEX.md](Evidence/EVIDENCE_INDEX.md) | C | C | C | N/A | C | C | C | D | D | C | H04,H14,H19; dated metadata/current observations + task-specific hardening |
| [G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md](G4-A/05_CONCURRENCY_TEST_SPECIFICATION.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md](G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/07_CONFLICT_HANDLING_API_CONTRACT.md](G4-A/07_CONFLICT_HANDLING_API_CONTRACT.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/08_REGRESSION_AND_ACCEPTANCE_PLAN.md](G4-A/08_REGRESSION_AND_ACCEPTANCE_PLAN.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/09_PR_REVIEW_CHECKLIST.md](G4-A/09_PR_REVIEW_CHECKLIST.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/01_CONCURRENCY_PROBLEM_ANALYSIS.md](G4-A/01_CONCURRENCY_PROBLEM_ANALYSIS.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/04_IMPLEMENTATION_PLAN.md](G4-A/04_IMPLEMENTATION_PLAN.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md](G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md) | C | C | C | C | C | C | C | D | D | C | H03,H05,H06,H08,H02; dated metadata/current observations + task-specific hardening |
| [G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md](G4-A/02_PESSIMISTIC_LOCKING_DESIGN.md) | C | C | C | C | C | C | C | C | C | C | H03,H05,H06,H08; dated metadata/current observations + task-specific hardening |
| [Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md](Reviews/CROSS_PHASE_REVIEW_CHECKLIST.md) | C | C | C | C | C | C | C | C | C | C | H15; dated metadata/current observations + task-specific hardening |
| [Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md](Reviews/G4-C_DEPENDENCY_BOUNDARIES_REVIEW.md) | C | C | C | C | C | C | C | D | D | C | H14,H19; dated metadata/current observations + task-specific hardening |
| [Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md](Reviews/G4-B_TWO_STEP_FETCHING_REVIEW.md) | C | C | C | C | C | C | C | D | D | C | H13,H14; dated metadata/current observations + task-specific hardening |

## Technical decisions clarified

- Self-invocation confirm→updateStatus không tự là missingtransaction vì outer confirm đã transactional; tests phải qua proxy và observe actual transaction.
- Repository locked current read không hứa tự refresh mọi stale managedentity; approved path lock trước first decision,probe actual preload nếu có.
- NativeJDBC NOWAIT và manual Hibernate/Springconversion verified không thay actual application hint/query/flush/commit/HTTP rollback proof.
- Budget<1s/holder>3s chỉ recommendation NEEDS_APPROVAL;test safety timeout không là acceptance budget.
- BEFORE_READ_SCHEDULE/AFTER_LOCK_CONTENTION là profiles khác nhau;không đợi hai actors cùng acquire exclusive lock và không épRED.
- All-before-mutate managedstate assertion khác DBrollback;C1 eligibleviolation không bị loại khỏi45rounds.
- D giữ path-vs-method matcher precedence/public bearer nuances/current CUSTOMER+EMPLOYEE policy,role≠ownership;probe registration+counter0/header/body+testcontext isolation đều bắt buộc.
- B PageRequest conflict đã runtimeverified;fix thuộc Huy,không mở source/ArchUnit scope của Hoàng.

## Testability và evidence improvements

Main baseline compile/test-compile và90tests thực tế;BEFOREB01 8/3expectedRED,C01 7/2expectedRED;latestB26/1architecturefailure,C39selectedpass. Raw reports được archive theo snapshot fullSHA/hash,không checkout branch. Isolated capability có independentT1/T2/freshconnections,latches,timeline,3572,causeconversion và markerrollback;actual application instrumentation vẫn PENDING A-01.

Case specs bổ sung đầy đủ commonpreconditions/fixture/actions/synchronization/response/exception/DB/sideeffects/negativeassertions/timeouts/cleanup/evidence/resulttaxonomy. RTM thêm Test-ID→expected→evidence→AC cho A/D,72D invocations được khai triển theo18UC×4callers. Shared-filematrix tách từng ownedmethod/conflict/afterintegrationgates.

## Files updated/created và scope

46file ban đầu được cập nhật metadata/currentdelta và nội dung hardening phù hợp,nội dung gốc được backup trước sửa. Năm file mới:05_IMPLEMENTATION_READINESS_GATE.md,06_OPEN_DECISION_REGISTER.md,07_CODING_EXECUTION_PLAYBOOK.md,DOCUMENTATION_HARDENING_REPORT.md,Evidence/PREFLIGHT_EXECUTION_REPORT.md. [README](README.md) liệt kê purpose/taskcoverage của từng file.

Generated target chứa buildclasses/reports,tasklocalJDK21,immutablebrancharchives,capabilityprobe và validationtooling;rawsanitizedpreflight artifacts ở Evidence/run. Không thay production/test/POM/schema/benchmark/CI/officialADR/tracker/roadmap. Không commit/push/PR/merge/rebase/checkout/fetch hoặc manualDocker-volume removal. User archives fingerprint được kiểm giữ nguyên. Bản thân việc viết report này không reviewer sign-off.

## Remaining blockers và next checkpoint

- Approval:OD01,Huyduyệt budget trước A-03;không chặn A-01.
- Owner technicalaction:B-R01,Huyfix trước Bgate/integration;không chặn A-01.
- Applicationtest/hook proof:A-01 phải implement/verify actual observer;productionhook necessity phát sinh thì stop/approval.
- Dependency/evidence:A-02 trở đi,D-02 trở đi,G5–G7 theo69-rowmatrix;preflight không bypass.
- Schedule:OD06 điều phối ngay ngày01/12,officialmerge02/12 không tự đổi.

Next coding checkpoint là G4-A-01 trong playbook;đợt hardening **không chạy prompt đó**. Có thể bắt đầu D-01test-only khi capacity cho phép. Environment phải revalidate process JDK21/Docker;không dùng hostJava17.

## Documentation limitations

Parser/link/symbol checks không Java compilation của proposed tests;baseline90pass không universal correctness/security proof. Chưa có A/D application implementation,integrated fourmerge/freeze/officialAFTER,liveGitHubreview/receipt hoặc teamapprovalbudget. Không dùng sốfile/dòng làm chất lượng hoặc taskcompletion. Final validation ghi exactchecks/failures/limits ở [VALIDATION_REPORT](VALIDATION_REPORT.md).
