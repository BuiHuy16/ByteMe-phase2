# Cách đọc bằng chứng Phase 2

[Chỉ mục](index.md) dẫn từ kết quả đến dữ liệu gốc. [Hồ sơ nguồn gốc](provenance.md) xác định commit mã nguồn, JAR, gói chạy và mã băm của các tệp. Điều kiện chọn nhóm so sánh nằm trong [phương pháp thực nghiệm](../04-experiments/02-methodology.md).

Đường truy vết đi từ **mã nguồn và JAR → danh mục tệp của gói chạy → notebook và môi trường → ZIP gốc → hồ sơ xác minh → dữ liệu tổng hợp → bảng và biểu đồ**. ZIP chứa thông tin phiên và `SHA256SUMS.txt`. Hồ sơ xác minh ghi CRC, mã băm, cấu hình và điều kiện so sánh. Các phiên lỗi, smoke test và phiên khác phần cứng có bằng chứng riêng để giải thích việc chọn mẫu.

Một số Markdown thuyết minh đã được dịch sang tiếng Việt để phục vụ đọc báo cáo. Bản gốc nguyên byte trước khi dịch nằm tại commit `59f58e312bf7e98e4bd3d7c39e12d56b40cae3b0`; có thể xem từng file bằng `git show 59f58e312bf7e98e4bd3d7c39e12d56b40cae3b0:docs/phase2/evidence/<đường-dẫn-trong-evidence>`. Các `SHA256SUMS` lịch sử chỉ xác minh bản gốc ở commit đó, **không xác minh bản dịch**. Không sửa manifest, checksum, log, JSON hoặc nội dung ZIP.
