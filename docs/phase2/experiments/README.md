# Thực nghiệm Phase 2

Các trang phân biệt **phép chẩn đoán** (kiểm cơ chế bằng dữ liệu thử có mục tiêu), **smoke test** (kiểm nhanh bộ công cụ và môi trường) và **benchmark chính thức** (dữ liệu so sánh trên Kaggle). [Phương pháp](methodology.md) giải thích vì sao cùng quan sát 0 lỗi ở hai giao thức khác nhau chưa cho phép so sánh trực tiếp.

| Câu hỏi | Trang |
|---|---|
| Vấn đề được phát hiện thế nào? | [Phát hiện vấn đề](problem-discovery.md) |
| Cạnh tranh ghi, rollback, deadlock và sửa giỏ | [Đồng thời](concurrency.md) |
| Số SELECT và độ trễ danh sách đơn | [Hiệu năng SQL](sql-performance.md) |
| Cấu trúc package và hợp đồng lỗi | [Ranh giới phụ thuộc](dependency-boundaries.md) |
| Ma trận role và route chưa khai báo | [Phân quyền](authorization.md) |
| Hồi quy ứng dụng/Docker | [Hồi quy](regression.md) |
| Mọi smoke PASS/FAIL | [Smoke](smoke-testing.md) |
| Kaggle, điều kiện so sánh và các lần chạy ngoài mẫu | [Tải Kaggle](kaggle-load-testing.md), [kết quả từng lần](run-results.md) |
| Trung vị, khoảng dao động, đánh đổi | [Đánh giá trước/sau](before-after-evaluation.md), [biểu đồ](charts/README.md) |

Liên kết trong từng trang dẫn đến bằng chứng gốc. Phiên bản cải tiến cuối cùng dùng mã nguồn và JAR khác phiên bản cải tiến lần đầu, nên kết quả của hai nhóm được tổng hợp riêng.
