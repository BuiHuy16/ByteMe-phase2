# G2.5 — hệ thống ban đầu, phiên chính thức Run 02 — Nghiệm thu độc lập

**Kết luận: `INCOMPARABLE`**

Run 02 là bằng chứng chính thức hợp lệ khi xét riêng nhưng không thuộc nhóm so sánh của Run 01. Kiểu CPU trên Kaggle khác nhau và tổng dung lượng bộ nhớ khác nhau 4,096 byte. Cả hai đều là trường so sánh được cố định. Run 02 phải được loại trừ khỏi tổng hợp với Run 01.

## 1. Phạm vi và nhận dạng bằng chứng

Quá trình đánh giá này đã kiểm tra gói bằng chứng Run 02 có tên trong tác vụ và so sánh nó trực tiếp với gói bằng chứng Run 01 được xác định riêng biệt và được chấp nhận trước đó. Báo cáo cục bộ cho Run 01 xác định ZIP của nó và ID chạy; hai ID không thể thay thế cho nhau.

| Mục | Run 02 | Tham khảo Run 01 |
|---|---|---|
| Bằng chứng ZIP | `g25-before-20261121T103301Z-evidence.zip` | `g25-before-20261121T081712Z-evidence.zip` |
| Mã phiên chạy | `g25-before-20261121T103301Z` | `g25-before-20261121T081712Z` |
| Kích thước ZIP | 10,764,705 byte | 9,334,843 byte |
| ZIP SHA-256 | `7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17` | `f38404aa04d631a8312a0570cb1a9584288ecbf1f6a0e0c26130125c444ad38d` |
| Khoảng thời gian chạy (UTC) | 2026-11-21 10:33:01–10:43:04 | 2026-11-21 08:17:12–08:26:51 |

Đường dẫn lưu trữ Run 02: `docs/phase2/evidence/g2.5/2026-11-21/g25-before-20261121T103301Z-evidence.zip`.

`BYTEME_PHASE2_FULL_ROADMAP_HANDOFF_2026-11-21.md` được yêu cầu không có trong kho tệp không gian làm việc. Các tham chiếu G2.5 có sẵn đã được kiểm tra là các phần `run-01/acceptance.md`, `G2.5.2-LOCAL-ACCEPTANCE.md`, `FINAL-RESET-RATE-LIMIT-REMEDIATION.md`, `VMRSS-REMEDIATION.md` và G2.5 trong `docs/phase2/02_BASELINE_BENCHMARK.md`. Việc chuyển giao bị thiếu không được suy ra hoặc xây dựng lại.

## 2. Tính toàn vẹn, bản kê khai và nguồn gốc của ZIP

- ZIP mở thành công; Các mục 63; `ZipFile.testzip()` báo cáo không có lỗi CRC.
- `SHA256SUMS.txt` chứa mã băm tệp 62. Tất cả 62 đều được tính toán lại từ byte lưu trữ và khớp; không có mục dữ liệu nào bị thiếu, không khớp hoặc không được liệt kê (tệp checksum không tự checksum).
- `official-result.json`: `status=PASS`, `official_benchmark=true`, `requested_official_benchmark=true`, `profile=standard`, `classification=VALID_BASELINE_MEASUREMENT`, `error=null`.
- `official/protocol-validation.json`: `harness_valid=true`; trình tự pha chính thức đã hoàn tất và theo thứ tự được cố định.
- Đường cơ sở ứng dụng/giao thức SHA: `510f6415b6af535ceec77213f0b0c7d5082123f7`.
- SHA của repository: `4418a8dd76192f6da3437968d9d8a31a4566e72b`.
- Ứng dụng JAR SHA-256: `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98`. Chạy bảng kê khai, bảng kê khai gói và mục nhập application.jar của gói đồng ý. Run 01 mang cùng một ứng dụng SHA, SHA của repository và JAR SHA.
- Khóa cấu hình SHA-256: `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1`.
- Nguồn tải thử SHA-256: `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f`.
- Bộ dữ liệu logic SHA-256: `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`.
- Ba hàm băm khóa và tất cả nguồn/xuất xứ JAR ở trên khớp với Run 01.

## 3. Bằng chứng về giao thức và tải thử

Có các sự kiện giai đoạn 24 (bắt đầu và kết thúc cho mỗi giai đoạn), với thứ tự hoàn chỉnh sau: `prepare_standard → warmup → w1 → post_w1 → reset_after_w1 → w2 → post_w2 → reset_after_w2 → w3 → post_w3 → cooldown → final_reset`. Khởi động được đánh dấu là loại trừ khỏi số liệu chính thức. Thời lượng và tải phù hợp với khóa tiêu chuẩn: khởi động 60 giây; W1 và W2 180 giây; W3 có 15 vòng cho mỗi kịch bản; giai đoạn hạ tải 30 giây.

| Tải thử | Thời lượng / khối lượng | Lỗi và phát hiện | Bộ công cụ chạy thử |
|---|---|---|---|
| W1 | 180,032 ms; Yêu cầu 3,602; 10/5/5 RPS | 0 kiểm tra không thành công; 0 HTTP/lỗi ứng dụng; P95 42.63 ms, P99 49.28 ms; thông lượng 20.008 yêu cầu/s | hợp lệ |
| W2 | 180,066 ms; Yêu cầu 82,726; 10 VU | 10 không kiểm tra được/từ chối theo nghiệp vụ (0.0121%); Lỗi máy chủ 0; P95 37.05 ms, P99 53.96 ms; thông lượng 459.422 yêu cầu/s | hợp lệ |
| W3 | Vòng 15 trong mỗi kịch bản 3 | `admin_stock_vs_checkout`: vi phạm không thể tuần tự hóa trong các vòng 4–15 (12/15); `same_cart_checkout`: lỗi máy chủ ở vòng 14; không vi phạm trong các tình huống khác | hợp lệ |

Từ chối W2 và phát hiện lỗi máy chủ/tính nhất quán của W3 là kết quả của ứng dụng. Chúng được ghi lại bởi một bộ bộ công cụ chạy thử đạt điều kiện hợp lệ và không phải lỗi giao thức hay lỗi bộ công cụ chạy thử. Số lượng của chúng không nhất thiết phải khớp với Run 01: Run 01 đã ghi lại số lần từ chối theo nghiệp vụ 16 W2 và các vòng vi phạm/lỗi W3 khác nhau. Những biến thể đó không xác định khả năng so sánh hoặc vô hiệu hóa lần chạy này.

## 4. Tập dữ liệu, đo từ xa, dọn dẹp và bí mật

- Chuẩn bị ban đầu, đặt lại sau W1, đặt lại sau W2 và đặt lại cuối cùng, mỗi báo cáo đều báo cáo tất cả các bất biến đều đạt và cùng một logic SHA-256 `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`. `reset_matches_initial=true`; kết quả nhất quán sau W1/W2/W3 đều là `CONSISTENT`.
- Mỗi W1 và W2 bao gồm mẫu tài nguyên của tiến trình 549 (183 mẫu cho mỗi tiến trình dành cho backend, MySQL và driver); W3 bao gồm 18 (mỗi 6). Tính đầy đủ của CPU/RSS phù hợp với mọi tải thử. I/O của tiến trình không khả dụng cho 183 hàng trên mỗi W1/W2 và 6 W3, được ghi trong sidecar `resources.unavailable.jsonl` thay vì được biểu thị bằng 0.
- Bằng chứng JVM bao gồm `logs/gc.log` (171,091 byte) và `logs/backend.log`. Bằng chứng của MySQL bao gồm nhật ký máy chủ và ảnh chụp nhanh đo từ xa trước/sau cơ sở dữ liệu cho W1, W2 và W3, bao gồm kết nối, truy vấn, dữ liệu InnoDB và Performance Schema.
- Dọn dẹp báo cáo thành công; backend và MySQL đã dừng; bí mật thời gian chạy bị xóa; không có lỗi dọn dẹp. Quá trình quét bí mật được ghi lại không có vi phạm nào.
- `environment/backend-lifecycle.json` ghi lại backend còn hoạt động trong mẫu giai đoạn hạ tải chính thức. Mẫu đó rõ ràng là trong giai đoạn hạ tải; giai đoạn thiết lập lại cuối cùng đã hoàn thành sau đó và bằng chứng dọn dẹp cuối cùng thành công cho thấy việc ngừng hoạt động dự kiến. Đây không phải là lỗi dọn dẹp.

## 5. Cơ sở so sánh và kết luận Run 01

Bộ so sánh chính thức khóa các trường sau cùng với các trường khác: kiểu CPU, số lõi logic, tổng bộ nhớ chính xác, hình ảnh hệ điều hành/phiên bản/nhân/thời gian chạy, giới hạn nhóm, phiên bản công cụ và hàm băm thực thi, khóa cấu hình/tải thử/tập dữ liệu. Run 02 khớp với Run 01 trên tất cả các trường so sánh và xuất xứ ngoại trừ các trường phần cứng này:

| Trường được cố định | Run 01 | Run 02 | Kết quả |
|---|---|---|---|
| `hardware.cpu_model` | AMD EPYC 7B12 | Intel(R) Xeon(R) CPU @ 2.20GHz | Không khớp |
| `hardware.memory_total_bytes` | 33,658,159,104 | 33,658,155,008 | Không khớp (4,096 byte) |

Cả hai đều chạy báo cáo lõi logic 4, cùng hạn ngạch/cpuset cgroup 4-core, giới hạn bộ nhớ 32,212,254,720-byte, Ubuntu 24.04, kernel `6.18.55+`, định danh ảnh môi trường chạy `73b7688c…`, Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và các hàm băm thực thi và hàm băm khóa phù hợp. Những kết quả trùng khớp đó không ghi đè hai trường phần cứng không khớp chính xác. P95, thông lượng, số lỗi W2 và kết quả W3 khác nhau tùy theo phép đo dự kiến ​​và không phải là lý do dẫn đến kết luận này.

**Kết luận: `INCOMPARABLE`.** Gói ZIP và giao thức hợp lệ nên đây không phải là `REJECTED`. Nó không thể được chấp nhận vào nhóm so sánh của Run 01 vì kiểu CPU được cố định và bộ nhớ chính xác khác nhau. Loại trừ Run 02 khỏi quá trình tổng hợp nhóm hệ thống ban đầu với Run 01.

## 6. Hướng dẫn Run 03

Việc thực thi Run 03 có thể được tiến hành. Để vào nhóm so sánh của Run 01, bảng kê khai của nó phải khớp với các trường so sánh được cố định của Run 01, đặc biệt là kiểu CPU `AMD EPYC 7B12` và `memory_total_bytes=33658159104` chính xác, cùng với các khóa chuỗi công cụ/cấu hình/tải thử/tập dữ liệu hiện có. Run 03 hợp lệ trên dấu vân tay khác cũng sẽ là `INCOMPARABLE`. Không bao gồm Run 02 trong tổng hợp. Đánh giá này không chạy hoặc cho phép chạy lại benchmark.

---

Đánh giá độc lập được thực hiện dựa trên bằng chứng Run 02 và Run 01 được lưu trữ trên 2026-11-21. ZIP bằng chứng chỉ ở chế độ đọc; không có benchmark nào được chạy lại.

## Kiểm tra lại chính sách so sánh

Việc so sánh `hardware.memory_total_bytes` hiển thị trên máy chủ hiện cho phép chênh lệch tuyệt đối tối đa là 1 MiB. Điều này phù hợp với biến thể kế toán/trang Linux `MemTotal` nhỏ trong khi vẫn giữ chính xác giới hạn bộ nhớ nhóm hiệu quả. Theo chính sách này, chênh lệch 4,096-byte Run 01/Run 02 nằm trong giới hạn cho phép. Mẫu CPU không khớp (AMD EPYC 7B12 so với Intel Xeon) vẫn là một điều kiện loại trừ khi so sánh, vì vậy Run 02 vẫn **`INCOMPARABLE`** và bị loại khỏi tổng hợp Run 01. Bằng chứng được lưu trữ và kết quả chạy ban đầu không bị thay đổi.
