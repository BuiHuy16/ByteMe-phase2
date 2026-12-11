# G6-CA — Hướng dẫn Kaggle smoke AFTER v2

**Trạng thái 09/12/2026:** notebook đã chuẩn bị và kiểm tra tĩnh; chưa chạy Kaggle. Đây là phiên bản đánh giá ứng viên; Hoàng chưa phê duyệt chính thức và Code Freeze mới chưa được nghiệm thu. Chỉ dùng profile `smoke`; không chạy phiên chính thức.

## Đầu vào cần upload

1. Dùng nguyên thư mục bundle tại `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-CA-CANDIDATE\after-bundle-778395f288bf47a2e5c1a0e6674346190cfc5afd`. Tạo **Kaggle Dataset private mới**, tên **`byteme-phase2-after-v2-g6ca-778395f`**. Upload **nội dung** thư mục bundle sao cho `bundle-manifest.json` và `application.jar` cùng nằm ở root của dataset, cùng thư mục `benchmark-kit/`, `build/` và `schema.sql`. Không upload bundle AFTER v1 vào dataset này.
2. Trước khi upload, đối chiếu `bundle-manifest.json` SHA-256 `c5d894b67266a80c2f19aa4ed25d392e3930388e37002f16cc54cda2504cfb94` và `application.jar` SHA-256 `da00132eea2da780039bcdc034371b06b94a4c9e03c492c692cd899482dd2104` với [record G6-CA](BUNDLE_RECORD.json). Source ứng dụng là `778395f288bf47a2e5c1a0e6674346190cfc5afd`.
3. Gắn **cùng private portable Toolchain Dataset đã dùng cho G6-03 AFTER v1**, chứa Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và libaio package SHA-256 `433212b33e26d424605c01cec1de33b63f2cc12870987b4cb7b3625baba66a19`. Tên/slug của dataset toolchain thuộc tài khoản Kaggle đang dùng; chọn chính dataset đã khóa cho G6-03. Chỉ gắn hai input: bundle AFTER v2 và toolchain. Không gắn BEFORE/AFTER v1, JAR rời hoặc DB dùng chung.

## Notebook và thao tác smoke

1. Upload [notebook AFTER v2](../../../../kaggle/script/byteme_phase2_g6ca_after_v2_smoke.ipynb) vào Kaggle. Chọn session CPU mới, Accelerator **None**, Internet **Off**. Gắn hai dataset trên.
2. Chọn **Run All một lần**. Notebook kiểm manifest/source/JAR/configuration trước bootstrap; runner G2 hiện hữu xác minh mọi file, chuẩn bị portable toolchain, rồi chạy `session.run_smoke()` với W1/W2/W3, smoke fixture/reset, telemetry, cleanup và secret scan. Notebook không gọi `run_official()`.
3. Run ID có tiền tố `g6ca-after-v2-smoke-`; bootstrap/output lần lượt ở `/kaggle/working/byteme-g6ca-v2-bootstrap` và `/kaggle/working/byteme-g6ca-v2-after`. Tải ZIP evidence gốc dù trạng thái `PASS` hay `FAIL`, ghi SHA-256 và giữ riêng trong `docs/phase2/evidence/G6-CA/` khi được phép lưu kết quả. Không ghi vào G6-03 hoặc bất kỳ raw ZIP AFTER v1 nào.
4. Sau khi tải ZIP về máy, dùng validator kế thừa G6-03 nhưng đã gắn định danh G6-CA:

   ```powershell
   python docs/phase2/evidence/G6-CA/validate_smoke_zip.py '<duong-dan-ZIP-v2>' --output docs/phase2/evidence/G6-CA/SMOKE_RUNTIME_REVIEW.json
   ```

   Giữ nguyên ZIP gốc. Validator đối chiếu CRC, `SHA256SUMS.txt`, treatment, configuration/workload lock, W1/W2/W3, reset, telemetry, cleanup và comparator G2.5. Smoke dùng dataset profile `smoke`; checksum của nó không được ép bằng checksum `standard` của official BEFORE. Fingerprint Intel và toolchain runtime cần đo từ run thực tế, chưa có kết quả ở bước chuẩn bị này.

[Preflight sau Việt hóa](SMOKE_NOTEBOOK_PREFLIGHT_AFTER_LOCALIZATION.json) xác nhận 5 ô mã giữ nguyên so với notebook smoke nguồn sau các thay thế định danh AFTER v2, một lời gọi `run_smoke()`, không có `run_official()`. SHA-256 notebook hiện tại là `69307278831b94e1d56dce4468364577380592a0d71aa2c897fa6a9d5c664e41`; [bản ghi sơ bộ trước Việt hóa](SMOKE_NOTEBOOK_PREFLIGHT.json) và hash lịch sử vẫn được giữ nguyên. Bundle có 21/21 file khớp manifest, JAR và checksum đã khóa. Notebook **sẵn sàng để chạy Kaggle smoke**; nghiệm thu Code Freeze và mọi benchmark chính thức vẫn chờ quyết định tiếp theo.
