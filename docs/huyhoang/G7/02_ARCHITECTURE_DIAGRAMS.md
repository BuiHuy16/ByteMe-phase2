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
