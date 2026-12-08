# G6-03 — Xác minh AFTER smoke trên Kaggle

## Evidence và tính toàn vẹn

- ZIP gốc: [g603-after-smoke-20261208T141856Z-evidence.zip](g603-after-smoke-20261208T141856Z-evidence.zip); run ID `g603-after-smoke-20261208T141856Z`, profile `smoke`, `official_benchmark=false`.
- SHA-256 đo trực tiếp tại local: `01cd67c9eae22a4bf9e9f2f4a7fbdb6ebd9f5b21ba45ad5c625d2f83b42ddb5c`, khớp checksum Kaggle do Huy cung cấp.
- [Validator G6-03](validate_smoke_zip.py) trả exit code 0 và `smoke_evidence_pass=true`; [kết quả máy đọc được](SMOKE_RUNTIME_REVIEW.json). ZIP qua CRC, không có tên entry trùng, và cả 42 entry được đối chiếu với `SHA256SUMS.txt`; danh sách checksum đầy đủ.
- Validator dùng comparator đã nghiệm thu khi khóa Intel BEFORE: Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, SHA-256 `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba`. Blob tại commit khóa baseline và HEAD khớp.

## Đối chiếu acceptance criteria G6-03

| Tiêu chí | Kết quả từ ZIP và validator |
| --- | --- |
| Frozen treatment và bundle | Source SHA `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, protocol baseline SHA, repository SHA khi đóng gói và bundle manifest SHA-256 đều khớp G6-01. Notebook đã chuẩn bị kiểm tra trực tiếp bytes JAR trước `run_smoke()`; ZIP lưu manifest và kết quả, không chứa chính JAR để đo lại độc lập từ ZIP. |
| Configuration/workload/schema | Configuration và workload hash khớp khóa G6-01/G6-02; bundle manifest và kiểm tra tĩnh G6-01 xác nhận schema không đổi. |
| W1/W2 | W1: 6/6 check và request, W2: 8/8; HTTP failure rate 0, response bất ngờ 0; raw k6 có dữ liệu. |
| W3 harness | Đủ ba scenario, mỗi scenario hai vòng, đủ response và trạng thái DB; `harness_valid=true`, không có vòng HTTP 5xx. Có một finding về diễn giải C4 ở dưới. |
| Dataset và reset | `initial`, `post_workload`, `after-reset` đều đạt mọi bất biến; hash initial = reset = `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`; `reset_matches_initial=true`. |
| Telemetry và log | W1/W2/W3 có lần lượt 12/12/6 mẫu, đủ backend/MySQL/driver và CPU/RSS; I/O thiếu được ghi trong sidecar. Có log JVM/GC, backend, MySQL và các mốc DB bắt buộc. |
| Cleanup và secret | Backend/MySQL đã dừng, runtime secret đã xóa, `cleanup.success=true`, không có lỗi cleanup hoặc secret-scan violation. |

Kết quả **PASS cho G6-03 smoke protocol và tính toàn vẹn evidence**. Đây không phải official AFTER run, không đo ngưỡng hiệu năng hay thay thế số vòng W3 chính thức.

## Tương thích runtime với Intel BEFORE

Comparator đã nghiệm thu chỉ báo **một mismatch**: `locks.dataset_sha256`. Giá trị BEFORE standard là `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, còn smoke AFTER là `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`. Khác biệt này đúng theo fixture profile `smoke`; không được diễn giải kết quả `comparable=false` thành lỗi phần cứng/toolchain. Cả 27 trường runtime còn lại trong 28 trường chờ ở G6-02 đều khớp Intel BEFORE: 16 trường phần cứng và 11 trường toolchain. Hai khóa configuration/workload đã khớp từ kiểm tra tĩnh. Dataset profile `standard` và checksum của nó chỉ có thể xác minh trong session official sau này; chưa được ghi PASS.

## Finding W3 C4 cần phân định trước đánh giá chính thức

Ở `admin_stock_vs_checkout` vòng 1, checkout trả `201`, admin update trả `409 CONCURRENT_UPDATE`, stock cuối là 7, một đơn hàng được commit với số lượng 3; không có HTTP 5xx. [W3 raw](g603-after-smoke-20261208T141856Z-evidence.zip) ghi `NON_SERIALIZABLE_FINAL_STOCK` vì harness hiện đặt tập stock hợp lệ `[17,20]` mỗi khi checkout trả `201`, không xét admin đã bị từ chối `409`. [Đặc tả C4 đã duyệt](../../implementation/G4-A_CONCURRENCY.md) cho phép một caller nhận `409`; [kế hoạch G5](../../../huyhoang/G5/02_CONCURRENCY_VERIFICATION_PLAN.md) ghi rõ admin `409` + checkout `201` → stock 7 là hợp lệ. Đây là sai lệch giữa quy tắc phân loại W3 và hợp đồng conflict đã nghiệm thu, **không đủ căn cứ kết luận application regression**. Giữ nguyên raw finding; không sửa harness, không loại vòng và không tự ghi C4 là 0 violation cho official evaluation.

Finding này không chặn acceptance của **smoke harness** theo protocol G2, vốn tách `harness_valid` khỏi correctness violation. Tuy nhiên, cần formal review và quyết định xử lý cách diễn giải C4 trước khi dùng `violation_rounds` làm kết luận đúng/sai của nhóm AFTER chính thức. Nếu không, tiêu chí C4 0/45 có nguy cơ bị báo FAIL sai. Mọi thay đổi protocol/harness về sau phải được review theo quy tắc comparability; báo cáo này không cho phép sửa âm thầm.

## Trạng thái và bước tiếp theo

- G6-03 đạt kỹ thuật ở phạm vi smoke; giữ `IN_PROGRESS` vì G6-01/02/03 chưa qua formal review và Git workflow. Không ghi approval của Hoàng.
- Bundle, frozen treatment, hardware và toolchain có đủ căn cứ để **chuẩn bị** official AFTER session. Trước khi mở G6-04 cần chốt formal review G6-01/02/03 và disposition của finding C4. Khi chạy profile `standard`, phải đối chiếu checksum dataset BEFORE và toàn bộ lock trên chính run manifest đó; smoke không thay bước này.
- Chưa chạy official benchmark hay triển khai G6-04 trong lần xác minh này.
