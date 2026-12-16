# Tài liệu ByteMe Phase 2

Phase 2 khảo sát hệ thống đặt món ByteMe, giải thích các quyết định kiến trúc và đánh giá trước và sau cải tiến. Báo cáo tập trung vào bốn nội dung: tính nhất quán khi ghi đồng thời, hiệu năng truy xuất danh sách đơn, ranh giới phụ thuộc giữa các tầng và phân quyền từ chối theo mặc định.

## Mục lục

| Thứ tự | Nội dung | Tài liệu |
|---|---|---|
| 01 | Tổng quan | [Bài toán và câu hỏi đánh giá](01-project-overview.md) |
| 02 | Yêu cầu và cơ sở đối chiếu | [Phạm vi, thuộc tính chất lượng và mốc so sánh](02-requirements-and-baseline.md) |
| 03 | Kiến trúc | [Khảo sát hệ thống](03-architecture/03-system-assessment.md), [quyết định kiến trúc](architecture-decisions.md), [thiết kế sau cải tiến](03-architecture/05-improved-architecture.md), [sơ đồ](03-architecture/06-diagrams.md), [ma trận truy vết](03-architecture/07-traceability.md) |
| 04 | Thực nghiệm | [Chỉ mục thực nghiệm](04-experiments/README.md), [phương pháp](04-experiments/02-methodology.md), [kết quả từng phiên](04-experiments/10-run-results.md), [đánh giá trước và sau](04-experiments/11-before-after-evaluation.md) |
| 05 | Kết luận | [Kết quả, đánh đổi và hướng đánh giá tiếp theo](05-conclusion.md) |
| 06 | Hướng dẫn | [Triển khai](06-guides/01-deployment.md), [API](06-guides/02-api.md), [kiểm thử](06-guides/03-testing.md), [tái lập phép đo](06-guides/04-benchmark-reproduction.md) |

## Tài liệu tham khảo và bằng chứng

- [Đề bài đồ án](../2026.md) và [đặc tả ca sử dụng Phase 1](../Project%20KTPM.md).
- [Chỉ mục bằng chứng](evidence/index.md) và [nguồn gốc mã nguồn, JAR và phép đo](evidence/provenance.md).
- [Chỉ mục lưu trữ](archive/README.md) dẫn đến bản khảo sát, quyết định gốc và hồ sơ nghiệm thu theo thời điểm.
