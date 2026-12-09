# G6-05 — Hướng dẫn chạy official AFTER Run 2 trên Kaggle

Run 2 dùng [notebook riêng](../../../../kaggle/script/byteme_phase2_g605_after_official_run2.ipynb) và **session Kaggle mới**. Huy cho phép chuyển tiếp từ G6-04 `VALID`; formal review sẽ thực hiện sau. Không chạy lại hoặc thay đổi [Run 1](../G6-04/RUN1_VALIDATION_REPORT.md): 8 phản hồi HTTP 409 tại W2 vẫn là outcome được đo và giữ nguyên.

## Đầu vào và cấu hình

1. Gắn Kaggle Dataset **private** chứa nguyên thư mục AFTER bundle G6-01: `application.jar`, `bundle-manifest.json`, `benchmark-kit/`, `build/`. Bundle root và 21 file được khai báo trong manifest phải giữ nguyên bytes. Frozen source SHA `780193d86361833453c771c74174de83f9b55c0b`; JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`; bundle manifest SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`.
2. Gắn **cùng Toolchain Dataset portable** đã dùng cho smoke G6-03 và official Run 1. Notebook cần tìm đúng một `bundle-manifest.json` dưới `/kaggle/input`. Không gắn bundle BEFORE, JAR khác hoặc database dùng chung.
3. Tạo notebook Kaggle từ `kaggle/script/byteme_phase2_g605_after_official_run2.ipynb`; chọn **CPU**, Accelerator `None`, Internet **Off**, session **mới**. Không sao chép working directory hoặc state từ Run 1. Notebook không có biến nào cần đổi trước khi chạy; các SHA và configuration lock đã cố định.
4. Chạy **Run All đúng một lần**. Cell workload gọi `session.run_official(expected_application_sha=FROZEN_SOURCE_SHA)` với profile `standard`; warm-up, W1/W2/W3, reset, telemetry, cleanup và packaging dùng G2.5 runner không đổi. Không chạy riêng lẻ/lặp cell workload hoặc sửa duration, rate, dataset fixture và acceptance threshold.

## Evidence cần tải về

- Tải **ZIP gốc** `/kaggle/working/byteme-g605-after/g605-after-run2-<UTC>-evidence.zip` từ session, kể cả khi runner báo `FAIL`. Ghi lại run ID, runner status và SHA-256 ZIP mà cell cuối in ra. Giữ nguyên `SHA256SUMS.txt`, raw W2/W3 và log trong ZIP.
- Sau khi tải về, đối chiếu ZIP checksum, integrity, frozen source/JAR, dataset `standard`, telemetry và các official gates. So sánh runtime manifest với Intel BEFORE baseline bằng **comparator repository G2.5 đã nghiệm thu** (`benchmarks/phase2/kaggle/compare_manifests.py`, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`), không dùng comparator lịch sử trong bundle. Phân loại run `VALID`, `INVALID` hoặc `INCOMPATIBLE` dựa trên evidence; runner `PASS` chưa đủ để kết luận comparability.
- Giữ raw C4 và áp dụng [quy tắc đánh giá bổ sung](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) như nhau cho BEFORE/AFTER; trình bày song song raw count và count được phân định, giữ ngưỡng 0/45. Không loại bất kỳ run lỗi nào. G6-09 mới quyết định minimum ≥3 Intel run hợp lệ.

G6-05 hiện chỉ **được chuẩn bị**, chưa có official Run 2 ZIP hoặc kết quả phân loại.
