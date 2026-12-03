# G4-C-06 architecture and combined gate

Ngày xác minh: 02/12/2026 (UTC+07).

## Kết quả

Gate G4-C-06 được chạy lại đúng phạm vi vì evidence trước đó chưa ghi đầy đủ. Tổng cộng **39/39 tests PASS**, 0 failure/error/skip.

### Architecture, adapter, repository và Auth regression — 33/33

```text
mvn "-Dtest=ArchitectureTest,AdaptersTest,RepositoryExceptionTest,MySqlAccountRepositoryTest,AuthServiceExceptionMappingTest,AuthWebAndServiceTest" test
```

- `ArchitectureTest`: 7/7.
- `AdaptersTest`: 2/2.
- `RepositoryExceptionTest`: 2/2.
- `MySqlAccountRepositoryTest`: 6/6.
- `AuthServiceExceptionMappingTest`: 6/6.
- `AuthWebAndServiceTest`: 10/10.

### MySQL duplicate/concurrency và NOWAIT — 6/6

```text
mvn "-Dtest=AuthIntegrationTest#duplicateEmailAndPhoneAre409+databaseUniqueProtectsConcurrentInserts,RepositoryNowaitIntegrationTest" test
```

- `AuthIntegrationTest`: 2/2.
- `RepositoryNowaitIntegrationTest`: 4/4.

Lần khởi động đầu tiên của phần integration dừng trước khi chạy test do Docker daemon chưa hoạt động. Sau khi Docker Desktop hoạt động, cùng command được chạy lại một lần và pass 6/6; đây là lỗi môi trường, không phải test failure của implementation.

## Acceptance

- 0 dependency cycle ở top-level production packages.
- 0 dependency/import `repository → service`.
- Repository exceptions giữ cause và không chứa service/controller/HTTP concern.
- Duplicate account vẫn map sang `409 ACCOUNT_CONFLICT`; generic persistence failure không lộ thông tin DB.
- MySQL concurrent duplicate và repository NOWAIT/409 đều pass.
- Không sửa G4-D-owned blocks.

G4-C-06 đáp ứng technical acceptance và mở local prerequisite cho G4-C-07. Theo Git workflow, status task giữ `TODO` cho đến khi workstream được review/merge.
