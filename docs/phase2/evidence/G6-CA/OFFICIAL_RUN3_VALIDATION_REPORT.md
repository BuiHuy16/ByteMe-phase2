# G6-CA — Xác minh official AFTER v2 Run 03

**Phân loại attempt: `VALID`.** [ZIP gốc](g6ca-r3-20261210T045315Z-128c2420ee0b4853ae2a1282a1b3b856-evidence.zip) có SHA-256 `4deb3018ccf79eb97dab6f9ed8d8ea5598a4081bb797c3becca09d064bbfc17a`; [validation record](OFFICIAL_RUN3_VALIDATION_RECORD.json) lưu số liệu và kết quả comparator. Cùng [Run 01](OFFICIAL_RUN1_VALIDATION_REPORT.md) và [Run 02](OFFICIAL_RUN2_VALIDATION_REPORT.md), treatment `574910d` có **3/3 Intel official run hợp lệ, cùng SHA và tương thích**. Đây là điều kiện dữ liệu để chuyển sang Aggregation & Evaluation; báo cáo này chưa thực hiện aggregate, chưa chốt minimum gate theo bước G6-09 và chưa đánh giá cuối cùng.

## Integrity, candidate và official gates

- ZIP qua CRC; 63 member, **62/62** checksum entry khớp và không có member thiếu/thừa. Quy trình đọc evidence G2.5 xác minh protocol, raw W1/W2, W3 và telemetry coverage.
- Manifest ghi application SHA `574910d8f1f11c6100c225fd4fa6961e831b81e2`, repository SHA `12f4de1661b2cff6b0181b274b0b0753a9548f50`, JAR SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699` và protocol baseline `510f6415b6af535ceec77213f0b0c7d5082123f7`. Bundle manifest trong ZIP có SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`; JAR bundle local 66.985.963 byte được hash lại và khớp. ZIP không chứa JAR bytes.
- Runner `status=PASS`, `official_benchmark=true`, `profile=standard`, `error=null`; nhãn `VALID_BASELINE_MEASUREMENT` là nhãn legacy của runner. Đủ 12 phase theo thứ tự, warm-up loại khỏi metric, W1/W2 mỗi phase 180 giây, W3 15 vòng/scenario. Dataset ban đầu và cả ba lần reset cùng SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`; các trạng thái post-workload đều `CONSISTENT`. Cleanup thành công, backend/MySQL dừng, secret được xóa và secret scan rỗng; có log backend/GC/MySQL và DB snapshots.
- Comparator G2.5 SHA-256 `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba` so với **ba Intel BEFORE**, Run 01 và Run 02 AFTER v2: cả năm cặp đều `comparable=true`, `mismatches=[]`. Hardware Intel, cgroup/image, toolchain, cấu hình, workload, dataset `standard` và treatment SHA của ba run AFTER v2 khớp theo các khóa comparator.

## W1/W2: latency, throughput và HTTP

Latency tính từ raw request Run 03, đơn vị ms; RPS là request/giây thực đo của từng operation.

| Workload/operation | Request | RPS | p50 | p95 | p99 | Lỗi |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W1 `food_list` | 1.800 | 9,999 | 35,850 | 46,376 | 53,228 | 0 |
| W1 `food_search` | 901 | 5,005 | 24,282 | 29,038 | 35,493 | 0 |
| W1 `order_list` | 900 | 5,000 | 12,724 | 18,973 | 25,563 | 0 |
| W2 `cart_add` | 17.314 | 96,156 | 23,765 | 45,019 | 65,252 | 0 |
| W2 `cart_update` | 17.314 | 96,156 | 21,967 | 38,749 | 55,173 | 0 |
| W2 `checkout` | 17.314 | 96,156 | 25,227 | 49,025 | 74,411 | 0 |
| W2 `cancel` | 17.314 | 96,156 | 22,747 | 40,411 | 57,589 | 0 |

W1 đạt **3.601/3.601 check**, tổng khoảng **20,004 RPS**; W2 đạt **69.256/69.256 check**, **17.314 iteration**, tổng khoảng **384,624 RPS**. Cả hai có 0 HTTP failure, unexpected response, business rejection, HTTP 5xx và dropped iteration. Backend log có **0 MySQL 1213/deadlock message**. HTTP 409 tranh chấp khóa hợp lệ ở W3 được thống kê riêng. Checkout W2 p95/p99 `49,025/74,411 ms` nằm dưới ngưỡng theo dõi G4-A `52,591/76,844 ms`; đây chỉ là quan sát của Run 03.

## SQL, W3 correctness và resource telemetry

MySQL status delta W1: `Queries=23.435`, `Com_select=5.404`, row-lock waits/time `0/0 ms`; W2: `Queries=657.961`, `Com_select=277.027`, row-lock waits/time `99/98 ms`; W3: `Queries=2.476`, `Com_select=1.130`, row-lock waits/time `0/0 ms`. Temporary table W1/W2/W3 lần lượt `901/1/1`; disk temporary table và `Slow_queries` đều 0. W1 digest ghi page-ID query 900 lần cho 900 request `order_list`. W2 digest ghi 34.618 lần đọc cart theo user và 17.306 lần đọc isolation session. Digest là snapshot top-N, không phải toàn bộ truy vấn từng endpoint. W2 khoảng **9,50 Queries/request**, gần Run 01/02; số query tuyệt đối thay đổi theo số request.

W3 có **15/15 vòng** cho từng C1/C2/C4, **0/45 raw invariant violation** và **0/45 server-error round**. C1 có 8 cặp `(201,409)` và 7 cặp `(409,201)`, mỗi vòng một order quantity 7, stock 3, cart bên thua còn một mục. C2 có 7/8 cặp tương ứng, mỗi vòng một order quantity 2, stock 8, cart rỗng. C4 có 14 vòng checkout `409`/admin `200` (0 order, stock 20, cart còn mục) và một vòng checkout `201`/admin `200` (order quantity 3, stock 20, cart rỗng); quy tắc C4 bổ sung cũng không có vi phạm.

Telemetry đủ backend/MySQL/driver: **183 mẫu mỗi nhãn ở W1, 183 ở W2 và 6 ở W3**; CPU/RSS đầy đủ, sidecar ghi I/O không khả dụng. CPU trung bình backend/MySQL/driver lần lượt W1 `45,7/24,1/8,4%`, W2 `169,0/74,4/30,6%`, W3 `45,7/17,8/7,7%`. RSS tối đa cùng thứ tự W1 `738,9/508,9/57,1 MiB`, W2 `819,7/534,6/472,0 MiB`, W3 `823,5/571,3/28,5 MiB`. CPU process có thể vượt 100% trên nhiều core.

## Đối chiếu sơ bộ và bước kế tiếp

- W1 `order_list` p95 Run 03 `18,973 ms`, so với Run 01 `24,264`, Run 02 `18,431`, median Intel BEFORE `27,032` và median Intel AFTER v1 `20,482`. W1 `food_list` và `food_search` p95 của Run 03 cũng thấp hơn median BEFORE và AFTER v1, nhưng cao hơn Run 02.
- W2 checkout p95 Run 03 `49,025 ms`: thấp hơn Run 01 `51,301` và median AFTER v1 `50,716`, nhưng cao hơn Run 02 `41,533` và median BEFORE `47,810`. Mỗi operation W2 đạt `96,156 RPS`, giữa Run 01 `83,610` và Run 02 `119,352`. Biến thiên giữa các run cần được xử lý trong bước aggregation, không chọn một run làm kết luận.
- W2 row-lock waits/time Run 03 `99/98 ms`, so với Run 01 `116/135`, Run 02 `102/86`, median BEFORE `1.397/11.275` và AFTER v1 `1.323/11.287`. Ba Intel AFTER v1 run ghi `8/5/11` `cart_add` HTTP 409/deadlock W2; ba run AFTER v2 quan sát 0 HTTP error W2 và 0 backend deadlock message. Đây là tín hiệu của bản sửa gap-lock trong ba lần đo, **không chứng minh đã loại bỏ mọi deadlock**.

**Quyết định:** Run 03 `VALID`; ba Intel official run AFTER v2 trên cùng candidate đã đủ và tương thích để **chuyển sang Aggregation & Evaluation**. Việc chốt minimum-run gate, aggregate, đánh giá BEFORE/AFTER và nghiệm thu thuộc bước tiếp theo; Hoàng formal review và Code Freeze mới vẫn pending. G6-CA giữ `IN_PROGRESS`, các ZIP FAIL và evidence lịch sử được bảo toàn.
