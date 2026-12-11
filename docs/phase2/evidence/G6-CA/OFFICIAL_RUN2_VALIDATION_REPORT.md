# G6-CA — Xác minh official AFTER v2 Run 02

**Phân loại attempt: `VALID`.** [ZIP gốc](g6ca-r2-20261210T042749Z-ce23567764d040d69d829e7f4b684393-evidence.zip) SHA-256 `29e45466bd1528df862afdec118c846cb7ec4ad1759dd168e58635dc9d974e38`; [record máy đọc được](OFFICIAL_RUN2_VALIDATION_RECORD.json) lưu số liệu và kết quả comparator. Cùng [Run 01 hợp lệ](OFFICIAL_RUN1_VALIDATION_REPORT.md), treatment `574910d` có **2/3 Intel official run hợp lệ**. Chưa chốt minimum-run gate hoặc đánh giá BEFORE/AFTER cuối cùng; các ZIP FAIL và evidence AFTER v1 được giữ nguyên.

## Integrity, treatment và official gates

- ZIP qua CRC, 63 member, **62/62** checksum entry hợp lệ, không thiếu hoặc thừa member. `aggregate_runs.load_evidence()` G2.5 chấp nhận official protocol, raw W1/W2, W3 và telemetry coverage.
- Manifest ghi source `574910d8f1f11c6100c225fd4fa6961e831b81e2`, repository `12f4de1661b2cff6b0181b274b0b0753a9548f50`, JAR SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, protocol baseline `510f6415b6af535ceec77213f0b0c7d5082123f7`. Bundle manifest trong ZIP SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`; JAR bundle local 66.985.963 byte được hash lại và khớp. ZIP không chứa JAR bytes.
- Runner `status=PASS`, `official_benchmark=true`, `profile=standard`, `error=null`; `VALID_BASELINE_MEASUREMENT` là nhãn legacy của runner. Đủ 12 phase theo thứ tự đã khóa, warm-up tách khỏi metric, W1/W2 mỗi phase 180 giây và W3 15 vòng/scenario. Dataset initial cùng ba reset đều SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`; post-workload `CONSISTENT`, cleanup thành công, secret scan rỗng; log backend/GC/MySQL và DB snapshots hiện diện.
- Comparator repository G2.5 SHA-256 `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba` so với **cả ba Intel BEFORE** và Run 01 AFTER v2: từng cặp `comparable=true`, `mismatches=[]`. Hardware Intel, cgroup/image, toolchain/binary/libaio, configuration, workload, dataset `standard` và cùng treatment SHA Run 01/02 đều khớp.

## W1/W2: latency, thông lượng và HTTP

Số latency dưới đây tính từ raw request của Run 02, đơn vị ms; RPS là request/giây thực đo của từng operation.

| Workload/operation | Request | RPS | p50 | p95 | p99 | Lỗi |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W1 `food_list` | 1.801 | 10,004 | 31,937 | 42,455 | 47,439 | 0 |
| W1 `food_search` | 900 | 4,999 | 22,501 | 27,018 | 31,832 | 0 |
| W1 `order_list` | 901 | 5,005 | 12,060 | 18,431 | 25,277 | 0 |
| W2 `cart_add` | 21.492 | 119,352 | 18,979 | 38,112 | 56,342 | 0 |
| W2 `cart_update` | 21.492 | 119,352 | 17,204 | 33,435 | 47,531 | 0 |
| W2 `checkout` | 21.492 | 119,352 | 20,000 | 41,533 | 59,967 | 0 |
| W2 `cancel` | 21.492 | 119,352 | 17,977 | 34,402 | 49,187 | 0 |

W1 đạt **3.602/3.602 check**, tổng **20,008 RPS**; W2 đạt **85.968/85.968 check**, **21.492 iteration**, tổng **477,406 RPS**. Cả hai có 0 HTTP failure, 0 unexpected response, 0 business rejection, 0 HTTP 5xx, 0 dropped iteration. Backend log có **0 MySQL 1213/deadlock message**. W3 có HTTP 409 tranh chấp khóa hợp lệ, tách biệt với W2; hai run chưa chứng minh deadlock đã biến mất ở mọi tải. Checkout p95/p99 `41,533/59,967 ms` dưới ngưỡng theo dõi G4-A `52,591/76,844 ms`.

## SQL, correctness và telemetry

MySQL status delta W1: `Queries=23.443`, `Com_select=5.407`, row-lock waits/time `0/0 ms`; W2: `Queries=816.725`, `Com_select=343.875`, row-lock waits/time `102/86 ms`; W3: `Queries=2.475`, `Com_select=1.130`, row-lock waits/time `0/0 ms`. Temporary table W1/W2/W3 lần lượt `902/1/1`, disk temporary table và `Slow_queries` đều 0. Digest W1 ghi page-ID query 901 lần cho 901 request `order_list`; digest W2 ghi 42.978 lần đọc cart theo user và 21.481 lần đọc isolation session. Digest là snapshot top-N, không thay cho toàn bộ truy vấn ở từng endpoint.

W3 đủ **15/15 vòng** cho C1/C2/C4, **0/45 raw invariant violation** và **0/45 server-error round**. C1 có 8 cặp `(409,201)` và 7 cặp `(201,409)`, mỗi vòng một order quantity 7, stock 3, cart bên thua còn một mục. C2 có 9/6 cặp tương ứng, mỗi vòng một order quantity 2, stock 8, cart rỗng. C4 có 14 vòng checkout `409`/admin `200` (0 order, stock 20, cart còn mục) và một vòng checkout `201`/admin `200` (order quantity 3, stock 20, cart rỗng); quy tắc C4 bổ sung cũng cho 0 vi phạm. Giữ nguyên raw outcome và count.

Telemetry đủ backend/MySQL/driver: **183 mẫu mỗi nhãn W1, 183 W2, 6 W3**; CPU/RSS đầy đủ, sidecar ghi I/O không khả dụng. CPU trung bình backend/MySQL/driver lần lượt W1 `41,0/22,0/7,5%`, W2 `174,8/79,6/34,4%`, W3 `54,5/17,2/7,5%`. RSS tối đa cùng thứ tự W1 `694,9/509,3/56,9 MiB`, W2 `763,6/536,7/588,6 MiB`, W3 `768,3/573,3/28,6 MiB`; CPU process có thể vượt 100% trên nhiều core.

## Đối chiếu sơ bộ

- W1 `order_list` p95 `18,431 ms` thấp hơn Run 01 `24,264`, median Intel BEFORE `27,032` và median ba Intel AFTER v1 `20,482 ms`. W1 `food_list`/`food_search` p95 cũng thấp hơn ba mốc tương ứng trong lần chạy này. Hai run AFTER v2 vẫn có biến thiên đáng kể; chưa dùng chúng làm aggregate cuối.
- W2 checkout p95 `41,533 ms` thấp hơn Run 01 `51,301` (khoảng 19,0%), median BEFORE `47,810` (13,1%) và median AFTER v1 `50,716` (18,1%). Mỗi operation W2 đạt `119,352 RPS`, so Run 01 `83,610` và median BEFORE khoảng `95,7`; W2 Run 02 có nhiều request hơn nên không so SQL count tuyệt đối như mức tiết kiệm. `Queries/request` xấp xỉ **9,50** ở cả Run 01 và 02; row-lock waits W2 là `102` so Run 01 `116`, median BEFORE `1.397` và AFTER v1 `1.323`, nhưng vẫn cần run tiếp theo để đánh giá ổn định.
- Ba Intel AFTER v1 run ghi **8/5/11** `cart_add` HTTP 409/deadlock W2. Hai run AFTER v2 quan sát **0/60.224** và **0/85.968** HTTP error W2, 0 backend deadlock. Đây là tín hiệu tích cực cho bản sửa gap-lock trong hai lần đo, chưa phải bằng chứng loại bỏ mọi deadlock.

**Quyết định:** attempt Run 02 là `VALID`; nhóm treatment `574910d` có **2/3 Intel official run hợp lệ**. G6-CA giữ `IN_PROGRESS`; chưa chốt minimum-run gate, hiệu năng hay correctness toàn nhóm. Hoàng formal review và Code Freeze mới vẫn pending.
