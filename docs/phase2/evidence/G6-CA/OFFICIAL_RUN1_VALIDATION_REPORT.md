# G6-CA — Xác minh official AFTER v2 Run 01

**Phân loại attempt: `VALID`.** [ZIP gốc](g6ca-r1-20261210T040200Z-575ccb74bd524062a098564e49db942b-evidence.zip) có SHA-256 `8de0ba4fde6e87b4268ef728cfa032fdff6b0d819f7d16d0c424e2bc3e75c6e0`; [record máy đọc được](OFFICIAL_RUN1_VALIDATION_RECORD.json) lưu các số liệu. Đây là **1/3 Intel official run hợp lệ** cần cho treatment mới, chưa phải kết luận BEFORE/AFTER cuối cùng. ZIP `HARNESS_FAILURE` Run 01 trước đó và mọi evidence AFTER v1 được giữ nguyên, không được cộng vào nhóm này.

## Danh tính và official gates

- CRC ZIP hợp lệ, 63 entry, đủ **62/62** checksum trong `SHA256SUMS.txt`, không có member ngoài danh mục. `aggregate_runs.load_evidence()` của G2.5 chấp nhận cấu trúc official, raw W1/W2, W3 và resource coverage.
- Manifest ghi application `574910d8f1f11c6100c225fd4fa6961e831b81e2`, repository `12f4de1661b2cff6b0181b274b0b0753a9548f50`, JAR SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, protocol baseline `510f6415b6af535ceec77213f0b0c7d5082123f7`. Bundle manifest trong ZIP và bundle local cùng SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`; JAR local 66.985.963 byte được hash độc lập và khớp. ZIP không chứa bytes JAR.
- Runner `status=PASS`, `official_benchmark=true`, `profile=standard`, `error=null`; nhãn `VALID_BASELINE_MEASUREMENT` là nhãn cũ của runner G2.5, không đổi tính chất đây là AFTER v2. Đủ 12 phase đã khóa: prepare → warm-up → W1/post/reset → W2/post/reset → W3/post → cooldown → final reset. Warm-up tách khỏi số đo; W1/W2 mỗi phase 180 giây, W3 15 vòng/scenario. Initial và cả ba reset đều có SHA-256 dataset `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`, các snapshot sau workload `CONSISTENT`; cleanup thành công và secret scan không có vi phạm. Log backend, GC, MySQL và DB snapshots hiện diện.
- Comparator repository G2.5 SHA-256 `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba` so manifest với **cả ba Intel BEFORE**: `comparable=true`, `mismatches=[]` từng cặp. Intel Xeon, cgroup/image, Java 21.0.13, MySQL 8.4.13, k6 0.55.2, binary/libaio, configuration, workload và dataset `standard` khớp; source/JAR khác đúng treatment.

## W1/W2: latency, thông lượng và lỗi

Latency dưới đây tính theo raw request của **chính Run 01**, đơn vị ms. RPS là request/giây thực đo theo từng operation.

| Workload/operation | Request | RPS | p50 | p95 | p99 | HTTP/error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W1 `food_list` | 1.801 | 10,003 | 37,670 | 51,449 | 58,621 | 0 |
| W1 `food_search` | 901 | 5,004 | 25,745 | 32,245 | 39,361 | 0 |
| W1 `order_list` | 901 | 5,004 | 15,619 | 24,264 | 32,882 | 0 |
| W2 `cart_add` | 15.056 | 83,610 | 27,845 | 47,919 | 70,540 | 0 |
| W2 `cart_update` | 15.056 | 83,610 | 25,965 | 42,603 | 58,368 | 0 |
| W2 `checkout` | 15.056 | 83,610 | 29,349 | 51,301 | 75,163 | 0 |
| W2 `cancel` | 15.056 | 83,610 | 26,790 | 44,131 | 59,557 | 0 |

W1 đạt **3.603/3.603 check**, tổng khoảng **20,012 RPS**; W2 đạt **60.224/60.224 check**, tổng **334,442 RPS** trên 15.056 iteration. Cả hai có 0 HTTP failure, 0 unexpected response, 0 business rejection, 0 HTTP 5xx, 0 dropped iteration. Backend log có **0 MySQL 1213/deadlock message**. Đây là quan sát của một run; không suy ra mọi deadlock đã được loại bỏ. Checkout W2 p95/p99 `51,301/75,163 ms`, dưới ngưỡng theo dõi G4-A `52,591/76,844 ms` của riêng checkout.

## SQL, W3 và tài nguyên

MySQL status delta: W1 `Queries=23.449`, `Com_select=5.408`, `Innodb_row_lock_waits=0`, `Innodb_row_lock_time=0`; W2 lần lượt `572.157`, `240.899`, `116`, `135 ms`; W3 `2.556`, `1.130`, `0`, `0`. W1 có 902 temporary table, 0 disk temporary table; W2 có 1/0; `Slow_queries=0` cả ba phase. Digest W1 ghi một truy vấn page-ID, một fetch `DISTINCTROW` và một count cho mỗi 901 request `order_list`; số lần gọi digest chỉ là bằng chứng SQL quan sát được, không tự kết luận toàn bộ query cost. Digest W2 ghi 30.097 lần đọc cart theo user và 15.044 lần đọc `@@SESSION.transaction_isolation`; các digest có thể bị giới hạn bởi snapshot top-N.

W3 đủ **15/15 vòng** ở mỗi scenario, **0/45 raw invariant violation** và **0/45 server-error round**. C1 `same_food_checkout`: 15 vòng đều một order quantity 7, stock 3, cart bên thua còn một mục. C2 `same_cart_checkout`: 15 vòng đều một order quantity 2, stock 8, cart rỗng. C4 `admin_stock_vs_checkout`: 14 vòng checkout 409/admin 200 giữ 0 order, stock 20, cart còn mục; một vòng checkout 201/admin 200 có order quantity 3, stock 20, cart rỗng, phù hợp thứ tự tuần tự checkout rồi admin gán stock. Quy tắc C4 bổ sung cũng cho 0 vi phạm; không sửa raw labels.

Telemetry đủ backend/MySQL/driver: mỗi nhãn có **183 mẫu W1, 183 mẫu W2, 8 mẫu W3**, CPU/RSS đầy đủ, sidecar ghi I/O không khả dụng. CPU trung bình backend/MySQL/driver ở W1 là `51,7/25,4/9,8%`, W2 `158,2/69,2/28,4%`, W3 `54,8/19,1/7,4%`; RSS tối đa tương ứng W1 `738,0/509,3/57,3 MiB`, W2 `807,1/533,4/416,0 MiB`, W3 `812,3/570,1/28,6 MiB`. CPU process có thể vượt 100% khi dùng nhiều core.

## Đối chiếu sơ bộ và giới hạn

- Với **median ba Intel BEFORE run**, W1 `order_list` p95 `24,264` so `27,032 ms` (thấp hơn khoảng 10,2%); `food_list`/`food_search` p95 lần này cao hơn lần lượt khoảng 1,4%/3,6%. W1 `Com_select` 5.408 so median BEFORE 22.526, `Queries` 23.449 so 40.561. Đây là đối chiếu một run với baseline ba run, chưa phải aggregate AFTER v2.
- W2 checkout p95 `51,301` so median BEFORE `47,810 ms` (cao hơn khoảng 7,3%) và median ba Intel AFTER v1 `50,716 ms`. W2 từng operation đạt khoảng `83,610 RPS` so median BEFORE khoảng `95,7 RPS`; số request khác nhau nên không diễn giải chênh lệch SQL status tuyệt đối như một mức cải thiện. W2 row-lock waits `116`, time `135 ms` so median BEFORE `1.397`/`11.275 ms` và AFTER v1 `1.323`/`11.287 ms`; đây là tín hiệu đáng theo dõi qua các run tiếp theo.
- Ba Intel AFTER v1 run ghi **8/5/11** `cart_add` HTTP 409/deadlock W2; Run 01 AFTER v2 ghi 0, phù hợp smoke PASS và bản sửa gap-lock. Số request W2 và điều kiện tải thực tế khác giữa các run; không tuyên bố tỷ lệ deadlock bằng 0 dài hạn hay cải thiện cuối cùng.

**Quyết định:** attempt này là `VALID`, tính **1/3** Intel official run hợp lệ của treatment `574910d`. G6-CA vẫn `IN_PROGRESS`; cần các run mới cùng SHA, xác minh từng ZIP và chỉ chốt minimum/evaluation sau khi đủ nhóm hợp lệ. Formal review của Hoàng và nghiệm thu Code Freeze mới vẫn pending; không gán approval từ kết quả này.
