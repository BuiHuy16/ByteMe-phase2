# Tài liệu ByteMe Phase 2

Báo cáo đánh giá hệ thống đặt món ByteMe theo bốn nội dung: tính nhất quán khi ghi đồng thời, hiệu năng truy xuất đơn, chiều phụ thuộc giữa các tầng và phân quyền từ chối theo mặc định.

| Nội dung | Tài liệu |
|---|---|
| Tổng quan, yêu cầu và cơ sở đối chiếu | [Tổng quan dự án](01-project-overview.md), [yêu cầu và cơ sở đối chiếu](02-requirements-and-baseline.md) |
| Hệ thống ban đầu, thiết kế cải tiến và sơ đồ | [Kiến trúc](03-architecture/03-system-assessment.md), [thiết kế cải tiến](03-architecture/05-improved-architecture.md), [sơ đồ](03-architecture/06-diagrams.md) |
| [So sánh phương án và tiêu chí kiến trúc](architecture-decisions.md) | [Đồng thời và giao dịch](03-architecture/04-decisions/01-concurrency-and-transactions.md), [truy xuất danh sách đơn](03-architecture/04-decisions/02-efficient-order-reading.md), [ranh giới phụ thuộc](03-architecture/04-decisions/03-dependency-boundaries.md), [phân quyền từ chối theo mặc định](03-architecture/04-decisions/04-fail-closed-authorization.md) |
| Vấn đề, quyết định, mã nguồn và phép kiểm | [Ma trận truy vết](03-architecture/07-traceability.md) |
| Phương pháp, kết quả từng lần chạy, phân tích trước và sau | [Thực nghiệm](04-experiments/README.md), [đánh giá trước và sau](04-experiments/11-before-after-evaluation.md) |
| Kết quả, đánh đổi và hướng đánh giá tiếp theo | [Kết luận](05-conclusion.md) |
| Triển khai, API, kiểm thử và tái lập phép đo | [Triển khai](06-guides/01-deployment.md), [API](06-guides/02-api.md), [kiểm thử](06-guides/03-testing.md), [tái lập phép đo tải](06-guides/04-benchmark-reproduction.md) |
| Dữ liệu gốc, nguồn mã và giới hạn truy vết | [Chỉ mục bằng chứng](evidence/index.md), [nguồn gốc mã và tệp đo](evidence/provenance.md) |

[Chỉ mục lưu trữ](archive/README.md) dẫn tới bản khảo sát, bản quyết định gốc và hồ sơ nghiệm thu theo mốc thời gian.
