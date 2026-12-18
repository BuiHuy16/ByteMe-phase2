# Tài liệu ByteMe

Trang này dẫn đến [đề bài Phase 1 và Phase 2 của giảng viên](2026.md), tài liệu thiết kế ban đầu và báo cáo cải tiến kiến trúc của ByteMe.

## Phase 1 — Tài liệu gốc

Tài liệu thiết kế, nghiệp vụ và đánh giá bảo mật của hệ thống ban đầu được lưu tại [`phase1-archive/`](phase1-archive/).

| Tài liệu | Nội dung |
|---|---|
| [Đặc tả ca sử dụng](phase1-archive/Project%20KTPM.md) | Nghiệp vụ, vai trò người dùng và các thao tác trên hệ thống. |
| [Kiến trúc hệ thống](phase1-archive/architecture-single-restaurant.md) | Phân tầng ứng dụng và luồng xử lý đơn hàng. |
| [Thiết kế cơ sở dữ liệu](phase1-archive/database-design.md) | Lược đồ MySQL, quan hệ và ràng buộc dữ liệu. |
| [Báo cáo bảo mật](phase1-archive/security-report.md) | Kết quả đánh giá bảo mật và kiểm tra quyền truy cập. |
| [Kết quả đo tải Phase 1](../kaggle/results/phase1-baseline/README.md) | Kịch bản và kết quả đo tải của hệ thống ban đầu. |

Bản gốc của bốn tài liệu vẫn truy xuất được tại [commit Phase 1 `510f641`](https://github.com/BuiHuy16/ByteMe-phase2/tree/510f6415b6af535ceec77213f0b0c7d5082123f7/docs). Khi đối chiếu hồ sơ lịch sử có tham chiếu đường dẫn `docs/<tên-file>`, sử dụng đường dẫn tại đúng commit được ghi trong hồ sơ.

## Phase 2 — Cải tiến kiến trúc

Phase 2 cải tiến tính nhất quán khi ghi đồng thời, hiệu năng truy xuất danh sách đơn, ranh giới phụ thuộc giữa các tầng và chính sách phân quyền.

- [Báo cáo tổng hợp Phase 2](phase2/README.md) trình bày vấn đề, quyết định cải tiến, kết quả thực nghiệm, giới hạn và mục lục tài liệu chuyên sâu.
- [Đánh giá trước và sau cải tiến](phase2/04-experiments/11-before-after-evaluation.md) trình bày kết quả đo, điều kiện so sánh và các đánh đổi.
