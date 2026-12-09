# G6-04 — Xác minh official AFTER Run 1

**Kết luận: `VALID` — một phép đo official AFTER hợp lệ và tương thích Intel BEFORE.** Đây là run đầu tiên, chưa đủ minimum gate ≥3 run của G6-09. `PASS` của runner xác nhận protocol/evidence hợp lệ; W2 vẫn có lỗi outcome ứng dụng, phải giữ trong phép đo và đánh giá sau. Không chạy lại benchmark trong lần xác minh này.

## Danh tính, integrity và frozen treatment

| Mục | Kết quả |
| --- | --- |
| ZIP gốc | [g604-after-run1-20261208T145307Z-evidence.zip](g604-after-run1-20261208T145307Z-evidence.zip), SHA-256 đo trực tiếp `d2312d0ece85cf1fd445499aa9770ac283e373105bcbc4be82bed92a46ad56ef` |
| Run manifest | `g604-after-run1-20261208T145307Z`; `official_benchmark=true`, profile `standard`, runner `status=PASS`, `error=null`. Trường legacy `classification=VALID_BASELINE_MEASUREMENT` là nhãn của G2.5 runner; đây vẫn là AFTER treatment. |
| ZIP integrity | CRC hợp lệ, 64 entry, 63 entry được xác minh qua `SHA256SUMS.txt`, không có entry thiếu hoặc checksum sai. G2.5 `aggregate_runs.load_evidence()` chấp nhận toàn bộ official evidence, raw W1/W2, W3 và resource coverage. |
| Frozen source/JAR | Source `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` trong run manifest khớp G5-07/G6-01. Đo lại trực tiếp JAR và bundle manifest đã bảo quản cho đúng hash trên và `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`; ZIP chứa bản manifest bundle cùng danh tính. Notebook kiểm tra trực tiếp bytes JAR trước khi chạy; ZIP không chứa JAR để đo lại độc lập từ ZIP. |
| Dataset `standard` | Initial và cả ba reset cùng SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, khớp Intel BEFORE. `post_w1`, `post_w2`, `post_w3` đều `CONSISTENT`. |

## Official benchmark gates và comparability

- [Official result trong ZIP](g604-after-run1-20261208T145307Z-evidence.zip) và `official/protocol-validation.json` ghi đúng thứ tự 12 phase: prepare standard → warm-up → W1 → post W1 → reset → W2 → post W2 → reset → W3 → post W3 → cooldown → final reset. Warm-up 60 giây read-only, tách khỏi metric chính; W1/W2 mỗi workload 180 giây; W3 đủ 15 vòng/scenario; cooldown 30 giây. Execution plan giữ rate W1 10/5/5 RPS, W2 10 VU, page size 20.
- W1 có 3.603/3.603 check/request đạt, 0 lỗi HTTP/ứng dụng, 0 dropped iteration. W2 có 63.808 request, 15.958 iteration, 63.800 check đạt và 8 check thất bại; `harness_valid=true`, exit code 0. W2 được ghi đúng `HTTP_OR_PERFORMANCE_FAILURE` như **outcome ứng dụng**, không phải lỗi cấu trúc của run.
- W3 cả ba scenario có 15/15 vòng, đủ raw response và trạng thái cuối. C1/C2/C4 đều 0 raw invariant violation và 0 server-error round. Telemetry CPU/RSS có đủ backend/MySQL/driver, sidecar ghi I/O không sẵn có; log JVM/GC, backend, MySQL và DB snapshots tồn tại. Cleanup dừng backend/MySQL, xóa secret và quét secret đạt.
- Dùng **comparator repository đã nghiệm thu ở G2.5**, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, đối chiếu run manifest này với manifest run Intel BEFORE được baseline khóa. Kết quả `comparable=true`, `mismatches=[]`; source/JAR khác nhau đúng treatment đã duyệt. Phần cứng Intel, cgroup, OS/image, Java 21.0.13, MySQL 8.4.13, k6 0.55.2, binary/libaio hash, configuration, workload và dataset `standard` đều qua comparator. Không dùng comparator lịch sử trong bundle.

## Phân tích W2 `HTTP_OR_PERFORMANCE_FAILURE`

`w2/raw.json` ghi **8** request `POST /api/cart/items` (`operation=cart_add`) trả HTTP **409**, tại khoảng 14:59:33–15:02:06 UTC; 15.950 request `cart_add` khác trả 200. `w2/summary.json` và `w2/validation.json` khớp: 8 `checks_failed`, 8 `unexpected_responses`, 8 `business_rejections`, 0 `server_errors`, `http_failure_rate=0.00012537612838515547` trên toàn bộ 63.808 request. Riêng `cart_add`: 8/15.958, khoảng 0,0501%.

`logs/backend.log` ghi tám sự kiện MySQL/Hibernate **“Deadlock found when trying to get lock”** tương ứng về thời gian, đều tại `/api/cart/items`; `GlobalErrors` ánh xạ thành conflict `409 CONCURRENT_UPDATE`. Raw k6 không lưu body của tám response, nên cặp status/log theo timestamp là căn cứ xác định nguyên nhân; không suy đoán sâu hơn về lock graph từ log này. Không có HTTP 5xx hoặc lỗi ở `cart_update`, `checkout`, `cancel`. W2 checkout p95 `50.716 ms` và p99 `71.740 ms`, thấp hơn ngưỡng G4-A `52.591 ms` và `76.844 ms` cho riêng checkout. Nhãn gộp `HTTP_OR_PERFORMANCE_FAILURE` ở Run 1 được kích hoạt bởi 8 HTTP/business rejections; không có bằng chứng trong run này rằng ngưỡng latency checkout bị vượt. Các lỗi này là finding ứng dụng/contended workload có thật, không được đổi thành `INVALID` hoặc loại khỏi thống kê để đạt màu xanh.

## W3 và quy tắc C4 bổ sung

| Scenario | Raw 15 vòng | Đối chiếu outcome/DB |
| --- | --- | --- |
| C1 `same_food_checkout` | 0 violation, 0 server-error; 11 cặp `(409,201)`, 4 cặp `(201,409)` | Mỗi vòng có một order số lượng 7, stock 3, cart bên thua còn một mục; không oversell quan sát được. Client barrier không chứng minh transaction overlap bên trong DB. |
| C2 `same_cart_checkout` | 0 violation, 0 server-error; 9 cặp `(409,201)`, 6 cặp `(201,409)` | Mỗi vòng có một order số lượng 2, stock 8, cart rỗng; không double consumption quan sát được. |
| C4 `admin_stock_vs_checkout` | 0 violation, 0 server-error; 14 cặp `(409,200)` và 1 cặp `(201,200)` | Với 14 vòng checkout `409`/admin `200`: không có order mới, stock 20, cart còn mục. Vòng cả hai thành công: một order số lượng 3, stock 20, cart rỗng; hợp lệ khi checkout commit trước admin gán 20. [Quy tắc C4 bổ sung](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) cũng cho **0 vi phạm**; không cần điều chỉnh bất kỳ raw label nào. |

Vòng C4 false positive của **smoke G6-03** là evidence riêng, không xuất hiện trong official Run 1. Ngưỡng C4 0/45 chỉ có thể kết luận sau tối thiểu ba run Intel hợp lệ cùng treatment; hiện có 0/15 ở Run 1. Không suy ra cải thiện định lượng toàn nhóm từ một run.

## Phân loại và điều kiện chuyển tiếp

**Phân loại `VALID`**, không phải `INVALID` hay `INCOMPATIBLE`: ZIP/protocol/telemetry/reset/cleanup hợp lệ và comparator Intel không có mismatch. W2 có tám conflict 409 là outcome ứng dụng được đo, không làm run mất hiệu lực; giữ nguyên cả tám trong mọi đánh giá sau. G6-04 hoàn tất **technical acceptance** theo tiêu chí một attempt được thực hiện, evidence được lưu và phân loại, nhưng tracker giữ `IN_PROGRESS` cho đến khi công bố/review theo Git workflow; không ghi approval của Hoàng.

G6-05 cần một **session Kaggle mới**, cùng frozen source/JAR, bundle, toolchain, profile `standard`, protocol và comparator; lưu cả ZIP khi thất bại. G6-05 phụ thuộc G6-03 theo tracker. Huy đã cho phép chuyển tiếp riêng G6-04 trước formal review; để bắt đầu G6-05 cần formal review/acceptance còn chờ hoặc quyết định chuyển tiếp tương ứng của Huy. Không chạy lại Run 1 chỉ để xóa tám 409. Run 2/3 và G6-09 mới quyết định minimum group; W2 finding cần được theo dõi, không sửa production/harness hoặc đổi ngưỡng trong lúc đo.
