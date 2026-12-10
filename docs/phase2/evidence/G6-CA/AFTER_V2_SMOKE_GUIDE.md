# G6-CA — Hướng dẫn Kaggle smoke AFTER v2

**Trạng thái sau khi nhận ZIP ngày 10/12/2026:** [smoke `574910d`](SMOKE_RUNTIME_REPORT_574910d.md) đã chạy và qua xác minh evidence; **chưa có official benchmark**. Hoàng chưa formal review, Code Freeze mới chưa được nghiệm thu. Các bước dưới đây ghi lại cách chuẩn bị/chạy smoke, không phải hướng dẫn chạy official Run 01.

## Dataset bundle cần tạo

1. Dùng đúng thư mục bundle:
   `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-CA-CANDIDATE\after-bundle-574910d8f1f11c6100c225fd4fa6961e831b81e2`.
2. Tạo Kaggle Dataset private mới tên **`byteme-phase2-after-v2-g6ca-574910d`**. Upload nội dung bundle để `bundle-manifest.json`, `application.jar`, `benchmark-kit/`, `build/` và `schema.sql` ở đúng root. Không thêm bundle AFTER v1, BEFORE hoặc JAR rời.
3. Đối chiếu manifest SHA-256 **`bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`**, JAR SHA-256 **`145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`** và source SHA **`574910d8f1f11c6100c225fd4fa6961e831b81e2`** với [BUNDLE_RECORD.json](BUNDLE_RECORD.json).
4. Chỉ gắn thêm cùng private portable Toolchain Dataset đã dùng cho G6-03 AFTER v1: Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và libaio package SHA-256 `433212b33e26d424605c01cec1de33b63f2cc12870987b4cb7b3625baba66a19`. Không gắn dataset khác.

## Notebook và quy trình smoke đã dùng

Import notebook hiện có đã cập nhật:
[notebook AFTER v2](../../../../kaggle/script/byteme_phase2_g6ca_after_v2_smoke.ipynb).
Chọn session Kaggle CPU mới, Accelerator **None**, Internet **Off**, gắn đúng hai dataset trên. Khi được cho phép, chọn **Run All một lần**; notebook kiểm tra manifest/source/JAR/configuration, bootstrap toolchain và chỉ gọi `session.run_smoke()`, không gọi `run_official()`.

Run ID dùng tiền tố `g6ca-after-v2-smoke-`; output ở `/kaggle/working/byteme-g6ca-v2-bootstrap` và `/kaggle/working/byteme-g6ca-v2-after`. Nếu được phép chạy, tải ZIP evidence nguyên trạng dù kết quả `PASS` hay `FAIL`, lưu riêng theo candidate `574910d` và không ghi đè hai ZIP `FAIL` lịch sử của candidate `778395f`.

Sau khi có ZIP runtime, kiểm tra bằng validator hiện có:

```powershell
python docs\phase2\evidence\G6-CA\validate_smoke_zip.py '<duong-dan-ZIP-v2>' --output docs\phase2\evidence\G6-CA\SMOKE_RUNTIME_REVIEW_574910d.json
```

Giữ ZIP gốc. Validator kiểm CRC, `SHA256SUMS.txt`, treatment, configuration/workload lock, W1/W2/W3, reset, telemetry, cleanup và comparator G2.5. Manifest smoke đã cung cấp fingerprint Intel/toolchain; so với BEFORE chỉ lệch checksum dataset vì profile `smoke`. Tất cả trường runtime phải được kiểm lại trên manifest official với profile `standard`.

[Preflight notebook](SMOKE_NOTEBOOK_PREFLIGHT_AFTER_LOCALIZATION.json) ghi nhận kiểm tra tĩnh trước khi chạy: năm code cell, một lời gọi `run_smoke()`, không có `run_official()`, và candidate hash đúng. Kết quả runtime nằm trong [ZIP gốc](g6ca-after-v2-smoke-20261210T003948Z-evidence.zip) và [validator record](SMOKE_RUNTIME_REVIEW_574910d.json); smoke này không tính là official run.
