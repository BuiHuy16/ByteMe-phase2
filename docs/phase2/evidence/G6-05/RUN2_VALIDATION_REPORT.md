# G6-05 — Xác minh official AFTER Run 2

**Kết luận kỹ thuật: `VALID`.** Run 2 là phép đo official AFTER thứ hai hợp lệ, tương thích với baseline Intel BEFORE đã khóa. Cùng với [Run 1 `VALID`](../G6-04/RUN1_VALIDATION_REPORT.md), hiện có **2/3 run Intel AFTER hợp lệ** theo minimum gate; G6-09 chưa thể kết luận `PASS`. Không chạy lại benchmark trong lần xác minh này.

## Danh tính, integrity và khóa thực nghiệm

| Mục | Kết quả |
| --- | --- |
| ZIP gốc | [g605-after-run2-20261208T155303Z-evidence.zip](g605-after-run2-20261208T155303Z-evidence.zip), SHA-256 đo trực tiếp `66fe926471708707257988d63f4e0982391b0e15d9fc2b20357381f4cfb9bbf6`. ZIP ban đầu được đặt trong G6-04; chuyển nguyên bytes sang G6-05, checksum trước/sau giống nhau. |
| Integrity | CRC hợp lệ; 63 entry, 62 entry được xác minh từ `SHA256SUMS.txt`, không có entry thiếu/sai. `aggregate_runs.load_evidence()` của G2.5 chấp nhận official evidence, raw W1/W2, W3 và resource coverage. |
| Run | `g605-after-run2-20261208T155303Z`; `official_benchmark=true`, profile `standard`, runner `status=PASS`, `error=null`. Nhãn legacy `VALID_BASELINE_MEASUREMENT` do G2.5 runner xuất ra không đổi treatment AFTER. |
| Frozen treatment | Run manifest ghi source SHA `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, protocol SHA `510f6415b6af535ceec77213f0b0c7d5082123f7`. `environment/bundle-manifest.json` trong ZIP có SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`, đúng G6-01. Đo trực tiếp bản `application.jar` được bảo quản trong AFTER bundle cho SHA-256 khớp. ZIP không chứa JAR để đo lại từ chính ZIP; notebook kiểm tra bytes JAR trước khi chạy. |
| Dataset | Initial và cả ba reset đều có SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, đúng profile `standard` của Intel BEFORE. `post_w1`, `post_w2`, `post_w3` đều `CONSISTENT`. |

## Official gates và tương thích Intel BEFORE

- `official/protocol-validation.json` xác nhận đúng 12 phase từ prepare `standard` đến final reset; warm-up 60 giây tách khỏi metric chính, W1/W2 180 giây, W3 15 vòng/scenario, cooldown 30 giây. Execution plan giữ W1 10/5/5 RPS, page size 20, W2 10 VU. W1 có 3.602/3.602 check đạt, không có lỗi HTTP, dropped iteration hoặc harness error. W2/W3 harness hợp lệ và exit code 0. Resource telemetry CPU/RSS đủ cho backend, MySQL, driver; I/O sidecar ghi không sẵn có. Cleanup dừng backend/MySQL, xóa runtime secret và quét secret đạt.
- Dùng **comparator repository G2.5 đã nghiệm thu**, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, đối chiếu run manifest với run Intel BEFORE `g25-before-20261121T103301Z` thuộc [baseline đã khóa](../g2.5/2026-11-21/before-baseline-intel.json): `comparable=true`, `mismatches=[]`. Các trường phần cứng Intel/cgroup/image, Java 21.0.13, MySQL 8.4.13, k6 0.55.2, binary/libaio hash, configuration, workload và dataset `standard` khớp theo quy tắc comparator. Source/JAR khác BEFORE đúng treatment AFTER được phê duyệt; không dùng comparator lịch sử trong bundle.

## W2: HTTP outcome, deadlock và checkout latency

| Chỉ số | Run 2 |
| --- | ---: |
| Tổng request / iteration | 71.029 / 17.761 |
| Check đạt / thất bại | 71.024 / 5 |
| HTTP 200 / 201 / 409 / 5xx | 53.268 / 17.756 / 5 / 0 |
| Error rate trên toàn W2 | `5/71.029 = 0,00007039378282110124` = **0,007039%** |
| Business rejection / server error / dropped iteration | 5 / 0 / 0 |
| Checkout p95 / p99 | **50,297 / 75,608 ms** trên 17.756 request checkout; 0 checkout error |

Cả năm request lỗi trong `w2/raw.json` là `cart_add`, `POST /api/cart/items`, HTTP 409. `w2/summary.json` và `w2/validation.json` khớp năm `unexpected_responses`, năm `business_rejections`, không có HTTP 5xx. `logs/backend.log` ghi năm sự kiện `Deadlock found when trying to get lock` tại `/api/cart/items` trong pha W2, cùng thời điểm với các 409; `GlobalErrors` ánh xạ thành conflict. Raw k6 không lưu response body của W2, vì vậy kết luận nguyên nhân dựa trên status, endpoint và log đồng thời, không suy đoán lock graph. Outcome W2 là `HTTP_OR_PERFORMANCE_FAILURE` do HTTP/business rejections; đây là kết quả ứng dụng được giữ trong run hợp lệ. Checkout p95/p99 thấp hơn ngưỡng G4-A đang theo dõi **52,591 / 76,844 ms**. Deadlock cùng endpoint đã xuất hiện ở cả ba Intel BEFORE run được khóa và ở AFTER Run 1; năm conflict của Run 2 không bị loại khỏi thống kê.

## W3: C1/C2/C4

| Scenario | Raw harness | HTTP outcome và trạng thái DB sau mỗi vòng |
| --- | --- | --- |
| C1 `same_food_checkout` | 15/15 vòng; 0 violation, 0 server-error | 11 cặp `(409 CONCURRENT_UPDATE, 201)`, 4 cặp `(201, 409 CONCURRENT_UPDATE)`. Mỗi vòng một order số lượng 7, stock 3, còn một cart item; không quan sát oversell. |
| C2 `same_cart_checkout` | 15/15 vòng; 0 violation, 0 server-error | 6 cặp `(409 CONCURRENT_UPDATE, 201)`, 9 cặp `(201, 409 CONCURRENT_UPDATE)`. Mỗi vòng một order số lượng 2, stock 8, cart rỗng; không quan sát double consumption. |
| C4 `admin_stock_vs_checkout` | 15/15 vòng; **0 raw violation**, 0 server-error | Vòng 1: checkout `201`, admin `200`, một order số lượng 3, cart rỗng, stock 20 — hợp lệ khi checkout commit trước admin. Vòng 2–15: checkout `409 CONCURRENT_UPDATE`, admin `200`, không có order mới, cart còn mục, stock 20 — conflict hợp lệ. |

Áp dụng [quy tắc C4 bổ sung đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) đồng thời trên HTTP outcome và DB: **0/15 vi phạm sau phân định**, bằng raw count; không có vòng nào cần đổi nhãn hoặc bỏ khỏi mẫu. Quy tắc giữ nguyên ngưỡng 0/45 và áp dụng nhất quán cho BEFORE/AFTER. Hai run AFTER hiện có C4 raw **0/30** và sau phân định **0/30**; chưa đủ 45 vòng của minimum ba run. Client barrier không chứng minh transaction overlap bên trong DB.

## Phân loại và trạng thái nghiệm thu

Run 2 là **`VALID`**: ZIP, official protocol, reset, telemetry, cleanup và runtime comparator đều đạt. Năm HTTP 409 W2 là application outcome được giữ nguyên, không biến run thành `INVALID` hoặc `INCOMPATIBLE`. G6-05 đạt technical acceptance cho một official attempt đã thực hiện, evidence đã lưu và phân loại; tracker vẫn `IN_PROGRESS` tới khi công bố/review theo Git workflow. Chưa ghi approval của Hoàng. Hiện có **2 Intel AFTER run `VALID` / tối thiểu 3**; minimum-run gate của G6-09 còn thiếu ít nhất một run hợp lệ, chưa có aggregate hay kết luận định lượng toàn nhóm.
