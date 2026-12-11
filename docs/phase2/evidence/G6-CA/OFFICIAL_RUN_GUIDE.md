# G6-CA — Hướng dẫn official AFTER v2 dùng chung

**Trạng thái 10/12/2026:** [notebook official dùng chung](../../../../kaggle/script/byteme_phase2_g6ca_after_v2_official.ipynb) đã [qua preflight tĩnh](OFFICIAL_NOTEBOOK_PREFLIGHT.json); **chưa có official run hợp lệ**. [Smoke `574910d`](SMOKE_RUNTIME_REPORT_574910d.md) PASS là evidence chuẩn bị. Chủ dự án đã cho phép chạy official trên candidate `574910d` để hoàn thành AFTER v2 trước khi gửi Hoàng formal review một lần. Đây là **technical authorization để chạy**, không phải formal approval hay nghiệm thu Code Freeze. Hoàng formal review và Code Freeze mới vẫn pending; G6-CA giữ `IN_PROGRESS`.

**Cập nhật sau attempt Run 01:** [ZIP FAIL gốc](g6ca-after-v2-run1-20261210T034951Z-725579ffe7194119836039a1656bdb3f-evidence.zip) được giữ nguyên; [phân tích](RUN1_HARNESS_FAILURE_ANALYSIS.md) xác định socket MySQL dài 199 byte vì notebook cũ lặp `RUN_ID` trong thư mục runtime. Attempt này `HARNESS_FAILURE`, không phải official run hợp lệ. Notebook hiện tại kiểm socket trước bootstrap; [preflight](OFFICIAL_NOTEBOOK_PREFLIGHT.json) đo 103 byte cho Run 01–03 mẫu. Chưa retry hay có kết quả official mới.

## Đầu vào và khóa

| Mục | Giá trị |
| --- | --- |
| Application source | `574910d8f1f11c6100c225fd4fa6961e831b81e2` |
| JAR SHA-256 | `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699` |
| Bundle manifest SHA-256 | `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345` |
| Protocol/config | `510f6415b6af535ceec77213f0b0c7d5082123f7` / `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` |
| Official dataset | Profile `standard`, checksum kỳ vọng `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` |
| Toolchain | Cùng private portable Dataset đã dùng cho smoke G6-CA: Java 21.0.13, MySQL 8.4.13, k6 0.55.2, libaio package SHA-256 `433212b33e26d424605c01cec1de33b63f2cc12870987b4cb7b3625baba66a19` |

Bundle local nằm tại `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-CA-CANDIDATE\after-bundle-574910d8f1f11c6100c225fd4fa6961e831b81e2`. Dùng Dataset private AFTER v2 `byteme-phase2-after-v2-g6ca-574910d`, chứa đúng nội dung bundle ở root (`application.jar`, `bundle-manifest.json`, `benchmark-kit/`, `build/`, `schema.sql`). Gắn đúng Dataset bundle này và Toolchain Dataset; không gắn AFTER v1/BEFORE, JAR rời hoặc database dùng chung.

## Chạy trên Kaggle theo technical authorization

1. Import cùng notebook trên vào **session Kaggle CPU mới** cho từng attempt, Accelerator **None**, Internet **Off**. Đặt `RUN_NUMBER = 1`, `2`, `3`, ... ở code cell đầu; tăng số cho run kế tiếp. Nếu cần chạy lại một số run, giữ số đó và lưu attempt mới riêng. Không thay các SHA, runner, workload hoặc ngưỡng. Cell đầu kiểm bytes JAR/manifest/configuration và đúng một runtime G2.5 trong bundle; nếu sai, dừng và kiểm lại Dataset.
2. Chọn **Run All đúng một lần**. Cell workload duy nhất gọi `session.run_official(expected_application_sha=FROZEN_SOURCE_SHA)`. Runner G2.5 giữ profile `standard`, warm-up, W1/W2/W3, reset, telemetry, cleanup và secret scan. Không chạy lại từng cell hoặc dùng notebook smoke.
3. Notebook tạo `RUN_ID` dạng `g6ca-r<RUN_NUMBER>-<UTC>-<UUID>` và kiểm trước rằng socket ở `/kaggle/working/g6ca/<RUN_ID>/mysql-runtime/mysql.sock` dài không quá 107 byte. Bootstrap và thư mục runtime riêng theo `RUN_ID`. Tải ZIP gốc `/kaggle/working/g6ca/<RUN_ID>-evidence.zip` dù runner báo `PASS` hay `FAIL`. Ghi `RUN_NUMBER`, `RUN_ID`, SHA-256 và status; giữ mọi attempt riêng, không ghi đè ZIP AFTER v1, smoke hoặc ZIP Run 01 FAIL.
4. Sau khi tải ZIP, kiểm integrity và manifest, so với các Intel BEFORE bằng **comparator repository G2.5 đã nghiệm thu** (Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`), không dùng comparator lịch sử trong bundle. Xác minh dataset `standard`, hardware Intel/cgroup/image, toolchain/binary hash, source/JAR/configuration/workload; phân loại attempt `VALID`, `INVALID` hoặc `INCOMPATIBLE`. Giữ raw W3 và diễn giải C4 theo quy tắc đã chốt, không sửa count hay threshold.

Một attempt đơn lẻ không đủ minimum. Smoke PASS và runner PASS không thay cho phân loại official, minimum **≥3 Intel official run hợp lệ cùng application SHA**, hoặc đánh giá BEFORE/AFTER. Kết quả official của treatment cũ vẫn độc lập.
