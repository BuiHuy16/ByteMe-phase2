# G6-11 — Đánh giá định lượng Intel BEFORE/AFTER

**Phạm vi:** so sánh đúng ba Intel BEFORE run trong [baseline G2.5 đã khóa](../g2.5/2026-11-21/before-baseline-intel.json) với ba Intel AFTER run `VALID` trong [aggregate G6-10](../G6-10/AFTER_AGGREGATE.json). [Minimum-run gate G6-09](../G6-09/MINIMUM_RUN_DECISION.md) là **`PASS`**. AFTER dùng cùng frozen source SHA `780193d86361833453c771c74174de83f9b55c0b` và JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`; comparator G2.5 xác nhận hardware Intel, runtime/toolchain, dataset `standard`, configuration và workload tương thích. Attempt AMD `INCOMPATIBLE` không thuộc hai nhóm.

## Phương pháp và cách đọc bảng

Mỗi official run là **một đơn vị thống kê độc lập**. p50/p95/p99 được tính trong từng run từ raw request, sau đó lấy median/mean/CV trên ba giá trị per-run theo đúng G2.5 aggregator. Bảng dưới đây dùng **median-of-runs**; `Δ = AFTER − BEFORE`, `% = Δ / BEFORE × 100`. Với latency, số âm là nhanh hơn; với error/violation, số âm là ít lỗi hơn. CV là độ lệch chuẩn tổng thể chia mean của ba run, biểu thị biến động giữa run; không phải sai số thống kê hay khoảng tin cậy. Khi BEFORE bằng 0, tỷ lệ phần trăm không xác định (`N/A`). Không gộp request để tính percentile, không ghép đôi run theo thứ tự vì ba session độc lập.

### W1 — đọc

| Operation / metric | BEFORE median | AFTER median | Δ tuyệt đối | Δ % | CV BEFORE → AFTER |
| --- | ---: | ---: | ---: | ---: | ---: |
| `food_list` p95 (ms) | 50,726 | 49,577 | −1,150 ms | −2,27% | 6,1% → 5,0% |
| `food_list` p99 (ms) | 57,820 | 56,084 | −1,736 ms | −3,00% | 6,2% → 5,6% |
| `food_search` p95 (ms) | 31,121 | 30,704 | −0,417 ms | −1,34% | 3,3% → 5,0% |
| `food_search` p99 (ms) | 38,731 | 35,685 | −3,046 ms | −7,86% | 7,3% → 5,2% |
| **`order_list` p50 (ms)** | **17,975** | **13,908** | **−4,067 ms** | **−22,62%** | 5,3% → 1,2% |
| **`order_list` p95 (ms)** | **27,032** | **20,482** | **−6,550 ms** | **−24,23%** | 5,2% → 2,0% |
| **`order_list` p99 (ms)** | **33,971** | **25,949** | **−8,022 ms** | **−23,62%** | 3,7% → 9,5% |
| `order_list` request rate (RPS) | 5,0043 | 5,0044 | +0,0001 RPS | ≈0,00% | ≈0,1% → ≈0,1% |

W1 `order_list` giữ 0 error, 0 business rejection và 0 server error ở cả ba AFTER run. Median p95 **20,482 ≤ 28,384 ms** và p99 **25,949 ≤ 35,670 ms**, qua guard +5% của [ADR-002/G4-B](../../03_ARCHITECTURE_DECISIONS.md). Cả hai ngưỡng tuyên bố giảm latency ≥10% cũng đạt: p95 **20,482 ≤ 24,329 ms**, p99 **25,949 ≤ 30,574 ms**. Rate xấp xỉ 5 RPS đúng lock.

DB digest W1 của G2.5 ghi median **18.020** `order_items` SELECT riêng ở BEFORE, tương đương 20 item SELECT/order-list request. Ở AFTER, digest N+1 này không xuất hiện; các digest page-ID, fetch Orders+items và count đều có median **901** lần trong khoảng W1, phù hợp ba SELECT chính cho khoảng 901 order-list request. Đây là bằng chứng hiệu quả truy xuất bổ trợ cho [query-count test/plan G4-B](../../implementation/G4-B_DATA_ACCESS.md), không dùng một mình digest để chứng minh captured SELECT/request cho mọi page size hoặc nguyên nhân duy nhất của cải thiện latency. Result set/heap vẫn cần xem cùng telemetry.

### W2 — ghi có khóa và checkout

| Operation / metric | BEFORE median | AFTER median | Δ tuyệt đối | Δ % | CV BEFORE → AFTER |
| --- | ---: | ---: | ---: | ---: | ---: |
| `cart_add` p95 (ms) | 43,674 | 46,124 | +2,450 ms | +5,61% | 10,2% → 18,9% |
| `cart_add` p99 (ms) | 61,351 | 63,941 | +2,591 ms | +4,22% | 7,6% → 17,7% |
| `cart_update` p95 (ms) | 39,304 | 41,381 | +2,077 ms | +5,28% | 8,9% → 18,5% |
| `cart_update` p99 (ms) | 54,803 | 57,415 | +2,612 ms | +4,77% | 6,2% → 17,1% |
| **`checkout` p50 (ms)** | **25,485** | **27,730** | **+2,244 ms** | **+8,81%** | 11,9% → 16,1% |
| **`checkout` p95 (ms)** | **47,810** | **50,716** | **+2,907 ms** | **+6,08%** | 8,3% → 15,2% |
| **`checkout` p99 (ms)** | **69,858** | **75,608** | **+5,750 ms** | **+8,23%** | 8,0% → 14,9% |
| `cancel` p95 (ms) | 40,314 | 43,551 | +3,238 ms | +8,03% | 8,7% → 16,9% |
| `cancel` p99 (ms) | 54,867 | 59,793 | +4,927 ms | +8,98% | 7,3% → 15,6% |
| `checkout` request rate (RPS) | 95,677 | 88,569 | −7,108 RPS | −7,43% | 11,9% → 15,7% |
| `cart_add` lỗi 409/run (median) | 10 | 8 | −2 | −20,00% | 46,5% → 30,6% |

Median-of-runs checkout p95 **50,716 ≤ 52,591 ms** và p99 **75,608 ≤ 76,844 ms**, nên qua **budget +10%** của [ADR-001/QAS-A4 và G4-A](../../implementation/G4-A_CONCURRENCY.md). Cả ba AFTER run có 0 checkout error và 0 W2 HTTP 5xx. Đây là guard median nhóm, **không phải bảo đảm mọi run đều dưới ngưỡng**:

| AFTER run | Request W2 | `cart_add` HTTP 409 tại `POST /api/cart/items` | Checkout p95 / p99 | So với guard p95 / p99 |
| --- | ---: | ---: | ---: | --- |
| [Run 1](../G6-04/RUN1_VALIDATION_REPORT.md) | 63.808 | 8 | 50,716 / 71,740 ms | Cả hai dưới guard |
| [Run 2](../G6-05/RUN2_VALIDATION_REPORT.md) | 71.029 | 5 | 50,297 / 75,608 ms | Cả hai dưới guard |
| [Run 3 Intel](../G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md) | 48.099 | **11** | **68,685 / 99,404 ms** | **Cả hai vượt guard** |

Cả 24 HTTP 409 AFTER được giữ trong raw evidence và aggregate như application outcome; backend log ghi cùng số deadlock ở `/api/cart/items`. Ba Intel BEFORE run cũng từng có 409/deadlock tại endpoint này (10/15/4 lần). Vì vậy **không quy riêng sự tồn tại của deadlock cho AFTER**; median lỗi/run giảm từ 10 xuống 8 nhưng biến động giữa run lớn, chưa đủ căn cứ tuyên bố cải thiện độ ổn định. W2 `checkout` median rate giảm 7,43%, còn p95/p99 tăng 6,08%/8,23%; các operation ghi khác cũng tăng latency. Đây là đánh đổi phù hợp với rủi ro lock wait/contention được ADR-001 dự báo, nhưng evidence hiện có không định danh chính xác nguyên nhân của biến động Run 3. Run 3 vẫn `VALID` về cấu trúc và Intel compatibility; không loại run đó để median đẹp hơn.

### W3 — tính đúng đắn quan sát được

| Scenario / metric (45 vòng mỗi nhóm) | BEFORE | AFTER | Δ tuyệt đối | Δ % | Biến động giữa 3 run |
| --- | ---: | ---: | ---: | ---: | --- |
| C1 `same_food_checkout` raw invariant violation | 0/45 | 0/45 | 0 vòng | N/A | 0/15 ở cả ba run mỗi nhóm |
| C2 `same_cart_checkout` data violation | 0/45 | 0/45 | 0 vòng | N/A | 0/15 ở cả ba run mỗi nhóm |
| C2 server-error round | 1/45 | 0/45 | −1 vòng | −100% | BEFORE 1 run có lỗi; AFTER 0 run |
| **C4 `admin_stock_vs_checkout` raw violation** | **37/45 (82,22%)** | **0/45** | **−37 vòng (−82,22 điểm %)** | **−100%** | BEFORE 12/15, 12/15, 13/15; AFTER 0/15 cả ba |
| C4 sau quy tắc HTTP outcome + DB | 37/45 | 0/45 | −37 vòng | −100% | Như raw; AFTER không có vòng cần đổi nhãn |
| C4 server-error round | 0/45 | 0/45 | 0 vòng | N/A | 0 ở mọi run |

C4 được phân định theo [quy tắc đã chốt trước official AFTER](../G6-03/C4_OUTCOME_EVALUATION_RULE.md), áp dụng như nhau cho BEFORE và AFTER, giữ nguyên raw count. C4 AFTER **0/45** và 0 server-error đáp ứng ngưỡng số học của QAS-A2; việc nghiệm thu ADR-001 đầy đủ thuộc G6-12. C2 không còn server-error round quan sát được. C1 official BEFORE vốn đã **0/45**, nên không thể tuyên bố giảm từ G2.3 targeted 6/15 xuống official AFTER 0/45 như một so sánh định lượng tương đương: client barrier của official protocol không chứng minh transaction overlap bên trong DB. Kết luận C1 ở đây chỉ là **không thấy regression invariant trong official runs**.

## Diễn giải kiến trúc và giới hạn

- **G4-A/ADR-001:** lock giúp C4 chuyển từ 37 lost-update observation xuống 0 theo cùng official protocol, cùng lúc checkout median latency tăng và CV tăng. Run 3 vượt budget đơn lẻ và 11 conflict W2 vẫn là finding cần giữ. Guard được quy định trên median nhóm nên vẫn đạt; không diễn giải nó thành SLO cho từng session.
- **G4-B/ADR-002:** two-step fetching loại digest item SELECT N+1 và giảm median `order_list` p95/p99 hơn 20% trong khi giữ 5 RPS, 0 lỗi. Query count/contract ở page size 1/5/20/50 dựa vào targeted evidence G5/G4-B; official digest chỉ hỗ trợ đối chiếu ở profile standard page size 20.
- **Độ biến động:** chỉ ba run mỗi treatment. W2 AFTER có CV latency/rate lớn hơn BEFORE và Run 3 thấp throughput; không có khoảng tin cậy đủ để gán nguyên nhân hay ngoại suy sang phần cứng/dataset khác. CPU MemTotal được comparator cho dung sai đã nghiệm thu; các giá trị I/O không sẵn có giữ `null`, không coi là 0.
- **Phạm vi:** bảng này chỉ đánh giá các metric official W1/W2/W3 và ngưỡng liên quan A/B. ADR-003/004, ma trận phân quyền và kết luận nghiệm thu bốn ADR thuộc G6-12. Không đưa attempt AMD vào thống kê, không thay đổi baseline, protocol hay acceptance criteria.

**Kết luận G6-11:** có bằng chứng giảm mạnh latency `order_list` và vi phạm C4, cùng trade-off W2 latency/rate và biến động tăng; checkout median vẫn trong guard +10% nhưng Run 3 đơn lẻ vượt ngưỡng. Các kết luận trên là đánh giá kỹ thuật định lượng của ba run Intel mỗi treatment, chờ formal review; G6-11 giữ `IN_PROGRESS` theo Git workflow, chưa ghi approval của Hoàng hoặc tuyên bố M5 hoàn thành.
