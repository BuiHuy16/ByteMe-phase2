# Thực nghiệm Phase 2

Các trang phân biệt **phép chẩn đoán** (kiểm cơ chế bằng dữ liệu thử có mục tiêu), **smoke test** (kiểm nhanh bộ công cụ và môi trường) và **benchmark chính thức** (dữ liệu so sánh trên Kaggle). [Phương pháp](02-methodology.md) giải thích vì sao cùng quan sát 0 lỗi ở hai giao thức khác nhau chưa cho phép so sánh trực tiếp.

| Câu hỏi | Trang |
|---|---|
| Vấn đề được phát hiện thế nào? | [Phát hiện vấn đề](01-problem-discovery.md) |
| Cạnh tranh ghi, rollback, deadlock và sửa giỏ | [Đồng thời](03-concurrency.md) |
| Số SELECT và độ trễ danh sách đơn | [Hiệu năng SQL](04-sql-performance.md) |
| Cấu trúc package và hợp đồng lỗi | [Ranh giới phụ thuộc](05-dependency-boundaries.md) |
| Ma trận vai trò và đường dẫn nằm ngoài các matcher | [Phân quyền](06-authorization.md) |
| Hồi quy ứng dụng/Docker | [Hồi quy](07-regression.md) |
| Mọi smoke PASS/FAIL | [Smoke](08-smoke-testing.md) |
| Kaggle, điều kiện so sánh và các lần chạy ngoài mẫu | [Tải Kaggle](09-kaggle-load-testing.md), [kết quả từng lần](10-run-results.md) |
| Trung vị, khoảng dao động, đánh đổi | [Đánh giá trước/sau](11-before-after-evaluation.md), [biểu đồ](charts/README.md) |

Liên kết trong từng trang dẫn đến bằng chứng gốc. Phiên bản cải tiến cuối cùng dùng mã nguồn và JAR khác phiên bản cải tiến lần đầu, nên kết quả của hai nhóm được tổng hợp riêng.
