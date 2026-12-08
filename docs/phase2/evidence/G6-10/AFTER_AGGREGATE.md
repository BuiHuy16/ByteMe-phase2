# G6-10 — Tổng hợp official AFTER trên nhóm Intel hợp lệ

**Kết quả:** [aggregate JSON](AFTER_AGGREGATE.json) gồm đúng **3 official Intel AFTER run `VALID`** cùng frozen source SHA `780193d86361833453c771c74174de83f9b55c0b` và JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. [G6-09](../G6-09/MINIMUM_RUN_DECISION.md) đã chốt minimum-run gate **`PASS`** (3/3). Target 5 run không đạt vì Huy quyết định không chạy stretch run; target này không phải minimum acceptance gate. Đây là **tổng hợp AFTER**, chưa phải đánh giá chênh lệch BEFORE/AFTER của G6-11.

## Nguồn dữ liệu và phép tổng hợp

| Run thuộc mẫu chính thức | ZIP SHA-256 | Phân loại |
| --- | --- | --- |
| [G6-04 Run 1](../G6-04/RUN1_VALIDATION_REPORT.md) | `d2312d0ece85cf1fd445499aa9770ac283e373105bcbc4be82bed92a46ad56ef` | Intel `VALID` |
| [G6-05 Run 2](../G6-05/RUN2_VALIDATION_REPORT.md) | `66fe926471708707257988d63f4e0982391b0e15d9fc2b20357381f4cfb9bbf6` | Intel `VALID` |
| [G6-06 Run 3 Intel](../G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md) | `14a9a50805553bbe614274dfca2e7ec8a847287a92f8f959b84a0669ed3eaf7d` | Intel `VALID` |

Đã dùng **chính các hàm G2.5** `aggregate_runs.load_evidence()`, `validate_group()` và `build_report()` để đọc ZIP, kiểm tra integrity/official gates, kiểm tra comparator từng cặp và tổng hợp thống kê. Comparator repository đã nghiệm thu có Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`. Các ZIP và hash đã được [G6-07](../G6-07/PRE_BUFFER_VALIDATION_REPORT.md) đối chiếu với baseline Intel BEFORE; JSON giữ traceability, các fingerprint, checksum, coverage, thống kê operation/resource/GC/MySQL và policy thiếu telemetry của aggregator G2.5.

Mỗi **run là một đơn vị thống kê**. Percentile được tính riêng trên request của từng run, sau đó mới tóm tắt các percentile giữa ba run (median/mean/min/max/độ lệch chuẩn). Không gộp request để tính percentile. Số thiếu telemetry được ghi `null`/availability, không đổi thành 0. Trường `baseline` và nhãn runner `VALID_BASELINE_MEASUREMENT` trong JSON là tên schema legacy của G2.5; metadata `phase=AFTER`, `status=AGGREGATED_CANDIDATE` và `minimum_run_gate=PASS` xác định rõ treatment và trạng thái hiện tại.

[Attempt Run 3 AMD](../G6-06/RUN3_VALIDATION_REPORT.md) SHA-256 `aa48289baf6a5d54ccd055ac6d408573f0cfd463b23aa66a2007bd962447dcb1` giữ `INCOMPATIBLE` vì `hardware.cpu_model=AMD EPYC 7B12`; JSON ghi trong `excluded_runs`, **không** tính vào bất kỳ thống kê chính thức nào. Evidence gốc không thay đổi.

## W1/W2 theo thống kê từng run

| Operation | Median p95 giữa ba run | Median p99 giữa ba run | Lỗi theo Run 1/2/3 |
| --- | ---: | ---: | --- |
| W1 `food_list` | 49,577 ms | 56,084 ms | 0 / 0 / 0 |
| W1 `food_search` | 30,704 ms | 35,685 ms | 0 / 0 / 0 |
| W1 `order_list` | 20,482 ms | 25,949 ms | 0 / 0 / 0 |
| W2 `cart_add` | 46,124 ms | 63,941 ms | **8 / 5 / 11** |
| W2 `cart_update` | 41,381 ms | 57,415 ms | 0 / 0 / 0 |
| W2 `checkout` | 50,716 ms | 75,608 ms | 0 / 0 / 0 |
| W2 `cancel` | 43,551 ms | 59,793 ms | 0 / 0 / 0 |

Các median ở bảng là thống kê **trên ba giá trị percentile riêng**, không phải percentile của tất cả request gộp. JSON chứa đầy đủ per-run và các thống kê còn lại để G6-11 đánh giá sau.

| W2 finding theo run | Run 1 | Run 2 | Run 3 Intel |
| --- | ---: | ---: | ---: |
| Tổng request W2 | 63.808 | 71.029 | 48.099 |
| HTTP 409 tại `POST /api/cart/items` | **8** | **5** | **11** |
| Backend deadlock tại endpoint này | **8** | **5** | **11** |
| HTTP 5xx | 0 | 0 | 0 |
| Checkout p95 / p99 | 50,716 / 71,740 ms | 50,297 / 75,608 ms | **68,685 / 99,404 ms** |

Tất cả 24 HTTP 409 qua ba run được **giữ là outcome ứng dụng**, không xóa để làm đẹp aggregate. Checkout Run 3 Intel vượt ngưỡng theo dõi G4-A p95/p99 52,591/76,844 ms; số request W2 của run đó cũng thấp hơn Run 1/2. Đây là finding cần đánh giá tại G6-11; G6-10 không kết luận nguyên nhân hoặc mức cải thiện định lượng. Bảng trình bày tổng 24 lỗi chỉ để kiểm kê finding, không dùng làm error rate gộp hay thay đơn vị thống kê run.

## W3 và quy tắc C4

| Scenario | Coverage Intel | Raw invariant violation | Server-error round | Sau quy tắc bổ sung |
| --- | ---: | ---: | ---: | --- |
| C1 `same_food_checkout` | 45 vòng | 0/45 | 0 | Không áp dụng |
| C2 `same_cart_checkout` | 45 vòng | 0/45 | 0 | Không áp dụng |
| C4 `admin_stock_vs_checkout` | 45 vòng | **0/45** | 0 | **0/45** |

G2.5 aggregator giữ raw count từ `w3/result.json`. Mục `c4_outcome_review` trong JSON là lớp diễn giải riêng theo [quy tắc C4 đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md): kiểm tra từng vòng theo HTTP outcome, order, cart và stock; ba run Intel đều 0/15 raw và 0/15 sau phân định. Không đổi nhãn raw, ngưỡng 0/45 hoặc áp dụng khác nhau cho BEFORE/AFTER. Việc đánh giá nghiệm thu ADR ở G6-12 vẫn là task riêng.

## Trạng thái và giới hạn

**Deliverable G6-10 đạt kỹ thuật:** JSON/Markdown chứa provenance, ba run Intel hợp lệ, chính sách thống kê cùng G2.5, coverage và giới hạn telemetry, AMD bị loại đúng lý do, finding W2/latency và C4. G6-10 giữ `IN_PROGRESS` trong tracker đến khi công bố/review theo Git workflow; formal approval của Hoàng chưa được ghi. G6-11 chưa triển khai, chưa có kết luận BEFORE/AFTER, không tuyên bố M5 hoàn thành.
