# G5-CA — Kiểm chứng lại trên source `574910d`

**Ngày 10/12/2026 (Asia/Saigon).** Bùi Công Huy thực hiện sau khi chủ dự án cho phép chuyển tiếp dựa trên technical PASS của G4-CA. Hoàng chưa formal review; JAR dưới đây là **ứng viên Code Freeze**, chưa được nghiệm thu. Không triển khai G6-CA trong lần này.

## Định danh và nguyên nhân chạy lại

- Commit G4-CA mới: `574910d8f1f11c6100c225fd4fa6961e831b81e2` trên `feature/g4-a-cart-concurrency`. `CartService.addToCart` dùng `READ COMMITTED` riêng để tránh gap-lock/insert deadlock khi hai user khác nhau tạo cart đầu tiên; User/Cart lock và các nghiệp vụ khác giữ nguyên.
- Ứng viên cũ `778395f288bf47a2e5c1a0e6674346190cfc5afd` và JAR SHA-256 `da00132eea2da780039bcdc034371b06b94a4c9e03c492c692cd899482dd2104` **đã bị thay thế cho mục đích refreeze** sau hai Kaggle smoke AFTER v2 `FAIL`. JAR cũ, manifest/bundle cũ, hai ZIP FAIL và mọi evidence lịch sử vẫn giữ nguyên; không đổi kết quả thành PASS.
- Treatment official cũ `780193d86361833453c771c74174de83f9b55c0b` cùng frozen JAR/evidence G6 trước đó không bị thay đổi.

## Các gate trên cùng source SHA

| Gate | Kết quả | Evidence |
|---|---|---|
| Full regression `mvnw.cmd -B test` | **281/281 PASS**, 0 failure/error/skip; 22 Surefire XML | [Log](full-regression.log), [ZIP XML](surefire-xml.zip) |
| Cart/G4-A concurrency trong full suite | `CartMutationConcurrencyIntegrationTest` 6/6, gồm 270 vòng G4-CA; `OrderConcurrencyIntegrationTest` 61/61; `RepositoryNowaitIntegrationTest` 4/4 | Cùng log/XML; [diagnostic G4-CA](../../G4-CA/TECHNICAL_REVIEW.md) |
| ADR-002/003/004, integration và security | `OrderQueryCountIntegrationTest` 8/8; `ArchitectureTest` 7/7; `AuthIntegrationTest` 8/8; `FailClosedAuthorizationTest` 82/82; `FoodCartSecurityTest` 9/9, cùng các suite còn lại | Cùng log/XML |
| Docker/API/OpenAPI smoke | **16/16 PASS**, MySQL healthy, backend UID `10001:10001`; kiểm public/protected route, 18 OpenAPI operations, 409/no-store và duplicate registration | [Kết quả](smoke-results.json), [Compose up](compose-up.log), [trạng thái](compose-ps.json), [backend log](backend-tail.log) |
| Teardown Compose riêng `byteme-g5ca-574910d` | **PASS**, không còn container, network hoặc volume của project | [Compose down](compose-down.log) |

Bản sao [smoke.py](smoke.py) giữ nguyên 16 assertion của script G5-CA cũ; chỉ đổi đường dẫn repo tương ứng thư mục evidence mới và trường `source_sha` sang commit mới, tránh ghi đè `smoke-results.json` lịch sử. Không sửa benchmark harness, workload, protocol hoặc acceptance threshold. Quét evidence mới không thấy PEM private key hoặc JWT/Bearer marker. [Manifest](CODE_FREEZE_CANDIDATE_MANIFEST.json) ghi checksum của log, XML ZIP, smoke JSON, build log và source tree.

## JAR ứng viên mới

- Build `mvnw.cmd -B -Dmaven.test.skip=true clean package`: **BUILD SUCCESS**, 71 source files; bước đóng gói bỏ chạy lại test vì full suite đã đạt trên cùng commit. [Build log](build.log).
- `target/application.jar`: **66.985.963 bytes**, SHA-256 **`145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`**. Bản sao ngoài Git tại `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G5-CA-CANDIDATE\574910d8f1f11c6100c225fd4fa6961e831b81e2\application.jar` có cùng checksum; thư mục ứng viên cũ được giữ nguyên.
- Docker Compose build JAR riêng từ cùng source, checksum `fd34cc1f5555aab8f728c1cd1d20fba6fc4a84c1970c486e43076ff20933eb60` theo [bản ghi](docker-jar-sha256.txt). Smoke chứng minh hành vi trên cùng source, không chứng minh byte identity với JAR ứng viên đã lưu.

**Kết luận:** toàn bộ gate G5-CA được yêu cầu trong lượt này đạt về kỹ thuật; ứng viên refreeze mới đã được chuẩn bị. **Chưa có formal approval của Hoàng, chưa nghiệm thu/công bố Code Freeze mới, chưa chuẩn bị bundle hoặc chạy Kaggle cho source mới.** Không commit kết quả G5-CA hoặc push.
