# G4-C-07 rebase và chuẩn bị pull request

Ngày xác minh: 02/12/2026 (UTC+07).

## Prerequisites

- G4-B-09 `DONE`: project owner xác nhận Hoàng đã review/approve PR #7 và chấp nhận xác nhận trực tiếp làm decision basis; hai `CI / build` đều `SUCCESS`; merge SHA `553e9fc35c6509f7980d8749931a00402bbc375b`.
- G4-C-06 đạt local technical prerequisite: gate được chạy lại và pass 39/39. Chi tiết tại [G4-C-06 architecture and combined gate](G4-C-06_ARCHITECTURE_COMBINED_GATE.md).

## Rebase và conflict resolution

- `main`/`origin/main` tại merge SHA PR #7: `553e9fc35c6509f7980d8749931a00402bbc375b`.
- G4-C head trước rebase: `8d4dc39`.
- G4-C head sau rebase: `7133c3f333fc10b9c21e5e8b35b4664bd7fd623c`.
- Conflict chỉ xuất hiện ở `AGENTS.md`, `docs/phase2/GIT_WORKFLOW.md` và `docs/phase2/TASK_TRACKER.md`; resolution giữ cả local dependency gate G4-B và G4-C.
- Không có conflict application code. Implementation ADR-001/002 từ `main` và ADR-003 từ G4-C đều được bảo toàn.
- Không sửa implementation hoặc test G4-D.

## Integration gates A+B+C

Targeted integration command chạy các architecture, adapter, Auth, repository, order query, order mutation và concurrency suites liên quan. Kết quả: **171/171 PASS**, 0 failure/error/skip.

Các invariant chính:

- `ArchitectureTest`: 7/7; 0 top-level dependency cycle và 0 `repository → service` dependency.
- `OrderQueryCountIntegrationTest`: 8/8; 3 application SELECT cho page size 1/5/20/50, thấp hơn budget ≤4; empty page dùng 2 SELECT.
- `OrderConcurrencyIntegrationTest`: 61/61; không regression oversell/lost update/transition/rollback.
- `RepositoryNowaitIntegrationTest`: 4/4; NOWAIT conflict vẫn map `409 CONCURRENT_UPDATE`.
- Auth repository/service/web/MySQL gates pass; duplicate account và persistence mapping không regression.

## Maven verify

```text
mvn --batch-mode --no-transfer-progress verify
```

Kết quả: **BUILD SUCCESS**, **193/193 tests PASS**, 0 failure/error/skip; `target/application.jar` được tạo. Tổng thời gian 04:35, hoàn tất lúc 20:24:14 UTC+07 ngày 02/12/2026.

## Trạng thái

G4-C-07 chuyển `IN_REVIEW`. Chưa có reviewer approval, CI trên rebased PR head hoặc merge SHA G4-C, nên không chuyển `DONE`. Không commit bổ sung và không push trong lần chuẩn bị này.

## Tiêu đề PR đề xuất

`refactor(boundaries): loại bỏ dependency ngược repository-service [G4-C-07]`

## Mô tả PR đề xuất

### Tóm tắt

- Triển khai ADR-003 bằng repository-local exceptions và mapping tại `RegisterService`/`LoginService`.
- Loại bỏ dependency `repository → service` và top-level package cycle bằng ArchUnit gates.
- Giữ nguyên Auth API/error behavior, ADR-001 concurrency semantics và ADR-002 query budget.

### Xác minh

- Rebase lên `main` tại PR #7 merge SHA `553e9fc`; conflict chỉ ở coordination docs, không có application-code conflict.
- Gate G4-C-06: 39/39 PASS.
- Integration A+B+C: 171/171 PASS; 0 cycle, 0 reverse import; query budget 3 SELECT ≤4; concurrency 61/61 và NOWAIT 4/4.
- `mvn verify`: 193/193 PASS, `BUILD SUCCESS`.

### Phạm vi

Không bao gồm G4-D, authorization fallback, schema change hoặc refactor ngoài ADR-003.
