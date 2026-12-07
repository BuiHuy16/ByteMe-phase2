# Actual architecture và implementation/integration scopes

**Cập nhật hiện hành:** 2026-12-02T10:59:38.480275+00:00 · main `553e9fc35c6509f7980d8749931a00402bbc375b`.

**Mục đích:** Sơ đồ bám source và phân biệt historical/local/integrated

**Phạm vi / Task IDs:** Syntax validated separately; not runtime proof · G7-02; G7-01/03.

**Source of truth:** [TASK_TRACKER](../../phase2/TASK_TRACKER.md), [GIT_WORKFLOW](../../phase2/GIT_WORKFLOW.md), [ADRs và QAS](../../phase2/03_ARCHITECTURE_DECISIONS.md). [Execution ledger](../IMPLEMENTATION_EXECUTION_LOG.md) giữ các chiều trạng thái độc lập; tài liệu này không thay official acceptance.

## System context

```mermaid
flowchart LR
    U["Customer / Employee / Admin client"] --> API["ByteMe REST JSON / one Spring Boot deployable"]
    API --> DB[("MySQL InnoDB / unchanged schema")]
    API --> Docs["OpenAPI / Swagger / health"]
```

No external payment/distributed transaction service introduced. This is a single-restaurant scope.

## Layered architecture — actual package direction

```mermaid
flowchart TD
    Sec["config / platform security / JWT"] --> Ctrl["controller: Auth Food Cart Order"]
    Ctrl --> Svc["service: use cases and transaction boundaries"]
    Svc --> Repo["repository interfaces and adapters"]
    Repo --> DB[("MySQL")]
    Shared["shared.api AuthenticatedUser / Role"] -.-> Sec
    Shared -.-> Ctrl
    Shared -.-> Svc
    DTO["dto / entity-backed mapping"] -.-> Svc
    Err["common and Auth error advice"] -.-> Ctrl
```

Main 553e9fc still has Auth repository→service exception dependency (C not merged). The simplified direction above is intended layer flow; the explicit reverse dependency is shown next rather than hidden.

## As-Is historical baseline b10fbe6

```mermaid
flowchart LR
    HTTP["HTTP"] --> Sec["Explicit roles / unmatched authenticated"]
    Sec --> S["Services: ordinary reads / per-Food mutation"]
    S --> R["Repositories / lazy Order items"]
    R --> DB[("MySQL")]
    R -->|"Auth exception imports: reverse edge"| S
```

Historical diagram, not current A implementation. It explains AF01/02/03/07/10.

## Implemented To-Be — source scopes distinguished

```mermaid
flowchart TD
    M["Main553e9fc: A+B integrated"] --> A["A: Cart or Order lock then Food IDs ASC"]
    M --> B["B: ID page then left-fetch items then reorder/count"]
    C["C8d4dc39: separate branch"] --> CE["Repository exceptions / service mapping / 0-cycle gates"]
    D["D dirty b10fbe6 worktree"] --> DD["Terminal denyAll / matrix and registered probe"]
    C --> CD["Detached C+D compatibility187PASS only"]
    D --> CD
    M -.-> F["Future integrated A+B+C+D / not observed"]
    CE -.-> F
    DD -.-> F
```

Local source arrows do not certify official acceptance. D05 fixture patch and C07 readybase still pending.

## Checkout sequence / outer transaction

```mermaid
sequenceDiagram
    participant API as OrderController
    participant S as OrderService outer transaction
    participant DB as MySQL
    API->>S: create authenticated customer order
    S->>DB: Lock Cart NOWAIT then materialize items
    S->>DB: Lock distinct Food IDs ASC NOWAIT
    S->>S: Validate all then reserve and snapshot
    S->>DB: Save Order/items and clear Cart
    alt success
        S->>DB: COMMIT releases locks
        S-->>API: OrderDto / HTTP201
    else failure
        S->>DB: ROLLBACK all effects
        S-->>API: Typed contention to advice409
    end
```

## Lock graph và transaction lifetime

```mermaid
flowchart LR
    C["Checkout Cart lock"] --> F["Food IDs ASC"]
    O["Cancel/status Order lock"] --> F
    A["Admin Food update/delete"] --> F
    F --> End["Mutation within caller transaction / commit or rollback releases locks"]
```

No in-scope Food→Cart/Order application lock edge. This reduces in version risk, not an absolute physical-deadlock guarantee; FK/flush locks and actual query plans require measured evidence.

## Authorization flow — D local implementation

```mermaid
flowchart TD
    R["Request"] --> A{"Auth path chain?"}
    A -->|"yes"| P["permitAll / existing IP and email limits"]
    A -->|"no"| J["Protected JWT decoder and principal converter"]
    J --> V{"Valid authentication when needed?"}
    V -->|"no"| E401["401 ApiError / Bearer / no-store"]
    V -->|"yes or public without token"| M{"Existing public or role matcher?"}
    M -->|"allowed"| C["Controller / CurrentUser / service ownership checks"]
    M -->|"wrong role or unmatched D denyAll"| E403["403 for authenticated / 401 anonymous / no controller"]
```

Auth vs Food public bearer behavior differs by existing chain. Test-only ScopeSecuritySetup is not part of this production flow and must not be imported into boundary proof.

## Integration dependency flow

```mermaid
flowchart LR
    AB["A then B already merged"] --> C["C new-base gates / review / merge"]
    C --> D["D05 scope setup / D06 same-source gates / D07 review merge"]
    D --> G5["Official G5 / all mandatory proofs"]
    G5 --> F["Freeze SHA/JAR"]
    F --> G6["AFTER validity / minimum / evaluation"]
    G6 --> G7["Final acceptance / package / receipt"]
```

## References / validation / remaining

Actual source: Cart/Food/Order repositories/services, SecurityConfiguration, C ref 8d4dc39 exception files; see [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md). Diagram syntax parser result belongs to documentation validation, not source execution or visual render review. Final G7-02 task depends G5-07; frozen/integratedSHAs/evaluationannotations update after actual inputs, no diagram currently represents all four already merged.


## Lịch sử — SUPERSEDED cho current-state claims

Snapshot sau đây được giữ nguyên để traceability. Các câu “current/main/latest/READY” trong snapshot chỉ nói về nguồn/ngày ghi bên trong (30/11–01/12/2026), **không áp dụng cho trạng thái hiện hành ở trên**. Các artifact raw và execution reports lịch sử không bị sửa.

<details>
<summary>Nội dung trước reconciliation 02/12/2026</summary>

# Sơ đồ As-Is và To-Be

## Implemented local To-Be boundaries

```mermaid
flowchart LR
    A["A branch checkout transaction"] --> C["Cart PESSIMISTIC_WRITE NOWAIT"]
    C --> F["Food IDs ASC: validate all, reserve batch"]
    F --> O["Save Order/items and clear Cart atomically"]
    T["Cancel/status transaction"] --> L["Order lock"]
    L --> R["Food IDs ASC release on cancellation"]
    D["Separate D branch security"] --> M["Explicit approved matchers"]
    M --> X["Unlisted: denyAll before controller"]
```

This diagram describes implemented A/D slices in separate worktrees,not a frozen integrated application. Btwo-step fetching and Cboundary changes remain owner snapshots pending official integration; historical full To-Be diagram below is not all merged. Source/test/patch mapping is in RTM/ledger. Lock lifetime ends only at outer transaction commit/rollback; no Food→Cart/Order inversion introduced.


> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Pre-draft thực chất, ngày30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Task: G7-02; G7-01/G7-03. OBSERVED/PLANNED được tách; kết quả AFTER PENDING. Không có sign-off giả.
> Nguồn: [requirements](../../phase2/00_REQUIREMENTS_AND_BASELINE.md), [ADRs](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md).

## As-Is — OBSERVED source main

```mermaid
flowchart LR
    Client["Client HTTP JSON"] --> Sec["JWT + roles; unmatched authenticated"]
    Sec --> Ctrl["Auth/Food/Cart/Order controllers"]
    Ctrl --> Svc["Services + transactions"]
    Svc --> Repo["Repositories"]
    Repo --> DB[("MySQL InnoDB")]
    Repo -->|"Auth exceptions: reverse dependency"| Svc
    Svc --> DTO["DTO/entity-backed mapping"]
```

Mũi tên repository→service chỉ Auth exceptions, không mô tả mọi repository gọi service runtime. Controller→service→repo là flow chính. [Security source](../../../src/main/java/org/example/config/SecurityConfiguration.java), [Auth adapter](../../../src/main/java/org/example/repository/MySqlAccountRepository.java).

## To-Be — PLANNED integrated A+B+C+D

```mermaid
flowchart TB
    Client["Client"] --> Sec["Existing explicit public/roles; fallback denyAll"]
    Sec --> Ctrl["Controllers unchanged"]
    Ctrl --> Checkout["Order mutation transaction"]
    Checkout --> Cart["Lock Cart before snapshot"]
    Cart --> Food["Lock Food IDs ASC; validate all"]
    Food --> Write["Reserve → snapshot → save → clear → commit"]
    Ctrl --> Cancel["Lock Order → lock Foods ASC → release once"]
    Ctrl --> List["Read-only transaction: IDs → left fetch → reorder → count"]
    Ctrl --> Auth["Auth services translate repository exceptions"]
    Auth --> Repo["AccountRepository / adapter / local exceptions"]
    Write --> DB[("MySQL; schema unchanged")]
    Cancel --> DB
    List --> DB
    Repo --> DB
    Gates["ArchUnit + Auth + matrix/probe + concurrency/query tests"] -.-> Ctrl
```

## C transaction/error boundary — PLANNED (code OBSERVED C branch)

```mermaid
sequenceDiagram
    participant API as Auth controller
    participant S as RegisterService
    participant R as MySqlAccountRepository
    participant DB as MySQL
    API->>S: register
    S->>R: createCustomer
    R->>DB: INSERT
    DB-->>R: duplicate constraint error
    R-->>S: DuplicateAccountRecordException (planned on main)
    S-->>API: existing DuplicateAccountException
    Note over API: AuthErrors maps 409 ACCOUNT_CONFLICT, no-store
```

[Lock/transaction sequence](../G4-A/03_LOCK_ORDER_AND_TRANSACTION_DESIGN.md) có transaction diagram A; [security decision graph](../G4-D/02_FAIL_CLOSED_SECURITY_DESIGN.md) có D flow. Không sao chép toàn bộ sơ đồ nguồn; final version cần update actual source/merge SHA và verified behavior.

## Verification của sơ đồ

Đã parse7/7 Mermaid blocks bằng Mermaid11.17.2 trong DOM Node/jsdom; xem VALIDATION_REPORT ở thư mục gốc bộ docs. Đây là syntax parse, chưa là visual render review. Mũi tên To-Be biểu diễn proposed control/dependency, không evidence runtime. Chưa freeze nên G7-02 task vẫn chưa nghiệm thu.

## Completion checklist

- [ ] Cập nhật đúng integrated/frozen source và evidence thật sau entry dependencies.
- [ ] Mỗi kết luận gắn criterion/result/limitation, reviewer kiểm tra độc lập.
- [ ] Không dùng pre-draft này để đánh task DONE hoặc thay approval chính thức.

## Hardening 01/12 — actual observations và finalization boundary

Pre-draft được cập nhật với [preflight](../Evidence/PREFLIGHT_EXECUTION_REPORT.md):main 90/90baselinepass;B latest26 tests/1architecturefailure (PageRequest source boundary);C selected39/39 pass;NOWAITJDBCcapability/errorconversion/rollback trênMySQL8.4.13. Đây là observations có source/provenance,không fourmergedADRs hoặc officialAFTER. Không ghi cảbốn cải tiếnPASS,tăngsecurity/performance tổng thể hoặc approvedreview cá nhân từ dữ liệu này.

G7 primary dependencies giữ [taskcards](../02_CURRENT_STATE_AND_GAP_ANALYSIS.md)/[per-taskgate](../05_IMPLEMENTATION_READINESS_GATE.md). Input/output/recovery contracts ở [playbook](../07_CODING_EXECUTION_PLAYBOOK.md);đổi PLANNED refs thành existingartifacts chỉ khi thực sự có. Final claims phải linkrequirement→task→ADR→design→actualsource/test→rawapplicableevidence→criterionresult. Demo/rehearsal/submission task cần actualexecution/receipt hoặc no-incidentclosure,không templates/sign-off giả. Knownlimitations:context/testharness applicationwiring chưaverify,newlocks/denyAll chưaimplement,B-R01 chưafix,integrated/freeze/AFTER chưa có;rolepolicy/ownership không bị sửa tronghardening.

</details>
