# G6-CA — Tổng hợp và đánh giá official AFTER v2

**Kết quả minimum-run gate cho treatment mới: `PASS` về số lượng và khả năng so sánh.** Ba ZIP official AFTER v2 [Run 01](g6ca-r1-20261210T040200Z-575ccb74bd524062a098564e49db942b-evidence.zip), [Run 02](g6ca-r2-20261210T042749Z-ce23567764d040d69d829e7f4b684393-evidence.zip), [Run 03](g6ca-r3-20261210T045315Z-128c2420ee0b4853ae2a1282a1b3b856-evidence.zip) đều `VALID`, Intel, source `574910d8f1f11c6100c225fd4fa6961e831b81e2`, JAR `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, profile `standard`. Infrastructure `aggregate_runs.py` xác nhận integrity, official gates và comparator nội bộ từng nhóm; comparator G2.5 đối chiếu mọi cặp AFTER v2 với ba Intel BEFORE đều `comparable=true`, `mismatches=[]`. [JSON kết quả](AGGREGATION_EVALUATION.json) giữ run ID, SHA ZIP, metric từng run, median/range, telemetry và kết quả comparator. Minimum gate này áp dụng riêng G6-CA, không thay quyết định G6-09 của AFTER v1.

## Phương pháp và phạm vi

Ba nhóm được tổng hợp **riêng**: Intel BEFORE source `510f641` (ba ZIP baseline G2.5 đã khóa), Intel AFTER v1 source `780193d` (G6-04/05/06 Intel) và Intel AFTER v2 source `574910d` (G6-CA Run 01–03). Mỗi nhóm có ba run tương thích nội bộ; các cặp BEFORE–AFTER và AFTER v1–v2 khớp khóa hardware, toolchain, workload, configuration, dataset theo comparator. Source và JAR là treatment riêng. Attempt AMD, smoke, ZIP `HARNESS_FAILURE` và hai smoke FAIL của candidate `778395f` không vào aggregate; toàn bộ evidence lịch sử giữ nguyên.

Percentile p50/p95/p99 được tính **trong từng run** từ raw request, rồi lấy median và min–max của ba percentile tương ứng; không gộp request hoặc percentile giữa các run. RPS cũng là median/min–max của RPS từng run. Số lỗi và W3 được cộng khi cần chỉ rõ tổng lần quan sát; SQL và CPU/RSS trình bày median/range giữa run. Giá trị I/O không khả dụng giữ là thiếu, không đổi thành 0.

## Latency và throughput

Mỗi ô latency ghi **median [min–max] ms** của ba run. Bảng JSON có cả RPS và số request từng operation/run.

| Workload/operation | Metric | BEFORE | AFTER v1 | AFTER v2 |
| --- | --- | ---: | ---: | ---: |
| W1 `food_list` | p50 | 38,40 [34,15–40,39] | 36,82 [33,78–38,55] | 35,85 [31,94–37,67] |
|  | p95 | 50,73 [45,27–52,32] | 49,58 [44,80–50,22] | 46,38 [42,46–51,45] |
|  | p99 | 57,82 [51,44–59,64] | 56,08 [49,98–56,78] | 53,23 [47,44–58,62] |
| W1 `food_search` | p50 | 25,15 [23,80–26,02] | 24,77 [23,28–25,31] | 24,28 [22,50–25,74] |
|  | p95 | 31,12 [29,63–32,10] | 30,70 [27,86–31,29] | 29,04 [27,02–32,24] |
|  | p99 | 38,73 [33,90–40,42] | 35,68 [33,43–38,00] | 35,49 [31,83–39,36] |
| W1 `order_list` | p50 | 17,97 [16,73–19,04] | 13,91 [13,57–13,91] | 12,72 [12,06–15,62] |
|  | p95 | 27,03 [25,03–28,40] | 20,48 [20,00–21,02] | 18,97 [18,43–24,26] |
|  | p99 | 33,97 [32,13–35,18] | 25,95 [25,61–31,33] | 25,56 [25,28–32,88] |
| W2 `cart_add` | p50 | 23,52 [19,28–26,29] | 25,44 [22,29–33,73] | 23,77 [18,98–27,85] |
|  | p95 | 43,67 [37,46–48,13] | 46,12 [44,14–65,92] | 45,02 [38,11–47,92] |
|  | p99 | 61,35 [53,68–64,51] | 63,94 [63,43–91,07] | 65,25 [56,34–70,54] |
| W2 `cart_update` | p50 | 22,38 [18,44–24,99] | 24,28 [21,22–31,95] | 21,97 [17,20–25,96] |
|  | p95 | 39,30 [34,37–42,82] | 41,38 [40,18–59,18] | 38,75 [33,43–42,60] |
|  | p99 | 54,80 [49,91–58,05] | 57,42 [57,19–80,98] | 55,17 [47,53–58,37] |
| W2 `checkout` | p50 | 25,49 [21,06–28,24] | 27,73 [24,37–35,63] | 25,23 [20,00–29,35] |
|  | p95 | 47,81 [42,00–51,52] | 50,72 [50,30–68,68] | 49,02 [41,53–51,30] |
|  | p99 | 69,86 [60,58–73,41] | 75,61 [71,74–99,40] | 74,41 [59,97–75,16] |
| W2 `cancel` | p50 | 22,93 [18,87–25,57] | 25,12 [22,08–32,78] | 22,75 [17,98–26,79] |
|  | p95 | 40,31 [35,03–43,40] | 43,55 [42,10–60,20] | 40,41 [34,40–44,13] |
|  | p99 | 54,87 [48,68–58,23] | 59,79 [58,13–80,77] | 57,59 [49,19–59,56] |

W1 là rate cố định, median RPS `food_list/food_search/order_list` xấp xỉ **10/5/5** ở cả ba nhóm. W2 median RPS **mỗi operation**: BEFORE `95,68`, AFTER v1 `88,57`, AFTER v2 `96,16`; range tương ứng `86,66–114,84`, `66,75–98,61`, `83,61–119,35`. Median checkout p95 AFTER v2 cao hơn BEFORE khoảng **2,5%** nhưng thấp hơn AFTER v1 khoảng **3,3%**; p99 cao hơn BEFORE khoảng **6,5%**. Run 02 AFTER v2 nhanh hơn Run 01/03, cho thấy biến động đáng kể dù cùng khóa so sánh. AFTER v1 có một run checkout p95/p99 `68,68/99,40 ms` vượt guard, nhưng median nhóm vẫn nằm trong guard; không bỏ run đó.

## HTTP, deadlock và SQL

| Quan sát W2 `cart_add` | BEFORE | AFTER v1 | AFTER v2 |
| --- | ---: | ---: | ---: |
| HTTP 409/failed check từng run | 10 / 15 / 4 | 8 / 5 / 11 | 0 / 0 / 0 |
| Tổng conflict 409 | 29 | 24 | 0 |
| Median tỷ lệ trên request `cart_add` từng run | 0,0483% | 0,0501% | 0% |
| Range tỷ lệ | 0,0232–0,0960% | 0,0282–0,0914% | 0% |
| HTTP 5xx W1/W2 | 0 | 0 | 0 |

AFTER v1 đã đối chiếu các 409 W2 với MySQL deadlock 1213 theo timestamp trong báo cáo từng run. BEFORE cũng có các 409 W2 và log 1213, nhưng số lần xuất hiện `1213` trong **toàn bộ** backend log có thể gồm phase khác; JSON lưu riêng log mentions và số W2 conflict, không đồng nhất chúng thành một counter deadlock chính xác. AFTER v2 có 0 W2 HTTP error/409 và 0 `1213`/deadlock message trong cả ba backend log. Đây là **số đo trong ba run**, không chứng minh mọi deadlock đã được loại bỏ.

| MySQL status delta, median [min–max] | BEFORE | AFTER v1 | AFTER v2 |
| --- | ---: | ---: | ---: |
| W1 `Queries` | 40.561 [40.541–40.569] | 23.444 [23.436–23.450] | 23.443 [23.435–23.449] |
| W1 `Com_select` | 22.526 [22.505–22.527] | 5.407 [5.404–5.408] | 5.407 [5.404–5.408] |
| W2 `Queries` | 585.901 [530.763–703.175] | 542.373 [408.843–603.756] | 657.961 [572.157–816.725] |
| W2 `Com_select` | 241.239 [218.536–289.529] | 223.317 [168.334–248.592] | 277.027 [240.899–343.875] |
| W2 row-lock waits | 1.397 [1.338–1.428] | 1.323 [1.127–1.327] | 102 [99–116] |
| W2 row-lock time, ms | 11.275 [9.583–11.913] | 11.287 [8.257–15.524] | 98 [86–135] |
| W3 row-lock waits/time, ms | 74/143 median | 0/0 | 0/0 |

W1 `Queries/request` median giảm từ **11,260** BEFORE xuống **6,508** ở cả hai AFTER. W2 tăng từ **8,500** BEFORE/AFTER v1 lên **9,500** AFTER v2. Số `Queries` tuyệt đối W2 cao hơn ở AFTER v2 vì số request/run cũng thay đổi; metric chuẩn hóa cho thấy chi phí khoảng một query/request thêm. Cơ chế đọc transaction isolation trong `addToCart` là một giải thích phù hợp với digest, nhưng phép đo này chưa cô lập từng truy vấn/chi phí của thay đổi đó. Row-lock waits/time thấp hơn rõ trong AFTER v2; không quy toàn bộ chênh lệch cho riêng bản sửa khi chưa có thí nghiệm cô lập. Digest top-N và snapshot MySQL chỉ cho biết các query hiện diện, không phải trace đầy đủ theo endpoint.

## Correctness, tài nguyên và acceptance

| W3 official, mỗi scenario 45 vòng/nhóm | BEFORE | AFTER v1 | AFTER v2 |
| --- | ---: | ---: | ---: |
| C1 same-food raw invariant violation / server-error | 0 / 0 | 0 / 0 | 0 / 0 |
| C2 same-cart raw invariant violation / server-error | 0 / 1 | 0 / 0 | 0 / 0 |
| C4 admin-stock raw invariant violation / server-error | 37 / 0 | 0 / 0 | 0 / 0 |
| C4 vi phạm theo quy tắc outcome/DB bổ sung | 37 | 0 | 0 |

Quy tắc C4 đã ghi trước official AFTER dùng cùng tiêu chuẩn cho ba nhóm: 37 vòng BEFORE đều là hai HTTP success nhưng stock 7 ngoài kết quả tuần tự hợp lệ; AFTER v1/v2 không có vòng raw violation. C1 official BEFORE vốn đã 0/45, trong khi diagnostic G2.3 khác protocol tái hiện 6/15 oversell. Vì client barrier official không chứng minh transaction overlap bên trong DB, AFTER v2 chỉ đóng quan sát regression/invariant C1 official; **không thể định lượng cải thiện C1 từ 6/15 thành 0/45**. Evidence G4-CA targeted overlap là nguồn riêng cho sửa cart concurrency, chưa thay thế formal review.

Median giữa run của CPU trung bình backend/MySQL/driver ở W2: BEFORE `163,7/72,4/31,5%`, AFTER v1 `166,7/70,4/30,5%`, AFTER v2 `169,0/74,4/30,6%`. Median RSS **tối đa mỗi run** cùng thứ tự: BEFORE `784,9/529,8/472,9 MiB`, AFTER v1 `810,9/532,6/463,3 MiB`, AFTER v2 `807,1/534,6/472,0 MiB`. W1 backend CPU/RSS median lần lượt `48,8%/701,0 MiB`, `49,7%/729,7 MiB`, `45,7%/738,0 MiB`. JSON giữ min–max và từng run cho backend/MySQL/driver, W1/W2/W3 và JVM/GC. CPU process có thể vượt 100% trên nhiều core; I/O sidecar không khả dụng nên không đánh giá I/O.

| Tiêu chí hiện hành áp dụng cho AFTER v2 | Kết quả | Trạng thái kỹ thuật |
| --- | --- | --- |
| ≥3 Intel official run `VALID`, cùng SHA, comparator khớp | 3/3, mọi cặp đã kiểm tra tương thích | `PASS` minimum gate G6-CA |
| W2 checkout median p95 ≤52,591 ms; p99 ≤76,844 ms | 49,025 / 74,411 ms | `PASS` guard hiệu năng |
| W2 server error = 0 | 0 trên ba run | `PASS` |
| C2/C4 0/45 invariant và 0/45 server-error | C2 và C4 đều 0/45, hai cách đọc C4 khớp | `PASS` trong official protocol |
| C1 0 violation/5xx trên 45 vòng official | 0/45, 0 server-error | `PASS` quan sát official; overlap DB/so sánh diagnostic `INCONCLUSIVE` |

**Đánh giá tác động ADR-001 bổ sung:** AFTER v2 giữ W3 correctness và guard checkout, đồng thời không quan sát W2 deadlock/409 như AFTER v1; order-list p95 median `18,973 ms` thấp hơn BEFORE `27,032 ms` và AFTER v1 `20,482 ms`. Chi phí W2 tăng khoảng một query/request, CPU/RSS biến động nhỏ ở median và p99 `cart_add` AFTER v2 (`65,25 ms`) cao hơn BEFORE (`61,35 ms`). Các số này là kết quả đo; việc sửa gap-lock bằng `READ COMMITTED` là cơ chế đã chứng minh ở diagnostic riêng, còn đóng góp nhân quả vào mọi chênh lệch benchmark chưa được cô lập. Mẫu chỉ có ba run/treatment, run-to-run W2 RPS dao động rộng, và không có BEFORE tương đương cho diagnostic cart mutation 12/12. Không tuyên bố deadlock biến mất trong mọi điều kiện.

G6-CA có **technical evaluation hoàn tất** trên evidence hiện có; task và formal Code Freeze/review của Hoàng vẫn `IN_PROGRESS`/pending. Báo cáo này không thay đánh giá bốn ADR hoặc nghiệm thu cuối cùng của Hoàng.
