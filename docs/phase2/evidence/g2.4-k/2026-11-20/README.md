# Bằng chứng G2.4-K — 2026-11-20 (Asia/Saigon)

G2.4-K điều chỉnh bộ chuẩn bị benchmark local đã đạt để chạy trên nền tảng Kaggle CPU theo yêu cầu giảng viên. Khi lập hồ sơ này chưa có môi trường Kaggle để chạy, nên chưa thực hiện smoke test hoặc benchmark G2.5 chính thức.

## Trạng thái

- Bước chuẩn bị G2.4 trên máy local vẫn **PASS** cho phát triển và tích hợp.
- Kaggle được chọn làm nền tảng chính thức để so sánh trước và sau.
- Hiện thực bộ thích ứng Kaggle và kiểm tra tĩnh: **PASS**.
- Xác minh thực tế chuỗi công cụ, dịch vụ, tải và thao tác đặt lại trên Kaggle: **PENDING**.
- Kết quả chung G2.4-K: **PARTIAL**.
- Điều kiện sẵn sàng G2.5: **BLOCKED/PENDING** cho đến khi smoke test Kaggle thực và bằng chứng phần cứng có thể so sánh đều đạt.

## Bằng chứng về quyền truy cập

Máy chuẩn bị không có lệnh `kaggle`, `KAGGLE_USERNAME`, `KAGGLE_KEY`, `KAGGLE_API_TOKEN` hoặc `~/.kaggle/kaggle.json`. Vì vậy, hồ sơ này không khẳng định đã chạy trên Kaggle.

## Artifact đã hiện thực

- `kaggle/script/byteme_phase2_g24k.ipynb`
- `benchmarks/phase2/kaggle/kaggle_runtime.py`
- `benchmarks/phase2/kaggle/configuration-lock.json`
- `benchmarks/phase2/kaggle/prepare_bundle.ps1`
- `benchmarks/phase2/kaggle/compare_manifests.py`
- `benchmarks/phase2/kaggle/generate_notebook.py`
- `benchmarks/phase2/kaggle/README.md`
- chế độ MySQL trực tiếp tùy chọn trong trình tạo dữ liệu dùng chung và bộ công cụ chạy W3

Notebook lịch sử `kaggle/script/byteme_kaggle_benchmark.ipynb` không bị sửa.

## Kiểm tra đã thực hiện

- Phân tích cú pháp Python AST: PASS.
- Phân tích cú pháp PowerShell: PASS.
- Phân tích JSON khóa cấu hình: PASS.
- Phân tích JSON notebook và AST của mọi ô mã: PASS.
- Chạy thử tại local bước tạo gói: PASS, 14 file, không có checksum sai.
- Diff của mã thực thi so với mốc gốc (`510f641…` so với HEAD hiện tại của repository/bộ công cụ): không có khác biệt.

Bước chạy thử chỉ dùng JAR giả không thực thi được để xác minh đóng gói và nguồn gốc; đó không phải smoke test backend hay Kaggle.

Xem `static-validation.md`, `access-audit.txt`, checksum mã nguồn và manifest SHA-256 gốc trong thư mục này.
