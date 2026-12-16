# Cách đọc bằng chứng Phase 2

Thư mục này giữ record gốc của các phép kiểm, không phải một bộ dữ liệu đã được viết lại theo báo cáo. [Chỉ mục](index.md) nối từng kết quả với file nguồn; [provenance](provenance.md) nối source commit, JAR, bundle, manifest và checksum. Đọc [phương pháp](../04-experiments/02-methodology.md) trước khi đối chiếu các nhóm benchmark.

Một chuỗi kiểm chứng đầy đủ đi từ **source/JAR → bundle manifest → notebook và runtime → ZIP gốc → validation record → aggregate → bảng/biểu đồ trong báo cáo**. ZIP chứa manifest phiên và `SHA256SUMS.txt`; record kiểm CRC, checksum, profile và điều kiện so sánh. Aggregate chỉ tổng hợp các phiên hợp lệ, còn ZIP lỗi, smoke và phiên khác phần cứng vẫn được giữ để giải thích việc chọn mẫu.

Các hồ sơ có ngày lập khác nhau có thể ghi trạng thái tại thời điểm đó. [Bảng trạng thái](acceptance-status.md) ghi nhận mốc lập báo cáo; [tracker tại commit nguồn](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/TASK_TRACKER.md) là ảnh chụp lịch sử, không tự chứng minh approval sau thời điểm ấy. Không sửa raw ZIP, log, notebook, manifest hay checksum để khớp với lời văn của tài liệu mới.
