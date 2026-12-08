# G6-06 — Hướng dẫn chạy official AFTER Run 3 trên Kaggle

Run 3 dùng [notebook riêng](../../../../kaggle/script/byteme_phase2_g606_after_official_run3.ipynb) và **session Kaggle mới**. Huy cho phép chuyển tiếp từ [Run 1 `VALID`](../G6-04/RUN1_VALIDATION_REPORT.md) và [Run 2 `VALID`](../G6-05/RUN2_VALIDATION_REPORT.md); formal review thực hiện sau theo Stacked PR. Giữ nguyên ZIP/kết quả Run 1 (8 HTTP 409 ở W2) và Run 2 (5 HTTP 409 ở W2); không chạy lại các run đó để thay đổi mẫu.

## Đầu vào và cấu hình

1. Gắn Kaggle Dataset **private** chứa nguyên thư mục AFTER bundle G6-01: `application.jar`, `bundle-manifest.json`, `benchmark-kit/`, `build/`. Giữ nguyên cấu trúc và bytes. Frozen source SHA `780193d86361833453c771c74174de83f9b55c0b`; JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`; bundle manifest SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`.
2. Gắn **cùng Toolchain Dataset portable** đã dùng cho smoke G6-03 và hai official run trước. Notebook phải tìm đúng một `bundle-manifest.json` trong `/kaggle/input`. Không gắn bundle BEFORE, JAR khác hoặc database dùng chung.
3. Tạo notebook Kaggle từ `kaggle/script/byteme_phase2_g606_after_official_run3.ipynb`; chọn **CPU**, Accelerator `None`, Internet **Off**, session **mới**. Không sao chép working directory hoặc state của Run 1/2. Không cần thay biến nào trong notebook; frozen SHA và configuration lock đã cố định.
4. Chạy **Run All đúng một lần**. Cell workload gọi `session.run_official(expected_application_sha=FROZEN_SOURCE_SHA)` với profile `standard`. G2.5 runner giữ warm-up, W1/W2/W3, reset, telemetry, cleanup và packaging như các run trước. Không chạy riêng lẻ/lặp cell workload hoặc đổi duration, rate, fixture và acceptance threshold.

## Evidence cần tải về

- Tải **ZIP gốc** `/kaggle/working/byteme-g606-after/g606-after-run3-<UTC>-evidence.zip`, kể cả khi runner báo `FAIL`. Ghi run ID, runner status và SHA-256 ZIP do cell cuối in ra. Giữ nguyên `SHA256SUMS.txt`, raw W2/W3 và log trong ZIP.
- Sau khi tải về, xác minh ZIP checksum, frozen source/JAR, dataset `standard`, official gates và telemetry. So sánh runtime manifest với [Intel BEFORE baseline đã khóa](../g2.5/2026-11-21/before-baseline-intel.json) bằng **comparator repository G2.5 đã nghiệm thu** (`benchmarks/phase2/kaggle/compare_manifests.py`, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`), không dùng comparator lịch sử trong bundle. Phân loại `VALID`, `INVALID` hoặc `INCOMPATIBLE` từ evidence; runner `PASS` chưa đủ để kết luận comparability.
- Giữ raw C4 và áp dụng [quy tắc đánh giá bổ sung](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) như nhau cho BEFORE/AFTER; báo cáo song song raw count và count sau phân định, giữ ngưỡng 0/45. Không loại run lỗi. Chỉ G6-09 chốt minimum ≥3 Intel run hợp lệ sau khi xác minh đầy đủ.

G6-06 hiện chỉ **được chuẩn bị**; chưa có ZIP Run 3 hoặc kết quả phân loại.
