# G2.5 — hệ thống ban đầu, phiên chính thức Run 03 — Nghiệm thu độc lập

**Kết luận: `ACCEPTED`**
**So sánh với Run 01: `COMPARABLE`**

Run 03 là phép đo tiêu chuẩn chính thức hợp lệ và phù hợp với các trường so sánh phần cứng, chuỗi công cụ, nguồn, cấu hình, tải thử và tập dữ liệu của Run 01. Từ chối kinh doanh W2 và phát hiện về bất biến khi chạy đồng thời ở W3 là kết quả ứng dụng được ghi lại; các xác nhận bộ công cụ chạy thử tương ứng vượt qua.

## 1. Nhận dạng và tính toàn vẹn của bằng chứng

| Thuộc tính | Run 03 | Tham khảo Run 01 |
|---|---|---|
| Bằng chứng ZIP | `g25-before-20261121T144102Z-evidence.zip` | `g25-before-20261121T081712Z-evidence.zip` |
| Mã phiên chạy | `g25-before-20261121T144102Z` | `g25-before-20261121T081712Z` |
| Kích thước ZIP | 10,411,901 byte | 9,334,843 byte |
| ZIP SHA-256 | `ed49c58fe9585661d1187385550db18292d5f1e69363194dec9b043f177fad77` | `f38404aa04d631a8312a0570cb1a9584288ecbf1f6a0e0c26130125c444ad38d` |
| Khoảng thời gian chạy (UTC) | 2026-11-21 14:41:02–14:50:41 | 2026-11-21 08:17:12–08:26:51 |

Lưu trữ Run 03: `docs/phase2/evidence/g2.5/2026-11-21/g25-before-20261121T144102Z-evidence.zip`.

- ZIP chứa 63 mục; lưu trữ xác thực CRC đã đạt (`testzip()` không trả về mục nào sai).
- `SHA256SUMS.txt` liệt kê các tệp dữ liệu 62. Tất cả các bản tổng hợp 62 đã được tính toán lại từ nội dung ZIP và khớp. Không có mục dữ liệu nào bị thiếu, không khớp hoặc không được liệt kê; tệp checksum không tự checksum.

## 2. Tình trạng chính thức, xuất xứ và giao thức

`official-result.json` báo cáo `status=PASS`, `official_benchmark=true`, `requested_official_benchmark=true`, `profile=standard`, `classification=VALID_BASELINE_MEASUREMENT` và `error=null`. `official/protocol-validation.json` báo cáo `harness_valid=true`.

Bằng chứng chứa tất cả các sự kiện giai đoạn bắt đầu/hoàn thành 24, theo thứ tự được cố định: `prepare_standard → warmup → w1 → post_w1 → reset_after_w1 → w2 → post_w2 → reset_after_w2 → w3 → post_w3 → cooldown → final_reset`. Khởi động được loại trừ rõ ràng khỏi các số liệu chính thức. Thời lượng của W1 và W2 là khoảng 180 giây, W3 có số lượt 15 cho mỗi kịch bản và giai đoạn hạ tải là 30 giây.

| Xuất xứ hoặc khóa | Giá trị Run 03 | So sánh |
|---|---|---|
| Mốc mã nguồn ứng dụng/giao thức SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Khớp Run 01 |
| SHA của repository | `4418a8dd76192f6da3437968d9d8a31a4566e72b` | Khớp Run 01 |
| Ứng dụng JAR SHA-256 | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | Khớp với Run 01 và bảng kê khai gói |
| Khóa cấu hình SHA-256 | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` | Khớp Run 01 |
| Nguồn tải thử SHA-256 | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` | Khớp Run 01 |
| Bộ dữ liệu logic SHA-256 | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` | Khớp Run 01 |

Tệp kê khai chạy và tệp kê khai gói thống nhất trên ứng dụng SHA và JAR SHA. Tệp kê khai gói liệt kê các tệp 21. Các phiên bản công cụ Java, MySQL, k6 và libaio và các hàm băm thực thi/gói khớp với Run 01; Tiền tố đường dẫn chạy cụ thể của đầu ra phiên bản MySQL được chuẩn hóa bởi bộ so sánh hiện tại, trong khi văn bản phiên bản và hàm băm thực thi vẫn được cố định.

## 3. Kết quả tải thử và kết quả ứng dụng

| Tải thử | Kết quả đo được | Xác nhận / giải thích |
|---|---|---|
| W1 | 180,020 ms; Yêu cầu 3,601; Kiểm tra 3,601 đã đạt; 0 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0; P95 29.49 ms, P99 34.05 ms; 20.003 yêu cầu/giây | `COMPLETED_WITHOUT_OBSERVED_ERRORS`; bộ công cụ chạy thử đạt điều kiện hợp lệ |
| W2 | 180,049 ms; Yêu cầu 82,915; Kiểm tra 82,900 đã thành công, 15 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0.0001809 (0.0181%); 15 từ chối theo nghiệp vụ; Lỗi máy chủ 0; P95 32.18 ms, P99 45.53 ms; 460.513 yêu cầu/giây | `HTTP_OR_PERFORMANCE_FAILURE`; bộ công cụ chạy thử đạt điều kiện hợp lệ. Sự từ chối trong kinh doanh là những phát hiện trong ứng dụng chứ không phải sự thất bại trong bộ công cụ chạy thử. |
| W3 | 15 làm tròn từng vòng cho `same_food_checkout`, `same_cart_checkout` và `admin_stock_vs_checkout`; vi phạm bất biến trong các vòng `admin_stock_vs_checkout` 2, 5–9, 11–12 và 14 (9/15); không có vòng lỗi máy chủ | `harness_valid=true`; Bản ghi kết quả W3 trước trạng thái, phản hồi, sau trạng thái và vi phạm. Vi phạm bất biến là lỗi ứng dụng cơ bản, không phải lỗi bộ công cụ chạy thử. |

Số lần từ chối W2 và số vòng vi phạm W3 khác với Run 01, như mong đợi đối với kết quả ứng dụng được đo lường. Không có sự khác biệt nào là sự thất bại trong việc chấp nhận hoặc so sánh.

## 4. Tập dữ liệu, đo từ xa, dọn dẹp và quét bí mật

- Tập dữ liệu ban đầu, đặt lại sau W1 và W2, và đặt lại lần cuối tất cả báo cáo `all_invariants_pass=true` và SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` logic. `reset_matches_initial=true`; kết quả nhất quán của giao thức là `CONSISTENT` sau W1, W2 và W3.
- Số lượng hồ sơ ban đầu: Người dùng 26, 10 danh mục, 5,021 món ăn, 500 đơn hàng, 1,000 mục đơn hàng và giỏ/mục giỏ rỗng. Thông số hồ sơ tiêu chuẩn phù hợp với khóa.
- Đo từ xa CPU/RSS đầy đủ: mỗi 549 mẫu cho W1 và W2 (183 trên mỗi backend/MySQL/nhãn driver), 18 cho W3 (6 trên mỗi nhãn) và 189 cho giai đoạn làm nóng (63 mỗi nhãn). I/O của tiến trình MySQL không khả dụng trên nền tảng và được ghi rõ ràng trong sidecar ghi nhận dữ liệu không có sẵn (183 hàng trên mỗi W1/W2, 6 W3); nó không được biểu diễn bằng 0.
- Bằng chứng JVM bao gồm `logs/gc.log` (169,675 byte) và `logs/backend.log`; Bằng chứng MySQL bao gồm `logs/mysql-server/mysql.log` và bản ghi giám sát cơ sở dữ liệu trước/sau cho W1, W2 và W3.
- Báo cáo dọn dẹp `success=true`, backend và MySQL đã dừng, bí mật thời gian chạy bị xóa và không có lỗi dọn dẹp. `secret_scan_violations=[]`.
- `environment/backend-lifecycle.json` là mẫu trong giai đoạn hạ tải chính thức và ghi lại hoạt động backend tại thời điểm đó. Giai đoạn thiết lập lại cuối cùng tiếp theo đã hoàn thành và quá trình dọn dẹp cuối cùng báo cáo backend đã dừng; mẫu giai đoạn hạ tải này không phải là lỗi dọn dẹp.

## 5. Khả năng so sánh phần cứng với Run 01

Ánh sáng trước và bảng kê khai Run 03 khớp với Run 01 trên dấu vân tay so sánh:

| Trường | Run 01 | Run 03 | Kết quả |
|---|---|---|---|
| Mẫu CPU | AMD EPYC 7B12 | AMD EPYC 7B12 | Khớp |
| Lõi logic | 4 | 4 | Khớp |
| Hạn ngạch CPU / kỳ | `400000 100000` (lõi 4.0) | `400000 100000` (lõi 4.0) | Khớp |
| CPU được cấp | `0-3` (CPU 4) | `0-3` (CPU 4) | Khớp |
| `memory_total_bytes` | 33,658,159,104 | 33,658,159,104 | Khớp (đồng bằng 0-byte; trong chính sách 1 MiB) |
| Giới hạn bộ nhớ Cgroup / giới hạn đã giải quyết | 32,212,254,720 byte | 32,212,254,720 byte | Khớp chính xác |
| Hệ điều hành / hạt nhân | Ubuntu 24.04 / `6.18.55+` | Ubuntu 24.04 / `6.18.55+` | Khớp |
| Nhận dạng ảnh môi trường chạy | `73b7688c6b0298bb811a52b1b22d66eac3bb3fdc7f0da53b3ac4b46db031c2ec` | Tương tự | Khớp |
| Java / MySQL / k6 | 21.0.13 / 8.4.13 / 0.55.2 | Tương tự | Khớp |
| Khóa cấu hình/tải thử/tập dữ liệu | Các giá trị tương tự được liệt kê ở trên | Tương tự | Khớp |

`compare_manifests.py` cập nhật đã được áp dụng trực tiếp cho các tệp kê khai Run 01 và Run 03 đã lưu trữ. Kết quả: `comparable=true`, `mismatches=[]`. Ứng dụng SHA và JAR SHA cũng khớp nhau vì cả hai đều là TRƯỚC các lần chạy cơ bản.

## 6. Phán quyết và số lượng nhóm chạy

**Run 03: `ACCEPTED`. Run 03 so với Run 01: `COMPARABLE`.** Tính toàn vẹn của bằng chứng, trạng thái chính thức, giao thức, xác thực bộ công cụ chạy thử, đặt lại tập dữ liệu, đo từ xa, dọn dẹp và quét bí mật. Các lỗi ứng dụng W2/W3 được ghi lại không làm mất hiệu lực quá trình chạy.

Nhóm so sánh AMD hiện chứa **2 có thể so sánh hợp lệ vượt quá 3 tối thiểu**: Run 01 và Run 03. Run 02 vẫn là `INCOMPARABLE` (Intel Xeon CPU) và bị loại trừ. Cần có thêm một bản chính thức hợp lệ TRƯỚC KHI chạy phù hợp với dấu vân tay so sánh AMD EPYC 7B12 trước khi đạt mức tối thiểu là ba. Do đó, lần chạy chính thức tiếp theo có thể được tiến hành, tùy thuộc vào sự chấp nhận trước và sau khi chạy phần cứng tương tự.

---

Việc nghiệm thu độc lập dựa trên bằng chứng Run 03 được lưu trữ và so sánh trực tiếp với Run 01 được chấp nhận. Bằng chứng ZIP ở chế độ chỉ đọc; không có benchmark nào được chạy lại.
