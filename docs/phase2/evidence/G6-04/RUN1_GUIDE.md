# G6-04 — Hướng dẫn chạy official AFTER Run 1 trên Kaggle

## Phạm vi và đầu vào đã khóa

Đây là **một** official run `standard`, dựa trên [notebook official G2.5](../../../../kaggle/script/byteme_phase2_g25_official.ipynb) và [notebook AFTER Run 1](../../../../kaggle/script/byteme_phase2_g604_after_official_run1.ipynb). Run 1 chưa thực hiện ở thời điểm viết hướng dẫn. Huy đã cho phép ngoại lệ chuyển tiếp kỹ thuật từ G6-01/02/03; formal review của Hoàng vẫn chờ, không được ghi là approval. PR #19 vẫn riêng; nhánh chuẩn bị là `test/g6-official-runs` stacked trên `test/g6-benchmark-after`.

| Đầu vào | Danh tính phải giữ |
| --- | --- |
| Frozen source G5-07 | `780193d86361833453c771c74174de83f9b55c0b` |
| JAR trong AFTER bundle | SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` |
| G6-01 AFTER bundle | `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-01\after-bundle-780193d86361833453c771c74174de83f9b55c0b`; `bundle-manifest.json` SHA-256 `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11` |
| Protocol/config | G2.5 protocol SHA `510f6415b6af535ceec77213f0b0c7d5082123f7`; configuration SHA-256 `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` |
| Toolchain Dataset | Cùng portable Dataset đã dùng trong smoke G6-03: Java 21.0.13, MySQL 8.4.13, k6 0.55.2, libaio package SHA-256 `433212b33e26d424605c01cec1de33b63f2cc12870987b4cb7b3625baba66a19`. Comparator official kiểm tra thêm binary hash và hardware fingerprint. |
| Dataset profile | `standard` do G2.5 runner tạo, checksum kỳ vọng từ Intel BEFORE `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`; khác smoke fixture. |

## Upload và cấu hình notebook

1. Dùng Kaggle Dataset **private** chứa **nguyên thư mục AFTER bundle G6-01** ở bảng trên: `application.jar`, `bundle-manifest.json`, `benchmark-kit/` (gồm schema, configuration, profiles, workloads và G2 runtime), `build/`. Giữ cấu trúc tương đối và mọi bytes. Không đưa JAR vào Git; không dùng bundle BEFORE hoặc chạy script tạo bundle/JAR trên Kaggle. Bundle có 21 file trong manifest và 22 file vật lý tính cả manifest.
2. Gắn Dataset private AFTER bundle đó và **đúng Toolchain Dataset portable đã dùng cho G6-03 smoke** vào notebook. Không gắn thêm bundle/JAR hoặc dataset database dùng chung. Tạo notebook từ `kaggle/script/byteme_phase2_g604_after_official_run1.ipynb`; file notebook không cần đưa vào Dataset.
3. Chọn **CPU**, Accelerator `None`, **Internet Off** và **session mới**. Notebook tự tìm đúng một `bundle-manifest.json` dưới `/kaggle/input`, xác minh frozen source/JAR/configuration theo bytes, chuẩn bị toolchain bằng G2 runtime và kiểm tra đang chạy trên Kaggle. Không cần sửa biến; các SHA/đường dẫn lock đã cố định. Nếu cell đầu báo có nhiều manifest hoặc hash sai, dừng và kiểm tra Dataset, không sửa giá trị kỳ vọng.
4. Chọn **Run All đúng một lần**. Cell workload duy nhất gọi `session.run_official(expected_application_sha=FROZEN_SOURCE_SHA)` với profile `standard`; warm-up, W1/W2/W3, 15 vòng mỗi scenario, reset, telemetry, cleanup và packaging dùng nguyên G2.5 runner. Không chạy lại từng cell, không chạy `run_smoke()` hoặc đổi duration/rate/fixture.

## Sau Run All

1. Tải **ZIP gốc** `/kaggle/working/byteme-g604-after/g604-after-run1-<UTC>-evidence.zip` trước khi session hết hạn, kể cả khi runner báo `FAIL`. Lưu SHA-256 do cell cuối in ra cùng run ID và status. Giữ nguyên ZIP; đừng sửa raw log/JSON hoặc `SHA256SUMS.txt`.
2. Cell cuối kiểm tra ZIP CRC, checksum từng entry, frozen treatment/configuration trong run manifest và in `standard_dataset_match`. Đây là kiểm tra ban đầu. Sau khi tải ZIP về repository, phải kiểm tra lại checksum ZIP và phân loại `VALID`, `INVALID` hoặc `INCOMPATIBLE` bằng **comparator repository G2.5 đã nghiệm thu** (`benchmarks/phase2/kaggle/compare_manifests.py`, Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`) với manifest Intel BEFORE đã khóa; không dùng comparator lịch sử nằm trong bundle.
3. Đối chiếu source/JAR, dataset `standard`, configuration/workload, hardware Intel/cgroup/image và toàn bộ toolchain/binary hash. `runner status=PASS` chỉ nói protocol/evidence hoàn chỉnh; không tự kết luận run comparable hay đạt các ngưỡng ứng dụng/hiệu năng. Nếu mất khóa hoặc thiếu evidence, giữ ZIP và phân loại theo nguyên nhân thực tế; không chạy lặp chỉ để có màu xanh.
4. Giữ cả `w3/result.json` và `w3/validation.json` nguyên vẹn. Khi đánh giá C4, dùng [quy tắc bổ sung đã chốt](../G6-03/C4_OUTCOME_EVALUATION_RULE.md) trên HTTP outcome **và** trạng thái DB, áp dụng như nhau cho ba Intel BEFORE run và AFTER; trình bày song song count raw của harness và count sau phân định. Không thay threshold 0/45. Run 1 đơn lẻ chưa đủ minimum gate G6-09.

G6-04 chỉ có thể hoàn tất sau khi Run 1 thực sự được thực hiện, ZIP lưu, checksum và phân loại được ghi. Hướng dẫn này không tuyên bố đã chạy official benchmark.
