# Quá trình phát hiện vấn đề

## Từ khảo sát tĩnh đến bằng chứng chạy thật

[Khảo sát ban đầu](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/01_SYSTEM_ASSESSMENT.md) chỉ ra bốn vị trí cần kiểm: đường ghi tồn kho và đơn, truy xuất danh sách đơn, chiều phụ thuộc ở phần tài khoản, và quy tắc phân quyền dự phòng. Mỗi nhận định dưới đây gắn với một phép kiểm cụ thể:

| Giả thuyết | Phép kiểm và quan sát | Điều có thể kết luận |
|---|---|---|
| Đọc rồi ghi tồn kho thiếu khóa có thể gây mất cập nhật hoặc quá bán | [Phép chẩn đoán đồng thời](../evidence/g2.3/2026-11-19/concurrency/summary.md) có 6/15 vòng quá bán khi hai yêu cầu thanh toán cùng mua một món và 12/15 vòng sai tồn kho khi quản trị viên cập nhật cùng lúc với thanh toán. [Phép đo chính thức trên Intel của hệ thống ban đầu](../evidence/g2.5/2026-11-21/before-baseline-intel.md) ghi 37/45 vòng vi phạm trong kịch bản quản trị viên cập nhật tồn kho đồng thời với thanh toán và 0/45 vòng vi phạm trong kịch bản cùng món. | Phép chẩn đoán tái hiện cả hai lỗi. Phép đo chính thức tái hiện lỗi cập nhật tồn kho. Hai giao thức khác nhau nên chưa thể tính mức cải thiện của kịch bản cùng món. |
| Tải mục đơn theo nhu cầu gây N+1 | [Nhật ký SQL của MySQL](../evidence/g2.3/2026-11-19/query/q1-order-listing.json) ghi 1/5/20/50 SELECT `order_items` cho trang 1/5/20/50 đơn. | Mẫu tăng tuyến tính được quan sát trực tiếp; độ trễ của một yêu cầu chẩn đoán chưa đủ để đánh giá hiệu năng dưới tải. |
| Repository phụ thuộc service | [Đánh giá kiến trúc](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/System%20Assessment/02_ARCHITECTURE_ASSESSMENT.md) và [kiểm thử trước cải tiến](05-dependency-boundaries.md) ghi nhận hai import ngược, bốn lời gọi constructor ngoại lệ service và một chu trình giữa các package. | Đây là vấn đề về chiều phụ thuộc, tác động bảo trì cần diễn giải định tính. |
| Quy tắc dự phòng có thể cho qua đường dẫn ngoài mọi matcher | [Đánh giá bảo mật](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/System%20Assessment/06_SECURITY_ASSESSMENT.md) và [kiểm thử trước cải tiến](06-authorization.md) ghi nhận ba vai trò đã xác thực nhận 200 và controller thử được gọi. | Quy tắc dự phòng đã cho qua yêu cầu không khớp bất kỳ mẫu phân quyền nào. |

## Vấn đề phát sinh trong quá trình cải tiến

Ba lần đo chính thức của phiên bản cải tiến lần đầu ghi nhận `POST /api/cart/items` trả 409 lần lượt 8/5/11 lần; nhật ký ứng dụng liên kết các phản hồi này với deadlock. Cả ba lần chạy vẫn hợp lệ về giao thức và phần cứng. Phép chẩn đoán tiếp theo cho sửa giỏ từ số lượng 1 lên 2 diễn ra đồng thời với thanh toán: cả 12 vòng đều trả hai phản hồi 2xx nhưng đơn giữ số lượng 1, giỏ rỗng và tồn kho giảm 1. Đây là mất cập nhật ngoài phạm vi khóa ban đầu. [Báo cáo đồng thời giỏ hàng](../evidence/G4-CA/TECHNICAL_REVIEW.md) lưu dữ liệu thử và trạng thái cơ sở dữ liệu.

Thay đổi khóa Cart/User ban đầu làm hai smoke test trên Kaggle thất bại khi hai người dùng **khác nhau** cùng tạo giỏ đầu tiên. Sau khi quan sát deadlock này, nhóm tái hiện trên MySQL local; dấu vết InnoDB và phép đối chứng xác định gap lock trên `uq_carts_user` khi đọc giỏ chưa tồn tại ở `REPEATABLE_READ`. Thử cùng tình huống ở `READ_COMMITTED` cho cả hai thao tác thêm giỏ thành công. Phiên bản cải tiến cuối cùng chỉ đổi mức cô lập của `addToCart`. ZIP thất bại, dấu vết và lần chạy sau sửa được giữ riêng trong [dòng thời gian smoke](08-smoke-testing.md). Phân tích này không quy nguyên nhân cho deadlock của các phiên đo trước đó.

Các phép chẩn đoán trên định hướng thay đổi và kiểm tra lại. [Bảng từng lần chạy](10-run-results.md) và [đánh giá ba nhóm](11-before-after-evaluation.md) trình bày riêng kết quả đo tải và giới hạn so sánh.
