# Tài liệu ByteMe Phase 2

Giai đoạn này đánh giá hệ thống đặt món ban đầu và cải tiến bốn điểm: tính nhất quán của đơn hàng, giỏ hàng và tồn kho khi ghi đồng thời; truy xuất danh sách đơn; chiều phụ thuộc giữa các tầng; và phân quyền từ chối theo mặc định. Các kết quả được đối chiếu với mã nguồn, phép kiểm có mục tiêu và các phiên đo trên Kaggle. [Tổng quan dự án](01-project-overview.md) nêu câu hỏi đánh giá và phạm vi kết luận.

| Nội dung | Tài liệu |
|---|---|
| Hệ thống ban đầu, thiết kế cải tiến và sơ đồ | [Kiến trúc](03-architecture/03-system-assessment.md), [thiết kế cải tiến](03-architecture/05-improved-architecture.md), [sơ đồ](03-architecture/06-diagrams.md) |
| Bốn quyết định kiến trúc | [Đồng thời và giao dịch](03-architecture/04-decisions/01-concurrency-and-transactions.md), [truy xuất danh sách đơn](03-architecture/04-decisions/02-efficient-order-reading.md), [ranh giới phụ thuộc](03-architecture/04-decisions/03-dependency-boundaries.md), [phân quyền từ chối theo mặc định](03-architecture/04-decisions/04-fail-closed-authorization.md) |
| Vấn đề, quyết định, mã nguồn và phép kiểm | [Ma trận truy vết](03-architecture/07-traceability.md) |
| Phương pháp, kết quả từng lần chạy, phân tích trước và sau | [Thực nghiệm](04-experiments/README.md), [đánh giá trước và sau](04-experiments/11-before-after-evaluation.md) |
| Triển khai, API, kiểm thử và tái lập phép đo | [Triển khai](06-guides/01-deployment.md), [API](06-guides/02-api.md), [kiểm thử](06-guides/03-testing.md), [tái lập phép đo tải](06-guides/04-benchmark-reproduction.md) |
| Dữ liệu gốc, nguồn mã và giới hạn truy vết | [Chỉ mục bằng chứng](evidence/index.md), [nguồn gốc mã và tệp đo](evidence/provenance.md) |
| Kết quả và đánh đổi | [Kết luận](05-conclusion.md) |

[Trạng thái nghiệm thu](evidence/acceptance-status.md) ghi kết quả kỹ thuật và tình trạng xem xét tại ngày công bố.

Các hồ sơ lịch sử gồm [yêu cầu và mốc đối chiếu ban đầu](02-requirements-and-baseline.md), [quyết định kiến trúc đã duyệt](architecture-decisions.md) và [chỉ mục lưu trữ](archive/README.md). Chúng ghi lại yêu cầu, lựa chọn và trạng thái tại từng thời điểm.
