# Tài liệu ByteMe Phase 2

Giai đoạn này đánh giá hệ thống đặt món ban đầu và cải tiến bốn điểm: tính nhất quán của đơn hàng, giỏ hàng và tồn kho khi ghi đồng thời; truy xuất danh sách đơn; chiều phụ thuộc giữa các tầng; và phân quyền từ chối theo mặc định. Các kết quả được đối chiếu với mã nguồn, phép kiểm có mục tiêu và các phiên đo trên Kaggle. [Tổng quan dự án](project-overview.md) nêu câu hỏi đánh giá và phạm vi kết luận.

| Nội dung | Tài liệu |
|---|---|
| Hệ thống ban đầu, thiết kế cải tiến, bốn quyết định và sơ đồ | [Kiến trúc](architecture/system-assessment.md), [thiết kế cải tiến](architecture/improved-architecture.md), [sơ đồ](architecture/diagrams.md) |
| Phương pháp, kết quả từng lần chạy, phân tích trước và sau | [Thực nghiệm](experiments/README.md), [đánh giá trước và sau](experiments/before-after-evaluation.md) |
| Triển khai, API, kiểm thử và tái lập phép đo | [Triển khai](guides/deployment.md), [API](guides/api.md), [kiểm thử](guides/testing.md), [tái lập benchmark](guides/benchmark-reproduction.md) |
| Dữ liệu gốc, nguồn mã và giới hạn truy vết | [Chỉ mục bằng chứng](evidence/index.md), [nguồn gốc artifact](evidence/provenance.md) |
| Kết quả và đánh đổi | [Kết luận](conclusion.md) |

[Trạng thái nghiệm thu](evidence/acceptance-status.md) được lưu riêng; [chỉ mục lưu trữ](archive/README.md) chỉ cách tìm lại tài liệu và bundle lịch sử. Các trang này không thay cho dữ liệu thực nghiệm hoặc quyết định nghiệm thu.
