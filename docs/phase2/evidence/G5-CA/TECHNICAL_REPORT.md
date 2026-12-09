# G5-CA — Báo cáo hồi quy tích hợp và ứng viên đóng băng lại mã nguồn

**Ngày 09/12/2026 (Asia/Saigon).** Người phụ trách: Bùi Công Huy. Người thẩm định chính thức: Nguyễn Văn Huy Hoàng, **chưa thẩm định tại thời điểm lập báo cáo**. Trạng thái: các cổng kỹ thuật đã chạy `PASS`; JAR và manifest là **ứng viên Code Freeze**, chưa được nghiệm thu hoặc dùng làm phiên bản đánh giá chính thức cho G6-CA.

## Định danh và phạm vi

- Nhánh `feature/g4-a-cart-concurrency`, HEAD `778395f288bf47a2e5c1a0e6674346190cfc5afd` là commit G4-CA. Trước và sau các gate G5-CA, không có diff tracked ở `src/main`, `src/test`, `pom.xml`, `Dockerfile`, `compose.yaml`. Source/test tree lần lượt `4f4ba403db73ebee87e01cd23c04e77bc403fab2` và `b94da04f38e4f6028d7e99de48d1c48d4b6e2421`.
- Chủ dự án cho phép chuyển tiếp G5-CA dựa trên kết quả kỹ thuật `PASS` của G4-CA, dù điều kiện thẩm định/merge thông thường trong tracker còn chờ. Quyết định này chỉ mở công việc kỹ thuật; không ghi nhận Hoàng đã phê duyệt, không đổi G4-CA hay G5-CA thành `DONE`.
- Treatment frozen cũ vẫn là source `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, theo [manifest G5-07](../G5-07/CODE_FREEZE_MANIFEST.json). Không sửa manifest, JAR, ZIP, aggregate hay evidence cũ.

## Các cổng kiểm chứng đã thực hiện

| Cổng kiểm chứng | Kết quả | Bằng chứng |
|---|---|---|
| Full Maven regression trên source mới | **280/280 PASS**, 0 failure/error/skip, `BUILD SUCCESS`; 22 Surefire XML | [Log](full-regression.log), [XML ZIP](surefire-xml.zip) |
| ADR-001 và G4-CA | `CartMutationConcurrencyIntegrationTest` 5/5, `OrderConcurrencyIntegrationTest` 61/61, `RepositoryNowaitIntegrationTest` 4/4; [G4-CA targeted](../G4-CA/TECHNICAL_REVIEW.md) có 225/225 vòng overlap, 0 lost 2xx/5xx | XML ZIP và G4-CA evidence |
| ADR-002/003/004 cùng integration/security | `OrderQueryCountIntegrationTest`, `ArchitectureTest` 7/7, `AuthIntegrationTest` 8/8, `FailClosedAuthorizationTest` 82/82, `FoodCartSecurityTest` 9/9 và các suite còn lại đều nằm trong 280 test đạt | XML ZIP |
| Docker/API/OpenAPI smoke cùng source | Compose build/start đạt, MySQL `healthy`, backend UID `10001:10001`; **16/16 PASS**, gồm public/protected route, 18 OpenAPI operations, contract 409/no-store và duplicate registration | [Compose up](compose-up.log), [trạng thái](compose-ps.json), [backend log](backend-tail.log), [assertion JSON](smoke-results.json) |
| Teardown | `docker compose -p byteme-g5ca-20261209 down -v --remove-orphans` đạt; kiểm tra sau đó: 0 container, 0 volume, 0 network của project | [Compose down](compose-down.log) |

Full regression log SHA-256 `a9f2a478a8437dbcf1a22bac456638e4d0374b5e05a00a644d90aa806d01195c`; ZIP XML SHA-256 `aa5add3f0771cb7734fab6dbbe52702e89eded590aff96052aa76a2800df6bf6`. XML được kiểm riêng: 22 suite, tổng 280 test, 0 failure/error/skip. Smoke JSON ghi 16 pass, 0 fail. Quét evidence mới không thấy PEM private-key header, Bearer JWT marker hoặc chuỗi password mặc định đã kiểm.

Các test chứng minh regression/correctness và API contract trong điều kiện đã dựng. Không có official W2 hoặc phép đo p95/p99 mới ở G5-CA; vì vậy chưa kết luận lock mới đã loại deadlock `cart_add` W2 hoặc đạt latency guard trên benchmark. 409 do tranh chấp trong targeted G4-CA là request bị reject/rollback hợp lệ theo DB state; không phải lost update 2xx. Finding W2 và root cause chưa đủ trace vẫn là giới hạn phải đánh giá riêng trên treatment mới khi được phép.

## Ứng viên Code Freeze mới

- Build từ HEAD bằng `.\mvnw.cmd -B '-Dmaven.test.skip=true' clean package`: **BUILD SUCCESS**, 71 source files, Spring Boot repackaged JAR. Bỏ thực thi test ở bước đóng gói vì full suite đã đạt trước đó trên cùng source. [Build log](build.log) SHA-256 `342d4059abbe08dbc74c39caa1764bd17b405da1736633f55f24e3975a4ee56a`.
- `target/application.jar`: **66,985,922 bytes**, SHA-256 **`da00132eea2da780039bcdc034371b06b94a4c9e03c492c692cd899482dd2104`**. Bản sao ngoài Git tại `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G5-CA-CANDIDATE\778395f288bf47a2e5c1a0e6674346190cfc5afd\application.jar`; checksum nguồn và bản sao trùng khớp. [Candidate manifest](CODE_FREEZE_CANDIDATE_MANIFEST.json) ghi toàn bộ source/build/test/deployment identity.
- Docker smoke dùng JAR do Compose build độc lập từ cùng source; chưa chứng minh checksum của JAR trong image trùng JAR ứng viên lưu ngoài repo. Khi có quyết định freeze chính thức và chuẩn bị G6-CA, phải dùng đúng JAR đã lưu với SHA-256 trên, hoặc đo/đối chiếu binary khác theo quy trình. Không dùng checksum của treatment cũ cho source mới.

**Kết luận tại thời điểm lập báo cáo:** các cổng G5-CA hiện có đạt về kỹ thuật, không phát hiện lỗi hồi quy. Ứng viên đóng băng lại mã nguồn đã chuẩn bị nhưng **Code Freeze mới chưa được Hoàng nghiệm thu, chưa được công bố/merge**, và G6-CA chưa bắt đầu. Không sửa mã nguồn production, harness, giao thức benchmark hay bằng chứng thô; không commit/push G5-CA.
