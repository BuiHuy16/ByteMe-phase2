# Frozen architecture and evidence traceability — G7-02

**Execution date:** 2026-12-09T10:40:21.692364+00:00. Primary Nguyễn Văn Huy Hoàng; reviewer Bùi Công Huy. Mandatory dependency G5-07/M4 is **DONE**. Official G7-02 is a **traceability draft**, accepted when it contains no fabricated result and links known/future evidence slots. G6-13 is not a prerequisite. **REVIEW_READY for G7-02.** Six current diagrams have passed syntax/render validation and visual overview inspection; source and criterion traceability checks are recorded below. No official tracker status or human approval is created.

## Identity and scope

The following diagrams describe the exact frozen application `780193d86361833453c771c74174de83f9b55c0b`: source tree `2f000eb414c4c45ebfb005a3cccbec3402535811`, test tree `167368709a9d6fe477ff49284044a46ac8fc46b6`. Frozen JAR SHA-256 is `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. The JAR is externally preserved; this documentation does not remeasure its bytes. [Freeze manifest](../../phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json), [source inspection](../Evidence/g7-execution-20261209/source-inspection.json).

Remote main is `b24b03c…` after PR22 integrated the official runs; local main remains `3db2a57…`. PR23 contains the published G6 candidates, not Huy acceptance. PR21 head `eaaa814…` has the same whole tree as approved S21 `7f85711…`. Nine predecessor approvals are published, but owner G6-03/G6-10 reconciliation remains pending. These publication identities do not replace the frozen application SHA.

This is a package-by-layer single deployable for one restaurant. Auth, Food, Cart and Order are use-case areas inside the application, not independent services or invented bounded contexts. DTO/entity coupling remains. No payment service, broker, distributed transaction or external identity provider is added.

## D1 — System context and the two recorded runtime arrangements

```mermaid
flowchart TB
    Client["Customer / Employee / Admin REST client"]
    subgraph Compose["Normal deployment: compose.yaml / Dockerfile"]
      Backend["backend: Java 21 / Spring Boot application"]
      DB["mysql: MySQL 8.4 / InnoDB"]
      Volume["mysql_data volume / schema.sql initialization"]
      Backend -->|"JDBC mysql:3306"| DB
      DB --- Volume
    end
    Client -->|"HTTP JSON / loopback published port"| Backend
    subgraph Kaggle["Official benchmark: Kaggle CPU user-space processes"]
      Driver["k6 W1/W2 and Python W3 driver"]
      Jar["Preserved frozen JAR / Java 21.0.13"]
      PortableDB["Portable MySQL 8.4.13"]
      Driver -->|"127.0.0.1:18083"| Jar
      Jar -->|"JDBC 127.0.0.1:13309"| PortableDB
    end
```

The two arrangements are separate environments, not simultaneously shared databases. Compose builds its application image from source; its moving image tags are not an attestation that it contains the preserved benchmark JAR. Official Kaggle measurement runs portable processes without application Docker deployment. OpenAPI/Swagger/health are endpoints inside the same backend, not extra containers. JWT PEM inputs are runtime configuration, not an external authentication service. Sources: [Compose](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/compose.yaml), [Dockerfile](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/Dockerfile); [locked Kaggle protocol](../../../benchmarks/phase2/kaggle/README.md).

## D2 — Selected component dependencies and retained coupling

```mermaid
flowchart TB
    Controllers["controller: AuthController / FoodController / CartController / OrderController"]
    Auth["service: RegisterService / LoginService"]
    Orders["service: OrderService"]
    Carts["service: CartService"]
    Foods["service: FoodService"]
    AccountRepo["repository: AccountRepository / MySqlAccountRepository / UserRepository"]
    BusinessRepos["repository: OrderRepository / CartRepository / FoodRepository / CategoryRepository"]
    Models["dto / entity: request, response and persistence models"]
    DB["MySQL InnoDB"]
    Controllers --> Auth
    Controllers --> Orders
    Controllers --> Carts
    Controllers --> Foods
    Orders --> Carts
    Orders --> Foods
    Carts --> Foods
    Auth --> AccountRepo
    Orders --> BusinessRepos
    Carts --> BusinessRepos
    Foods --> BusinessRepos
    AccountRepo --> DB
    BusinessRepos --> DB
    Controllers -.-> Models
    Auth -.-> Models
    Orders -.-> Models
    AccountRepo -.-> Models
    BusinessRepos -.-> Models
```

Arrows show selected calls/dependencies, not every Java import. Repository exceptions remain repository-local; no repository → service edge is permitted. `RegisterService`/`LoginService` perform outward exception translation. `ArchitectureTest` enforces zero top-level package cycles and zero reverse repository dependency, alongside existing layer rules. This is not a claim that services have no framework annotations or that the system is fully hexagonal. Sources: [OrderService](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/OrderService.java), [Auth adapter](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/repository/MySqlAccountRepository.java), [ArchitectureTest](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/test/java/org/example/ArchitectureTest.java).

## D3 — Checkout transaction and application lock order

```mermaid
sequenceDiagram
    participant C as OrderController and Spring dispatch
    participant T as Spring transactional interceptor
    participant O as OrderService.create
    participant Cart as CartService and CartRepository
    participant Food as FoodService and FoodRepository
    participant DB as MySQL InnoDB
    C->>T: create(customerId, request)
    T->>O: enter outer transaction
    O->>Cart: getItemsForCheckoutLocked(customerId)
    Cart->>DB: Cart PESSIMISTIC_WRITE / timeout hint 0
    Cart-->>O: snapshot cart quantities
    O->>Food: reserveStocks(quantities)
    Food->>DB: Food IDs ASC / PESSIMISTIC_WRITE / hint 0
    Food->>Food: validate all rows, then mutate stock
    Food-->>O: name and price snapshots
    Note over O,DB: Any exception skips remaining work and reaches rollback branch
    alt work completes
      O->>DB: OrderRepository.save(order and items)
      O->>Cart: clearCart(customerId)
      Cart->>DB: saveChanges / saveAndFlush
      O-->>T: OrderDto
      T->>DB: COMMIT and release locks
      T-->>C: successful service result / HTTP 201
    else exception at any step
      O--xT: exception propagates
      T->>DB: ROLLBACK and release locks
      T--xC: Spring dispatches to exception advice
      Note over C: Lock conflict becomes 409 CONCURRENT_UPDATE / no-store
    end
```

Spring manages commit/rollback; `OrderService` does not issue explicit COMMIT SQL. Default REQUIRED propagation joins the Cart/Food calls to the outer mutation transaction. Missing/empty cart is the existing 400 EMPTY_CART path before Food reservation. Cancellation locks Order then Food IDs ascending; admin update/delete locks Food. This application ordering reduces an inversion risk but does not prove physical deadlocks impossible. The recorded W2 cart-add deadlocks are retained. Sources: [create/cancel mutation paths](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/OrderService.java), [CartService](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/CartService.java), [reserveStocks/lockFoods](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/FoodService.java), [ascending Food lock query](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/repository/FoodRepository.java), [GlobalErrors.lockConflict](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/common/GlobalErrors.java).

## D4 — Two-step order fetching with explicit count

```mermaid
sequenceDiagram
    participant C as OrderController
    participant S as OrderService.list
    participant R as OrderRepository
    participant DB as MySQL
    C->>S: userId, role, status, type, page, size
    Note over S: Spring read-only transaction, validate bounds and derive owner scope
    S->>R: findPageIds(ownerId, statuses, type, page, size)
    R->>DB: ID page, createdAt DESC and id DESC
    DB-->>S: ordered page IDs
    alt nonempty page
      S->>R: findWithItemsByIdIn(pageIds)
      R->>DB: nonpaginated DISTINCT LEFT JOIN FETCH items
      DB-->>S: roots and items
    else empty page
      Note over S: skip bulk fetch
    end
    S->>S: assemblePageContent, verify ID set and restore ID order, map DTOs
    S->>R: countMatching(same filters)
    R->>DB: explicit count SELECT
    DB-->>S: total
    S-->>C: OrderPage
```

The primitive repository wrapper creates `PageRequest`; the service does not import Spring Data pagination. Count follows `assemblePageContent` in the actual source. Three application SELECTs apply to the nonempty fixtures; empty pages skip fetch. Stable ordering is explicit, but this diagram does not prove all concurrent pagination schedules. Targeted captured counts1/5/20/50=3 each remain distinct from official digest attribution at page20. Sources: [list/assemblePageContent](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/OrderService.java), [page/fetch/count](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/repository/OrderRepository.java), [query/pagination assertions](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/test/java/org/example/OrderQueryCountIntegrationTest.java).

## D5 — Auth repository exception translation: concurrent duplicate insert path

```mermaid
sequenceDiagram
    participant Web as AuthController and Spring exception dispatch
    participant S as RegisterService
    participant R as MySqlAccountRepository
    participant U as UserRepository
    participant DB as MySQL
    participant Advice as AuthErrors
    Web->>S: register(valid command)
    S->>R: createCustomer(NewCustomer)
    R->>U: saveAndFlush(User)
    U->>DB: insert subject to existing unique constraints
    DB--xR: duplicate constraint failure
    R--xS: DuplicateAccountRecordException with cause
    S--xWeb: DuplicateAccountException preserving cause
    Web->>Advice: framework resolves service exception
    Advice-->>Web: 409 ACCOUNT_CONFLICT / no-store
```

General repository failures map to `AccountPersistenceException`; Login also translates `AccountRepositoryException` without adding a duplicate-specific branch. Internal causes are preserved for diagnosis without exposing vendor details to clients. Existing early duplicate validation still exists; the sequence shows the DB-constrained insertion failure path specifically. Sources: [adapter duplicate detection](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/repository/MySqlAccountRepository.java), [register/duplicateAccount](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/RegisterService.java), [login translation](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/service/LoginService.java), [AuthErrors advice](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/controller/AuthErrors.java).

## D6 — Default-deny security and controller boundary

```mermaid
flowchart TD
    Request["HTTP request"] --> AuthPath{"Exact register or token path?"}
    AuthPath -->|"yes: chain order 1"| PublicAuth["publicAuth: permitAll with LoginIpFilter"]
    PublicAuth --> AuthController["AuthController / validation and account services"]
    AuthPath -->|"no: protectedApi order 2"| Token{"Bearer token supplied?"}
    Token -->|"yes"| Decode{"JWT decoder accepts token?"}
    Decode -->|"no"| Deny401["401 ApiError / Bearer / no-store; no controller"]
    Decode -->|"yes"| Policy{"Explicit matcher allows caller?"}
    Token -->|"no"| Policy
    Policy -->|"public or allowed role"| Controller["Controller then CurrentUser and service ownership checks"]
    Policy -->|"wrong role or unmatched denyAll"| Principal{"Authenticated caller?"}
    Principal -->|"yes"| Deny403["403 ApiError / no-store; no controller"]
    Principal -->|"no"| Deny401
```

`publicAuth` matches exactly `/api/auth/register` and `/api/auth/token`, not all `/api/auth/**`. Invalid bearer in the protected chain can return401 even on a public Food endpoint; absence of a token can still access explicitly public endpoints. Explicit18-operation policy stays unchanged and unmatched routes end at `denyAll`. A registered test-only probe plus real controller counters proves non-invocation; ordinary404/denial alone would not. Test-only Auth fixture chains are not production components. Sources: [two production chains](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/main/java/org/example/config/SecurityConfiguration.java), [matrix/probe/invalid-bearer/context tests](https://github.com/BuiHuy16/ByteMe-phase2/blob/780193d86361833453c771c74174de83f9b55c0b/src/test/java/org/example/FailClosedAuthorizationTest.java).

## BEFORE/AFTER differences and evidence strength

| ADR | Original measured/source problem | Frozen implementation | Verification and limitation |
|---|---|---|---|
| ADR-001 | Targeted C1 6/15; official C4 37/45; stale-state writes | Cart/Order then ascending Food locks; outer transaction; typed409 | G5 overlap45 eligible; official C4 0/45; finite schedules; official C1 not an equivalent quantitative improvement protocol |
| ADR-002 | Captured SELECT4/8/23/53 | ID page, bulk left-fetch, explicit count, stable assembly | Captured3/3/3/3; W1p95−24.23%; examined join rows increase in two runs |
| ADR-003 | Two service exception imports in Auth adapter; one top-level cycle | Repository-local exceptions, service mapping, ArchUnit rules | Zero reverse dependency/cycle in applicable tests; maintainability benefit is qualitative |
| ADR-004 | Authenticated fallback for unmatched registered routes | Existing matchers plus terminal denyAll |72role cases/four probe counters0;82invocations vs81rawcasefiles; not complete security assurance |

Quantitative results and20/20 ADR results are the [published candidate G6-12 assessment](https://github.com/BuiHuy16/ByteMe-phase2/blob/14e5d0f4ff26f0e657c86269613faea078e08faa/docs/huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md), pending Huy acceptance and owner workflow. No candidate result is promoted by drawing these diagrams. [RTM](03_REQUIREMENTS_TRACEABILITY_MATRIX.md) maps every official criterion to source/tests/evidence and later evaluation dependencies.

## G7-02 acceptance and validation

- [x] Only mandatory prerequisite G5-07/M4 verified DONE.
- [x] Actual frozen implementation is shown; no obsolete separate C/D branch treated as current architecture.
- [x] All20approved criteria map to known source/test/evidence or explicitly labelled pending final evaluation.
- [x] Exact frozen source references and actual known artifacts; no fabricated result/approval/rehearsal.
- [x] Current Mermaid syntax/render: 6/6 PASS; visual overview inspected; frozen source and current local links checked. [Validation](../Evidence/g7-execution-20261209/validation.json), [render preview](../Evidence/g7-execution-20261209/render-preview.png).
- [ ] Huy reviews deliverable; authorized publication and official task closure remain separate.

<details>
<summary>Previous snapshots — preserved verbatim</summary>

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

</details>
