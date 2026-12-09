# G6-06 — Xác minh official AFTER Run 3

**Phân loại: `INCOMPATIBLE` với nhóm Intel BEFORE đã khóa.** Run 3 có ZIP và official protocol hợp lệ, nhưng runtime là **AMD EPYC 7B12**, còn baseline dùng **Intel(R) Xeon(R) CPU @ 2.20GHz**. Comparator G2.5 từ chối phép so sánh tại `hardware.cpu_model`. Giữ nguyên evidence Run 3; không đưa số đo của run này vào nhóm Intel AFTER hoặc tính nó là run hợp lệ cho minimum gate G6-09. Không chạy lại benchmark trong lần xác minh này.

## Integrity, provenance và official gates

| Mục | Kết quả |
| --- | --- |
| ZIP gốc | [g606-after-run3-20261208T162726Z-evidence.zip](g606-after-run3-20261208T162726Z-evidence.zip), SHA-256 đo trực tiếp `aa48289baf6a5d54ccd055ac6d408573f0cfd463b23aa66a2007bd962447dcb1`. |
| Integrity | CRC hợp lệ; 63 entry, 62 entry được xác minh qua `SHA256SUMS.txt`, không có entry thiếu/sai. `aggregate_runs.load_evidence()` của G2.5 chấp nhận ZIP, raw W1/W2, W3 và resource coverage. |
| Frozen treatment | Run manifest ghi source SHA `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, protocol SHA `510f6415b6af535ceec77213f0b0c7d5082123f7`. Manifest bundle trong ZIP có SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`; đo trực tiếp JAR trong AFTER bundle đã bảo quản cũng cho checksum đúng. ZIP không chứa bytes JAR để đo lại từ ZIP; notebook kiểm tra JAR trước khi chạy. |
| Configuration/dataset | Configuration SHA-256 `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1`; workload SHA-256 `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f`. Dataset `standard` initial và cả ba reset cùng SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, khớp Intel BEFORE. |
| Official runner | `official_benchmark=true`, profile `standard`, `status=PASS`, `error=null`, protocol `harness_valid=true`. Nhãn legacy `classification=VALID_BASELINE_MEASUREMENT` của G2.5 runner chỉ nói phép chạy đầy đủ; **không thay thế** phân loại runtime compatibility. |

`official/protocol-validation.json` ghi đúng 12 phase, warm-up tách metric, W1/W2 180 giây, W3 15 vòng mỗi scenario, cả ba kiểm tra post-workload `CONSISTENT`. W1 có 3.603/3.603 check đạt; W2/W3 harness và exit code đạt. Telemetry CPU/RSS đủ cho backend, MySQL, driver; I/O sidecar ghi không sẵn có. Cleanup dừng backend/MySQL, xóa runtime secret và quét secret không có vi phạm.

Dùng **comparator repository G2.5 đã nghiệm thu**, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, đối chiếu run manifest với từng manifest thuộc [ba Intel BEFORE run đã khóa](../g2.5/2026-11-21/before-baseline-intel.json): cả ba lần đều `comparable=false`, mismatch duy nhất là `hardware.cpu_model` (`Intel(R) Xeon(R) CPU @ 2.20GHz` → `AMD EPYC 7B12`). Hardware CPU là khóa thực nghiệm bắt buộc; các trường còn lại không có mismatch theo comparator. Vì vậy phân loại **`INCOMPATIBLE`**, không phải `INVALID` do thiếu/hỏng evidence. Runner `PASS` không biến run AMD thành Intel comparable.

## W2: outcome quan sát của Run 3, không thuộc mẫu Intel

| Chỉ số | Run 3 AMD |
| --- | ---: |
| Tổng request / iteration | 70.808 / 17.714 |
| Check đạt / thất bại | 70.792 / 16 |
| HTTP 200 / 201 / 409 / 5xx | 53.094 / 17.698 / 16 / 0 |
| Error rate toàn W2 | `16/70.808 = 0,00022596316800361542` = **0,022596%** |
| Business rejection / server error / dropped iteration | 16 / 0 / 0 |
| Checkout p95 / p99 | **39,588 / 56,852 ms** trên 17.698 request checkout; 0 checkout error |

Cả 16 phản hồi lỗi trong `w2/raw.json` là `cart_add`, `POST /api/cart/items`, HTTP 409. Backend log có 16 sự kiện `Deadlock found when trying to get lock` tại `/api/cart/items` trong cửa sổ W2 (16:33:07–16:36:10 UTC), khớp về endpoint và thời điểm với các 409; không có HTTP 5xx. Raw k6 không lưu response body, nên không suy đoán lock graph từ log. W2 outcome `HTTP_OR_PERFORMANCE_FAILURE` là kết quả ứng dụng được giữ trong ZIP. Checkout p95/p99 dưới ngưỡng theo dõi G4-A 52,591/76,844 ms, nhưng **không so sánh hiệu năng Run 3 AMD với Intel BEFORE/AFTER**.

## W3: C1/C2/C4 và quy tắc C4 bổ sung

| Scenario | Raw harness | Outcome và DB của Run 3 AMD |
| --- | --- | --- |
| C1 `same_food_checkout` | 15/15 vòng; 0 violation, 0 server-error | 10 cặp `(201, 409 CONCURRENT_UPDATE)`, 5 cặp `(409 CONCURRENT_UPDATE, 201)`; mỗi vòng một order số lượng 7, stock 3, còn một cart item. |
| C2 `same_cart_checkout` | 15/15 vòng; 0 violation, 0 server-error | 10 cặp `(201, 409 CONCURRENT_UPDATE)`, 5 cặp `(409 CONCURRENT_UPDATE, 201)`; mỗi vòng một order số lượng 2, stock 8, cart rỗng. |
| C4 `admin_stock_vs_checkout` | 15/15 vòng; **2 raw violation** tại vòng 2 và 5, 0 server-error | Vòng 1 checkout `201`/admin `200`, một order số lượng 3, cart rỗng, stock 20: hợp lệ. Mười hai vòng checkout `409 CONCURRENT_UPDATE`/admin `200`, không order, cart còn mục, stock 20: hợp lệ. Vòng 2 và 5 checkout `201`/admin `409 CONCURRENT_UPDATE`, một order số lượng 3, cart rỗng, stock 7: hợp lệ theo quy tắc bổ sung. |

Áp dụng [quy tắc C4 bổ sung đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) trên HTTP outcome **và** DB: Run 3 có **2/15 raw violation**, **0/15 vi phạm sau phân định**. Hai nhãn `NON_SERIALIZABLE_FINAL_STOCK` ở vòng 2 và 5 là false positive của phép kiểm tra stock riêng lẻ trong trường hợp admin 409 không commit. Giữ nguyên `w3/result.json`, `w3/validation.json` và hai raw label; kết luận bổ sung chỉ ở báo cáo. Run này không được dùng để đóng ngưỡng C4 0/45 của nhóm Intel vì CPU không tương thích.

## Tổng hợp sơ bộ ba attempt và minimum gate

| Attempt AFTER | CPU / phân loại | C1 raw violation | C2 raw violation | C4 raw violation | C4 sau phân định | Server-error rounds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Run 1](../G6-04/RUN1_VALIDATION_REPORT.md) | Intel / `VALID` | 0/15 | 0/15 | 0/15 | 0/15 | 0 |
| [Run 2](../G6-05/RUN2_VALIDATION_REPORT.md) | Intel / `VALID` | 0/15 | 0/15 | 0/15 | 0/15 | 0 |
| Run 3 | AMD / `INCOMPATIBLE` | 0/15 | 0/15 | 2/15 | 0/15 | 0 |

**Nhóm Intel AFTER hợp lệ hiện có 2 run, không phải 3.** C1/C2/C4 mỗi scenario mới có **30/45 vòng Intel hợp lệ**; C4 raw và sau phân định đều 0/30 trên nhóm này. Run 3 AMD là evidence riêng, không cộng vào 0/45, không trộn CPU để lập aggregate. Vì vậy điều kiện dữ liệu tối thiểu **≥3 run Intel `VALID` cùng frozen SHA của G6-09 chưa đạt**; quyết định chính thức G6-09 và phương án chạy bù thuộc task sau, chưa triển khai ở đây. G6-06 đạt phần kỹ thuật của tiêu chí một attempt đã thực hiện, lưu evidence và phân loại, nhưng tracker giữ `IN_PROGRESS` cho tới công bố/review theo Git workflow; không ghi approval của Hoàng.
