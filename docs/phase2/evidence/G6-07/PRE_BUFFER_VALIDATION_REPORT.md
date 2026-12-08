# G6-07 — Xác minh các official AFTER run trước giai đoạn chạy bù

**Kết luận kỹ thuật:** đã có **3 Intel AFTER run `VALID`** cùng frozen source/JAR; **thiếu 0 run Intel** để đạt mức số lượng tối thiểu ≥3. Bốn attempt được phân loại và giữ riêng: Run 1 Intel `VALID`, Run 2 Intel `VALID`, attempt Run 3 đầu tiên AMD `INCOMPATIBLE`, attempt Run 3 mới Intel `VALID`. Không cần chạy bù chỉ để đạt số lượng tối thiểu. Đây là kết luận G6-07 về evidence hiện có; **G6-09 chưa thực hiện/chốt minimum gate `PASS`**, và chưa lập aggregate hoặc phân tích định lượng BEFORE/AFTER.

## Căn cứ nghiệm thu và danh tính nhóm Intel

| Run Intel được chọn | ZIP SHA-256 đo trực tiếp | Integrity | Official / comparator | Kết quả |
| --- | --- | --- | --- | --- |
| [G6-04 Run 1](../G6-04/RUN1_VALIDATION_REPORT.md), [ZIP gốc](../G6-04/g604-after-run1-20261208T145307Z-evidence.zip) | `d2312d0ece85cf1fd445499aa9770ac283e373105bcbc4be82bed92a46ad56ef` | CRC và 63/63 checksum entry | `PASS`; 3/3 Intel BEFORE manifest `comparable=true`, 0 mismatch | `VALID` |
| [G6-05 Run 2](../G6-05/RUN2_VALIDATION_REPORT.md), [ZIP gốc](../G6-05/g605-after-run2-20261208T155303Z-evidence.zip) | `66fe926471708707257988d63f4e0982391b0e15d9fc2b20357381f4cfb9bbf6` | CRC và 62/62 checksum entry | `PASS`; 3/3 Intel BEFORE manifest `comparable=true`, 0 mismatch | `VALID` |
| [G6-06 Run 3 Intel](../G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md), [ZIP gốc](../G6-06/g606-after-run3-20261208T164511Z-evidence.zip) | `14a9a50805553bbe614274dfca2e7ec8a847287a92f8f959b84a0669ed3eaf7d` | CRC và 62/62 checksum entry | `PASS`; 3/3 Intel BEFORE manifest `comparable=true`, 0 mismatch | `VALID` |

Đã đọc lại ba ZIP bằng G2.5 `aggregate_runs.load_evidence()` và dùng **comparator repository G2.5 đã nghiệm thu**, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`, đối chiếu với cả ba manifest trong [baseline Intel BEFORE đã khóa](../g2.5/2026-11-21/before-baseline-intel.json). Mỗi run có CPU `Intel(R) Xeon(R) CPU @ 2.20GHz`, source SHA `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, dataset `standard` SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`. Protocol, configuration, workload, toolchain, image/cgroup và binary hashes đều qua comparator. Ba run có run ID riêng, ZIP riêng, official profile `standard`, runner `PASS`, reset/telemetry/cleanup hợp lệ. Không dùng comparator lịch sử trong bundle.

[Attempt G6-06 AMD](../G6-06/RUN3_VALIDATION_REPORT.md), [ZIP giữ nguyên](../G6-06/g606-after-run3-20261208T162726Z-evidence.zip) SHA-256 `aa48289baf6a5d54ccd055ac6d408573f0cfd463b23aa66a2007bd962447dcb1` vẫn là `INCOMPATIBLE`: CPU `AMD EPYC 7B12` khác khóa Intel BEFORE. Không đưa attempt này vào nhóm so sánh hoặc số run tối thiểu; không phân tích sâu thêm trong G6-07.

## Finding W2 của từng Intel run

| Run | Request W2 | HTTP 409 / error rate | HTTP 5xx | Deadlock và endpoint | Checkout p95 / p99 |
| --- | ---: | ---: | ---: | --- | ---: |
| Run 1 | 63.808 | 8 / 0,012538% | 0 | 8 tại `POST /api/cart/items` | 50,716 / 71,740 ms |
| Run 2 | 71.029 | 5 / 0,007039% | 0 | 5 tại `POST /api/cart/items` | 50,297 / 75,608 ms |
| Run 3 Intel | 48.099 | 11 / 0,022869% | 0 | 11 tại `POST /api/cart/items` | **68,685 / 99,404 ms** |

Mọi HTTP 409 là `cart_add` và được đối chiếu với backend deadlock log trong cửa sổ W2 của từng run; các outcome ứng dụng vẫn nằm trong ZIP và **không làm run mất hiệu lực cấu trúc**. Raw k6 không chứa response body W2 nên không suy diễn lock graph. Run 3 Intel có checkout p95/p99 vượt ngưỡng theo dõi G4-A **52,591 / 76,844 ms** và số request W2 thấp hơn hai run trước; giữ finding này cho bước đánh giá hiệu năng theo từng run. Không gộp request để tính percentile và không kết luận nguyên nhân hoặc mức cải thiện BEFORE/AFTER tại G6-07.

## W3 tích lũy trên đúng ba Intel run

| Scenario | Run 1 | Run 2 | Run 3 Intel | Tích lũy Intel hợp lệ |
| --- | --- | --- | --- | --- |
| C1 `same_food_checkout` | 0/15 raw violation, 0 server-error | 0/15, 0 | 0/15, 0 | **0/45 raw violation**, 0 server-error |
| C2 `same_cart_checkout` | 0/15 raw violation, 0 server-error | 0/15, 0 | 0/15, 0 | **0/45 raw violation**, 0 server-error |
| C4 `admin_stock_vs_checkout` | 0/15 raw; 0/15 sau phân định | 0/15; 0/15 | 0/15; 0/15 | **0/45 raw và 0/45 sau phân định**, 0 server-error |

Mỗi run đủ 15 vòng/scenario. C4 được đọc theo [quy tắc HTTP outcome và DB đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md), áp dụng nhất quán cho BEFORE/AFTER; không sửa raw evidence hay ngưỡng 0/45. Các số trên là tổng vòng của ba run Intel được chọn, **không gồm attempt AMD**. Kết quả W3 đã đủ coverage 45 vòng/scenario để phục vụ nghiệm thu sau; không thay thế đánh giá chính thức G6-12 hoặc quyết định G6-09.

## Đối chiếu acceptance criteria G6-07 và bước còn thiếu

| Tiêu chí G6-07 | Kết quả |
| --- | --- |
| Xác minh/lưu mọi run, hash, comparator và kết quả | **Đạt kỹ thuật**: bốn attempt có ZIP và báo cáo phân loại; ba Intel `VALID` có checksum/integrity và comparator khớp; AMD `INCOMPATIBLE` được giữ riêng. |
| Xác định còn thiếu bao nhiêu Intel run trước chạy bù | **0 run** để đạt minimum số lượng ≥3; không có yêu cầu chạy bù bắt buộc vì thiếu mẫu ở thời điểm G6-07. |
| Trường hợp `<3` run hợp lệ | Không áp dụng; hiện có đúng 3 Intel run `VALID`. |

G6-07 hoàn thành **technical acceptance** cho báo cáo trước chạy bù. Trạng thái tracker giữ `IN_PROGRESS` đến khi công bố/review theo Git workflow; formal approval của Hoàng chưa được ghi. G6-09 mới chốt minimum gate chính thức và quyết định có thử thêm run 4–5 hay không; G6-10/11 mới tổng hợp và đánh giá định lượng. Không thực hiện các task đó trong bước này.
