# G2.5 — hệ thống ban đầu, phiên chính thức Run 05 — Nghiệm thu độc lập và đánh giá nhóm

**Kết luận: `ACCEPTED` trong nhóm so sánh Intel**
**Có thể so sánh với Run 02: Có**
**Có thể so sánh với Run 04: Có**
**Có thể so sánh với Run 01 / Run 03 (nhóm AMD): Không**

Run 05 là bằng chứng chính thức hợp lệ và khớp với Run 02 và 04 trên toàn bộ khóa so sánh hiện tại. Điểm không phù hợp duy nhất khi so sánh với Run 01 và 03 là mẫu CPU: Intel Xeon so với AMD EPYC 7B12. Giữ hai nhóm phần cứng riêng biệt.

## 1. Nhận dạng và tính toàn vẹn của bằng chứng

| Thuộc tính | Run 05 | Run 02 | Run 04 |
|---|---|---|---|
| Bằng chứng ZIP | `g25-before-20261121T151926Z-evidence.zip` | `g25-before-20261121T103301Z-evidence.zip` | `g25-before-20261121T145826Z-evidence.zip` |
| Mã phiên chạy | `g25-before-20261121T151926Z` | `g25-before-20261121T103301Z` | `g25-before-20261121T145826Z` |
| Kích thước ZIP | 9,111,998 byte | 10,764,705 byte | 8,336,089 byte |
| ZIP SHA-256 | `c2925ebc19f8d23dd242cdc12d8f2922631739dacf569b23b859ae1c9c0222cf` | `7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17` | `9379e5661e7fd292230f4abec109b8f29b5034fbb0c1e092b8f7e9d0b0a7a51f` |
| Khoảng thời gian chạy (UTC) | 2026-11-21 15:19:26–15:29:38 | 2026-11-21 10:33:01–10:43:04 | 2026-11-21 14:58:26–15:08:49 |

Đường dẫn lưu trữ Run 05: `docs/phase2/evidence/g2.5/2026-11-21/g25-before-20261121T151926Z-evidence.zip`.

- ZIP có 63 mục; Xác thực CRC đã đạt (`testzip()` trả về không có mục nhập sai nào).
- `SHA256SUMS.txt` liệt kê 62 mã băm dữ liệu. Tất cả 62 đã được tính toán lại từ gói ZIP và khớp. Không có mục dữ liệu nào bị thiếu, không khớp hoặc không được liệt kê; tệp checksum không tự checksum.

## 2. Tình trạng chính thức, giao thức và xuất xứ

`official-result.json` báo cáo `status=PASS`, `official_benchmark=true`, `requested_official_benchmark=true`, `profile=standard`, `classification=VALID_BASELINE_MEASUREMENT` và `error=null`. `official/protocol-validation.json` báo cáo `harness_valid=true`.

Gói ZIP chứa đủ 24 sự kiện bắt đầu/kết thúc các giai đoạn theo trình tự được cố định: `prepare_standard → warmup → w1 → post_w1 → reset_after_w1 → w2 → post_w2 → reset_after_w2 → w3 → post_w3 → cooldown → final_reset`. Giai đoạn làm nóng bị loại khỏi các số liệu chính thức; W1/W2 là khoảng 180 giây, W3 chạy 15 vòng cho mỗi kịch bản và giai đoạn hạ tải là 30 giây. Kết quả kiểm tra nhất quán sau W1, sau W2 và sau W3 đều là `CONSISTENT`.

| Xuất xứ hoặc khóa | Giá trị Run 05 | So sánh Run 01–04 |
|---|---|---|
| Mốc mã nguồn ứng dụng/giao thức SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Phù hợp với tất cả |
| SHA của repository | `4418a8dd76192f6da3437968d9d8a31a4566e72b` | Phù hợp với tất cả |
| Ứng dụng JAR SHA-256 | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | Khớp; manifest phiên chạy và manifest gói khớp nhau |
| Khóa cấu hình SHA-256 | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` | Phù hợp với tất cả |
| Nguồn tải thử SHA-256 | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` | Phù hợp với tất cả |
| Bộ dữ liệu logic SHA-256 | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` | Phù hợp với tất cả |

Java là OpenJDK 21.0.13, MySQL 8.4.13 và k6 0.55.2. Các mã băm gói và tệp thực thi cho Java, MySQL/mysqld, k6 và libaio khớp với các lần chạy chính thức khác. Bộ so sánh hiện tại chỉ loại bỏ tiền tố đường dẫn thực thi dành riêng cho lần chạy khỏi đầu ra phiên bản MySQL; văn bản phiên bản và hàm băm thực thi vẫn được cố định.

## 3. Kết quả và phát hiện tải thử

| Tải thử | Kết quả đo được | Xác nhận / giải thích |
|---|---|---|
| W1 | 180,018 ms; 3,602 yêu cầu với các kiểm tra đạt; 0 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0; P95 47.77 ms, P99 54.69 ms; 20.009 yêu cầu/giây | `COMPLETED_WITHOUT_OBSERVED_ERRORS`; bộ công cụ chạy thử đạt điều kiện hợp lệ |
| W2 | 180,095 ms; 68,928 yêu cầu; 68,924 kiểm tra đạt, 4 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0.0000580 (0.0058%); 4 từ chối theo nghiệp vụ; Lỗi máy chủ 0; P95 42.62 ms, P99 61.04 ms; 382.732 yêu cầu/giây | `HTTP_OR_PERFORMANCE_FAILURE`; bộ công cụ chạy thử đạt điều kiện hợp lệ. Các từ chối là kết quả của ứng dụng. |
| W3 | 15 vòng cho mỗi kịch bản; `NON_SERIALIZABLE_FINAL_STOCK` trong các vòng `admin_stock_vs_checkout` 3–15 (13/15); không vi phạm `same_food_checkout` hoặc `same_cart_checkout`; không có vòng lỗi máy chủ | `harness_valid=true`; các lỗi bất biến đồng thời được ghi lại là các phát hiện của ứng dụng chứ không phải lỗi bộ công cụ chạy thử. |

Việc từ chối W2 và kết quả W3 không làm mất hiệu lực Run 05. Độ trễ, thông lượng, số lần từ chối và số lần vi phạm có thể khác nhau giữa các lần chạy và không phải là trường so sánh.

## 4. Tập dữ liệu, đo từ xa, dọn dẹp và quét bí mật

- Chuẩn bị ban đầu, đặt lại sau W1, đặt lại sau W2 và đặt lại lần cuối từng báo cáo `all_invariants_pass=true` và SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` logic. `reset_matches_initial=true`; tất cả bốn mã băm tại các điểm kiểm tra đều khớp.
- Số lượng tập dữ liệu ban đầu là 26 người dùng, 10 danh mục, 5,021 món ăn, 500 đơn hàng, 1,000 mục đơn hàng và giỏ/mục giỏ rỗng; tham số cấu hình tiêu chuẩn phù hợp với khóa.
- Đo từ xa CPU/RSS đầy đủ: giai đoạn làm nóng có 189 mẫu (63 trên mỗi backend/MySQL/driver); W1 và W2 549 mỗi nhãn (183 mỗi nhãn); W3 21 (7 mỗi nhãn). Tình trạng không sẵn sàng I/O của quy trình được ghi lại trong sidecar (làm nóng 63, 183 trên W1/W2, 7 W3), chứ không được ghi thành 0.
- Bằng chứng JVM bao gồm `logs/gc.log` (154,533 byte) và `logs/backend.log`; Bằng chứng MySQL bao gồm `logs/mysql-server/mysql.log` và bản ghi giám sát cơ sở dữ liệu trước/sau cho W1, W2 và W3.
- Dọn dẹp báo cáo thành công; backend và MySQL đã dừng; bí mật thời gian chạy bị xóa; không có lỗi dọn dẹp. `secret_scan_violations=[]`.
- Vòng đời backend được lấy mẫu khi còn sống trong giai đoạn hạ tải chính thức. Giai đoạn thiết lập lại cuối cùng được hoàn thành sau đó và quá trình dọn dẹp xác nhận backend đã dừng; mẫu giai đoạn hạ tải không phải là lỗi dọn dẹp.

## 5. Kết quả so sánh và nhóm phần cứng

`compare_manifests.py` cập nhật đã được áp dụng cho các tệp kê khai đã lưu trữ. Mỗi so sánh theo cặp trả về `comparable=true` không có trường nào không khớp trong hai nhóm:

| So sánh | Kết quả | Khác biệt theo bộ so sánh |
|---|---|---|
| Run 01 ↔ Run 03 | Có thể so sánh (AMD) | Không có |
| Run 02 ↔ Run 04 | Có thể so sánh (Intel) | Không có |
| Run 02 ↔ Run 05 | Có thể so sánh (Intel) | Không có |
| Run 04 ↔ Run 05 | Có thể so sánh (Intel) | Không có |
| Run 01 ↔ Run 05 | Không thể so sánh được | `hardware.cpu_model`: AMD EPYC 7B12 so với Intel Xeon |
| Run 03 ↔ Run 05 | Không thể so sánh được | `hardware.cpu_model`: AMD EPYC 7B12 so với Intel Xeon |

Dấu vân tay so sánh của Run 05 là:

| Trường | Intel chạy 02/04/05 | AMD chạy 01/03 | Kết quả nhóm Run 05 |
|---|---|---|---|
| Mẫu CPU | Intel(R) Xeon(R) CPU @ 2.20GHz | AMD EPYC 7B12 | Phù hợp với Intel; kiểu CPU không khớp với AMD |
| Lõi logic | 4 | 4 | Khớp |
| Hạn ngạch CPU / kỳ | `400000 100000` (lõi 4.0) | Tương tự | Khớp |
| CPU được cấp | `0-3` (CPU 4) | Tương tự | Khớp |
| `memory_total_bytes` | Run 02/05: 33,658,155,008; Run 04: 33,658,159,104 | Run 01/03: 33,658,159,104 | Tất cả các khác biệt theo cặp đều là 4,096 byte, trong phạm vi dung sai MiB 1 |
| Giới hạn bộ nhớ Cgroup / giới hạn đã giải quyết | 32,212,254,720 byte | Tương tự | Khớp chính xác |
| Hệ điều hành/kernel/image chạy | Ubuntu 24.04 / `6.18.55+` / `73b7688c…` | Tương tự | Khớp |
| Khóa chuỗi công cụ và benchmark | Cùng phiên bản, giá trị băm và khóa giá trị SHA | Tương tự | Khớp |

Sự không phù hợp của kiểu CPU là đáng kể; số lượng lõi và hạn ngạch phù hợp không làm cho AMD và Intel có thể so sánh được. Sự khác biệt của `MemTotal` nằm trong phạm vi cho phép của chính sách và không gây ra sự không khớp. Run 02 và Run 04 trước đây được phân loại là `INCOMPARABLE` liên quan đến nhóm AMD; việc kiểm tra lại theo cặp này xác nhận rằng chúng có thể so sánh được với nhau và Run 05 gia nhập nhóm Intel của chúng.

## 6. Kết luận và quyết định nhóm hệ thống ban đầu

**Run 05 là `ACCEPTED` là phép đo chính thức hợp lệ trong nhóm so sánh Intel.** Nó không thể so sánh với nhóm AMD và không được kết hợp với Run 01 hoặc 03.

- Nhóm AMD: Run 01 và 03 — **2 phiên hợp lệ có thể so sánh**, dưới mức tối thiểu 3.
- Nhóm Intel: Run 02, 04 và 05 — **3 phiên hợp lệ có thể so sánh**, đáp ứng `minimum_runs=3` (mục tiêu cấu hình vẫn là 5).

Nhóm Intel có thể đóng vai trò là nhóm hệ thống ban đầu chính thức nếu nhóm phần cứng đó được chọn chính thức và SAU KHI chạy sử dụng phần cứng Intel tương thích với bộ so sánh: cùng kiểu CPU, lõi/hạn ngạch/cpuset, giới hạn bộ nhớ cgroup, hình ảnh hệ điều hành/nhân/thời gian chạy, chuỗi công cụ và khóa benchmark. Không trộn lẫn giá trị AMD của hệ thống ban đầu vào tổng thể Intel hoặc so sánh kết quả của hệ thống sau cải tiến từ AMD. Ba phiên chính thức riêng biệt của Intel trong bằng chứng sẵn có cho thấy nhóm này đã có sẵn trên Kaggle, nhưng chúng không đảm bảo việc lên lịch trong tương lai; chạy thử phần cứng trước khi bắt đầu mỗi benchmark SAU. Nếu phần cứng của phiên sau cải tiến là AMD hoặc không khớp thì hoạt động đó nằm ngoài nhóm so sánh này.

Cổng ba lần chạy tối thiểu cho tổng hợp nhiều phiên G2.5 hiện đã được đáp ứng **cho nhóm Intel**. Việc tổng hợp chỉ có thể tiến hành bằng cách sử dụng Run 02/04/05, với `n=3` được tiết lộ; mục tiêu năm vẫn chưa đạt được. Không có công cụ tổng hợp nào được triển khai như một phần của sự chấp nhận này.

---

Việc nghiệm thu độc lập dựa trên bằng chứng Run 05 được lưu trữ và kiểm tra bộ so sánh theo cặp đối với các lần chạy 01–04. ZIP bằng chứng chỉ ở chế độ đọc; không có benchmark nào được chạy lại.
