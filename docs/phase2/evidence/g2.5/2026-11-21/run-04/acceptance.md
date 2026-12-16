# G2.5 — hệ thống ban đầu, phiên chính thức Run 04 — Nghiệm thu độc lập

**Kết luận: `INCOMPARABLE`**
**So sánh với Run 01: `INCOMPARABLE`**
**So sánh với Run 03: `INCOMPARABLE`**

Run 04 là bằng chứng benchmark chính thức có giá trị nội bộ, nhưng mẫu CPU của nó là Intel Xeon chứ không phải AMD EPYC 7B12 được sử dụng bởi Runs 01 và 03. Bộ so sánh hiện tại báo cáo đây là sự không khớp duy nhất so với một trong hai tham chiếu. Giữ hoạt động này làm bằng chứng hợp lệ nhưng loại trừ nó khỏi nhóm so sánh và tổng hợp AMD.

## 1. Nhận dạng và tính toàn vẹn của bằng chứng

| Thuộc tính | Run 04 | Run 01 | Run 03 |
|---|---|---|---|
| Bằng chứng ZIP | `g25-before-20261121T145826Z-evidence.zip` | `g25-before-20261121T081712Z-evidence.zip` | `g25-before-20261121T144102Z-evidence.zip` |
| Mã phiên chạy | `g25-before-20261121T145826Z` | `g25-before-20261121T081712Z` | `g25-before-20261121T144102Z` |
| Kích thước ZIP | 8,336,089 byte | 9,334,843 byte | 10,411,901 byte |
| ZIP SHA-256 | `9379e5661e7fd292230f4abec109b8f29b5034fbb0c1e092b8f7e9d0b0a7a51f` | `f38404aa04d631a8312a0570cb1a9584288ecbf1f6a0e0c26130125c444ad38d` | `ed49c58fe9585661d1187385550db18292d5f1e69363194dec9b043f177fad77` |
| Khoảng thời gian chạy (UTC) | 2026-11-21 14:58:26–15:08:49 | 2026-11-21 08:17:12–08:26:51 | 2026-11-21 14:41:02–14:50:41 |

Đường dẫn lưu trữ Run 04: `docs/phase2/evidence/g2.5/2026-11-21/g25-before-20261121T145826Z-evidence.zip`.

- ZIP có 63 mục; Xác thực CRC đã đạt (`testzip()` trả về không có mục nhập sai nào).
- `SHA256SUMS.txt` chứa 62 mã băm dữ liệu. Tất cả 62 đã được tính toán lại và khớp. Không có tệp dữ liệu nào bị thiếu, không khớp hoặc không được liệt kê; tệp checksum không tự checksum.

## 2. Tình trạng chính thức, giao thức và xuất xứ

`official-result.json` báo cáo `status=PASS`, `official_benchmark=true`, `requested_official_benchmark=true`, `profile=standard`, `classification=VALID_BASELINE_MEASUREMENT` và `error=null`. Trình xác thực giao thức báo cáo `harness_valid=true`.

Có các sự kiện pha 24, theo thứ tự được cố định hoàn toàn: `prepare_standard → warmup → w1 → post_w1 → reset_after_w1 → w2 → post_w2 → reset_after_w2 → w3 → post_w3 → cooldown → final_reset`. Khởi động được loại trừ khỏi các số liệu chính thức. Thời lượng của W1/W2 là khoảng 180 giây, W3 có số lượt 15 cho mỗi kịch bản và giai đoạn hạ tải là 30 giây.

| Xuất xứ hoặc khóa | Giá trị Run 04 | So sánh với Run 01/03 |
|---|---|---|
| Mốc mã nguồn ứng dụng/giao thức SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Khớp |
| SHA của repository | `4418a8dd76192f6da3437968d9d8a31a4566e72b` | Khớp |
| Ứng dụng JAR SHA-256 | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | Khớp; manifest phiên chạy và manifest gói khớp nhau |
| Khóa cấu hình SHA-256 | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` | Khớp |
| Nguồn tải thử SHA-256 | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` | Khớp |
| Bộ dữ liệu logic SHA-256 | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` | Khớp |

Các phiên bản Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và libaio cũng như các hàm băm thực thi/gói khớp nhau. Bộ so sánh hiện tại chỉ loại bỏ tiền tố đường dẫn thực thi dành riêng cho lần chạy khỏi đầu ra phiên bản của MySQL; văn bản phiên bản và hàm băm nhị phân `mysqld` vẫn là yêu cầu so sánh.

## 3. Kết quả tải thử và kết quả ứng dụng

| Tải thử | Kết quả đo được | Xác nhận / giải thích |
|---|---|---|
| W1 | 180,045 ms; Yêu cầu 3,603; Kiểm tra 3,603 đã đạt; 0 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0; P95 50.00 ms, P99 56.56 ms; 20.012 yêu cầu/giây | `COMPLETED_WITHOUT_OBSERVED_ERRORS`; bộ công cụ chạy thử đạt điều kiện hợp lệ |
| W2 | 180,098 ms; Yêu cầu 62,443; Kiểm tra 62,428 đã thành công, 15 không thành công; HTTP/tỷ lệ lỗi ứng dụng 0.0002402 (0.0240%); 15 từ chối theo nghiệp vụ; Lỗi máy chủ 0; P95 46.45 ms, P99 64.87 ms; 346.717 yêu cầu/giây | `HTTP_OR_PERFORMANCE_FAILURE`; bộ công cụ chạy thử đạt điều kiện hợp lệ. Sự từ chối là kết quả của ứng dụng, không phải là lỗi bộ công cụ chạy thử. |
| W3 | 15 làm tròn từng vòng cho `same_food_checkout`, `same_cart_checkout` và `admin_stock_vs_checkout`; `NON_SERIALIZABLE_FINAL_STOCK` trong các vòng `admin_stock_vs_checkout` 3–14 (12/15); không có vòng lỗi máy chủ | `harness_valid=true`; bằng chứng tròn được ghi lại. Các vi phạm bất biến là kết quả ứng dụng cơ bản chứ không phải lỗi bộ công cụ chạy thử. |

Độ trễ và thông lượng W1/W2, số lượng từ chối W2 và kết quả phát hiện đồng thời W3 khác với các lần chạy khác. Những khác biệt về kết quả số liệu/ứng dụng đó không phải là căn cứ để từ chối hoặc phân loại phần cứng.

## 4. Tập dữ liệu, đo từ xa, dọn dẹp và bí mật

- Tập dữ liệu ban đầu, đặt lại sau W1, đặt lại sau W2 và đặt lại lần cuối tất cả báo cáo `all_invariants_pass=true` và SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` logic. `reset_matches_initial=true`; kết quả nhất quán sau W1/W2/W3 đều là `CONSISTENT`.
- Số lượng ban đầu là 26 người dùng, 10 danh mục, 5,021 món ăn, 500 đơn hàng, 1,000 mục đơn hàng và giỏ/mục giỏ rỗng; tham số cấu hình tiêu chuẩn phù hợp với các ổ khóa.
- Đo từ xa CPU/RSS đầy đủ: W1 và W2 đều có 549 mẫu (183 cho mỗi mẫu backend/MySQL/driver); W3 có 21 mẫu (mỗi mẫu 7); khởi động có 189 mẫu (mỗi mẫu 63). Tình trạng không sẵn sàng I/O được ghi lại trong các sidecar (183 hàng cho mỗi W1/W2 và 7 cho W3), chứ không được ghi thành 0.
- Bằng chứng JVM bao gồm `logs/gc.log` (147,653 byte) và `logs/backend.log`; Bằng chứng MySQL bao gồm `logs/mysql-server/mysql.log` và bản ghi giám sát cơ sở dữ liệu trước/sau cho W1, W2 và W3.
- Dọn dẹp báo cáo thành công; backend và MySQL đã dừng; bí mật thời gian chạy bị xóa; không có lỗi dọn dẹp. `secret_scan_violations=[]`.
- Vòng đời của backend được lấy mẫu trong giai đoạn hạ tải trong khi backend vẫn còn hoạt động; giai đoạn thiết lập lại cuối cùng sau đó đã hoàn thành và báo cáo dọn dẹp cuối cùng đã dừng lại. Đây không phải là lỗi dọn dẹp.

## 5. So sánh phần cứng

Run 04 khớp Run 01 và 03 trên tất cả các trường so sánh ngoại trừ `hardware.cpu_model`:

| Trường | Run 01/03 | Run 04 | Kết quả |
|---|---|---|---|
| Mẫu CPU | AMD EPYC 7B12 | Intel(R) Xeon(R) CPU @ 2.20GHz | **Không khớp** |
| Lõi logic | 4 | 4 | Khớp |
| Hạn ngạch CPU / kỳ | `400000 100000` (lõi 4.0) | `400000 100000` (lõi 4.0) | Khớp |
| CPU được cấp | `0-3` (CPU 4) | `0-3` (CPU 4) | Khớp |
| `memory_total_bytes` | 33,658,159,104 | 33,658,159,104 | Khớp; 0-byte delta, trong phạm vi dung sai 1 MiB |
| Giới hạn bộ nhớ Cgroup / giới hạn đã giải quyết | 32,212,254,720 byte | 32,212,254,720 byte | Khớp chính xác |
| Hệ điều hành / hạt nhân | Ubuntu 24.04 / `6.18.55+` | Ubuntu 24.04 / `6.18.55+` | Khớp |
| Nhận dạng ảnh môi trường chạy | `73b7688c6b0298bb811a52b1b22d66eac3bb3fdc7f0da53b3ac4b46db031c2ec` | Tương tự | Khớp |
| Khóa chuỗi công cụ và benchmark | Tương tự | Tương tự | Khớp |

`compare_manifests.py` cập nhật đã được áp dụng riêng cho Run 04 so với Run 01 và Run 03. Cả hai kết quả đều là `comparable=false`; sự không phù hợp duy nhất trong mỗi mẫu là mẫu CPU. Dung sai 1 MiB `MemTotal` được thỏa mãn và không ghi đè cổng kiểu CPU.

## 6. Trạng thái kết luận và tổng hợp

**Kết luận Run 04: `INCOMPARABLE`.** Gói bằng chứng, các điều kiện của lượt chạy chính thức, giao thức, cấu trúc tải, thao tác đặt lại, dữ liệu giám sát, dọn dẹp và quét bí mật đều hợp lệ. Phần cứng khác với nhóm so sánh AMD, nên không thể nhận Run 04 vào nhóm này với trạng thái `ACCEPTED`. Đây không phải là trường hợp bộ công cụ chạy thử từ chối bằng chứng.

Nhóm AMD vẫn ở mức **2 được chấp nhận khi dùng hết 3 tối thiểu**: Run 01 và Run 03. Run 02 và Run 04 đều bị loại trừ do phần cứng Intel Xeon. **Chưa tiếp tục với G2.5 Multi-run Aggregation.** Chưa đạt được nhóm so sánh AMD tối thiểu ba lần chạy.

---

Đánh giá độc lập về bằng chứng Run 04 được lưu trữ chống lại các lần chạy 01 và 03. ZIP bằng chứng chỉ ở chế độ đọc; không có benchmark nào được chạy lại.
