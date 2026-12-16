# Tài liệu ByteMe

Trang này dẫn đến tài liệu thiết kế ban đầu của hệ thống đặt món ByteMe và báo cáo cải tiến kiến trúc. Xem [đề bài phase 1 và phase 2](2026.md) để biết yêu cầu của hai giai đoạn.

## Phase 1 — Thiết kế ban đầu

| Tài liệu | Nội dung |
|---|---|
| [Đặc tả ca sử dụng](Project%20KTPM.md) | Nghiệp vụ, vai trò người dùng và các thao tác trên hệ thống. |
| [Kiến trúc hệ thống](architecture-single-restaurant.md) | Phân tầng ứng dụng và luồng xử lý đơn hàng. |
| [Thiết kế cơ sở dữ liệu](database-design.md) | Lược đồ MySQL, quan hệ và ràng buộc dữ liệu. |
| [Báo cáo bảo mật](security-report.md) | Kết quả đánh giá bảo mật và kiểm tra quyền truy cập. |
| [Kết quả đo tải Phase 1](../kaggle/results/phase1-baseline/README.md) | Kịch bản và kết quả đo tải của hệ thống ban đầu. |

## Phase 2 — Cải tiến kiến trúc

Phase 2 cải tiến tính nhất quán khi ghi đồng thời, hiệu năng truy xuất danh sách đơn, ranh giới phụ thuộc giữa các tầng và chính sách phân quyền.

- [Mục lục Phase 2](phase2/README.md) dẫn đến khảo sát, quyết định kiến trúc, thực nghiệm và hướng dẫn sử dụng.
- [Đánh giá trước và sau cải tiến](phase2/04-experiments/11-before-after-evaluation.md) trình bày kết quả đo, điều kiện so sánh và các đánh đổi.
