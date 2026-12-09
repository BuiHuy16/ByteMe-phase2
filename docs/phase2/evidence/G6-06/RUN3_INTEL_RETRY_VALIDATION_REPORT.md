# G6-06 — Xác minh attempt Run 3 Intel sau session mới

**Phân loại: `VALID`.** ZIP `g606-after-run3-20261208T164511Z` là attempt mới trên CPU Intel, cùng frozen treatment và các khóa của Intel BEFORE. Đây là **Intel AFTER run hợp lệ thứ ba**. [Attempt Run 3 AMD trước đó](RUN3_VALIDATION_REPORT.md) vẫn là `INCOMPATIBLE`, được bảo quản riêng và không bị thay thế hoặc cộng vào nhóm Intel. Đủ điều kiện **số lượng evidence** ≥3 Intel run `VALID` cùng source SHA; G6-09 chưa được thực hiện hoặc chốt nghiệm thu chính thức trong bước này.

## Integrity, provenance và official gates

| Mục | Kết quả |
| --- | --- |
| ZIP gốc | [g606-after-run3-20261208T164511Z-evidence.zip](g606-after-run3-20261208T164511Z-evidence.zip), SHA-256 đo trực tiếp `14a9a50805553bbe614274dfca2e7ec8a847287a92f8f959b84a0669ed3eaf7d`. |
| Integrity | CRC hợp lệ; 63 entry, 62 entry được xác minh từ `SHA256SUMS.txt`, không có entry thiếu/sai. G2.5 `aggregate_runs.load_evidence()` chấp nhận ZIP, official evidence, raw W1/W2, W3 và resource coverage. |
| Run/treatment | `official_benchmark=true`, profile `standard`, runner `status=PASS`, `error=null`. Frozen source SHA `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, protocol SHA `510f6415b6af535ceec77213f0b0c7d5082123f7`. `environment/bundle-manifest.json` trong ZIP có SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`; đo trực tiếp JAR được bảo quản trong AFTER bundle vẫn khớp. ZIP không chứa bytes JAR để đo lại từ ZIP; notebook kiểm tra JAR trước khi chạy. |
| Configuration/dataset | Configuration SHA-256 `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1`, workload SHA-256 `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f`. Dataset `standard` initial và ba reset cùng SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, đúng Intel BEFORE. |

`official/protocol-validation.json` xác nhận đúng 12 phase, warm-up tách khỏi metric, W1/W2 180 giây, W3 đủ 15 vòng mỗi scenario, `post_w1`/`post_w2`/`post_w3` đều `CONSISTENT`. W1 3.601/3.601 check đạt, không HTTP error/dropped iteration; W2/W3 harness và exit code đạt. Telemetry CPU/RSS đủ cho backend, MySQL, driver; I/O sidecar ghi không sẵn có. Cleanup dừng backend/MySQL, xóa runtime secret và secret scan không có vi phạm. Nhãn legacy runner `VALID_BASELINE_MEASUREMENT` chỉ xác nhận cấu trúc official measurement; phân loại `VALID` ở đây còn dựa trên comparator runtime.

Dùng **comparator repository G2.5 đã nghiệm thu**, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, đối chiếu run manifest mới với cả ba manifest trong [Intel BEFORE baseline đã khóa](../g2.5/2026-11-21/before-baseline-intel.json): cả ba lần đều `comparable=true`, `mismatches=[]`. CPU `Intel(R) Xeon(R) CPU @ 2.20GHz`; hardware/cgroup/image, Java 21.0.13, MySQL 8.4.13, k6 0.55.2, binary/libaio hash, configuration, workload và dataset `standard` đều qua comparator. Source/JAR khác BEFORE đúng treatment AFTER đã phê duyệt; không dùng comparator lịch sử trong bundle.

## W2: HTTP outcome, deadlock và checkout latency

| Chỉ số | Attempt Intel mới |
| --- | ---: |
| Tổng request / iteration | 48.099 / 12.033 |
| Check đạt / thất bại | 48.088 / 11 |
| HTTP 200 / 201 / 409 / 5xx | 36.066 / 12.022 / 11 / 0 |
| Error rate toàn W2 | `11/48.099 = 0,0002286949832636853` = **0,022869%** |
| Business rejection / server error / dropped iteration | 11 / 0 / 0 |
| Checkout p95 / p99 | **68,685 / 99,404 ms** trên 12.022 request checkout; 0 checkout error |

Cả 11 response lỗi trong `w2/raw.json` là `cart_add`, `POST /api/cart/items`, HTTP 409. `logs/backend.log` ghi đúng 11 sự kiện `Deadlock found when trying to get lock` tại endpoint này trong cửa sổ W2 16:51:30–16:54:34 UTC, tương ứng về thời điểm với các 409. Raw k6 không có response body W2, nên không suy đoán lock graph. W2 outcome `HTTP_OR_PERFORMANCE_FAILURE` là **kết quả ứng dụng được đo**, không phải lỗi integrity/protocol của run. Không xóa hoặc loại 11 conflict khi đánh giá sau.

Checkout p95/p99 **vượt** ngưỡng theo dõi G4-A 52,591/76,844 ms; throughput/request count W2 cũng thấp hơn Run 1/2. Đây là finding hiệu năng cần giữ cho đánh giá định lượng theo từng run, **không tự biến run thành `INVALID`** và không thể kết luận nguyên nhân từ một mình ZIP này. Không gộp request của các run để tính percentile.

## W3 và quy tắc C4 bổ sung

| Scenario | Raw harness | HTTP outcome và trạng thái DB |
| --- | --- | --- |
| C1 `same_food_checkout` | 15/15 vòng; 0 violation, 0 server-error | 8 cặp `(201, 409 CONCURRENT_UPDATE)`, 7 cặp `(409 CONCURRENT_UPDATE, 201)`; mỗi vòng một order số lượng 7, stock 3, còn một cart item. |
| C2 `same_cart_checkout` | 15/15 vòng; 0 violation, 0 server-error | 10 cặp `(409 CONCURRENT_UPDATE, 201)`, 5 cặp `(201, 409 CONCURRENT_UPDATE)`; mỗi vòng một order số lượng 2, stock 8, cart rỗng. |
| C4 `admin_stock_vs_checkout` | 15/15 vòng; **0 raw violation**, 0 server-error | Vòng 1 checkout `201`/admin `200`, một order số lượng 3, cart rỗng, stock 20: hợp lệ. Vòng 2–15 checkout `409 CONCURRENT_UPDATE`/admin `200`, không order, cart còn mục, stock 20: conflict hợp lệ. |

Đối chiếu đủ 15 vòng C4 theo [quy tắc bổ sung đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) trên HTTP outcome và DB: **0/15 vi phạm sau phân định**, bằng raw count. Không đổi raw evidence, harness hay ngưỡng 0/45.

## Bốn attempt và nhóm Intel hợp lệ

| Attempt | CPU / phân loại | C1 raw | C2 raw | C4 raw | C4 sau phân định | Server-error rounds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Run 1](../G6-04/RUN1_VALIDATION_REPORT.md) | Intel / `VALID` | 0/15 | 0/15 | 0/15 | 0/15 | 0 |
| [Run 2](../G6-05/RUN2_VALIDATION_REPORT.md) | Intel / `VALID` | 0/15 | 0/15 | 0/15 | 0/15 | 0 |
| [Run 3 AMD trước](RUN3_VALIDATION_REPORT.md) | AMD / `INCOMPATIBLE` | 0/15 | 0/15 | 2/15 | 0/15 | 0 |
| Run 3 Intel mới | Intel / `VALID` | 0/15 | 0/15 | 0/15 | 0/15 | 0 |

**Nhóm Intel AFTER hiện có 3 run `VALID` cùng frozen SHA**, đủ số lượng dữ liệu tối thiểu ≥3 theo tiêu chí G6-09; C1/C2/C4 mỗi scenario có 45/45 vòng Intel, 0 raw violation và 0 server-error. C4 sau phân định cũng **0/45**. Attempt AMD được giữ riêng, không cộng vào mẫu hoặc aggregate. Đây là kết quả kiểm tra sơ bộ số run và W3; **chưa thực hiện/chốt task G6-09** hoặc aggregate/đánh giá định lượng. G6-06 đạt technical acceptance cho attempt Intel mới đã lưu và phân loại, nhưng tracker giữ `IN_PROGRESS` đến công bố/review theo Git workflow; không ghi approval của Hoàng.
