# Quá trình phát hiện vấn đề

## Từ khảo sát tĩnh đến bằng chứng chạy thật

[Khảo sát ban đầu](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/01_SYSTEM_ASSESSMENT.md) chỉ ra bốn vị trí cần kiểm: đường ghi tồn kho và đơn, truy xuất danh sách đơn, chiều phụ thuộc ở phần tài khoản, và quy tắc phân quyền dự phòng. Mỗi nhận định dưới đây gắn với một phép kiểm cụ thể:

| Giả thuyết | Phép kiểm và quan sát | Điều có thể kết luận |
|---|---|---|
| Đọc rồi ghi tồn kho không khóa tạo lost update/oversell | [Diagnostic đồng thời](../evidence/g2.3/2026-11-19/concurrency/summary.md) có 6/15 vòng quá bán khi hai checkout cùng món và 12/15 vòng admin/checkout cho tồn kho sai. [Official Intel trước cải tiến](../evidence/g2.5/2026-11-21/before-baseline-intel.md) có 37/45 vòng admin/checkout vi phạm, nhưng cùng món 0/45. | Rủi ro có thật ở fixture chẩn đoán và admin/checkout official; không tính tỷ lệ cải thiện cùng món bằng hai giao thức khác nhau. |
| Lazy item loading gây N+1 | [General log SQL](../evidence/g2.3/2026-11-19/query/q1-order-listing.json) ghi 1/5/20/50 SELECT `order_items` cho trang 1/5/20/50 đơn. | Mẫu tăng tuyến tính được quan sát trực tiếp; latency một request diagnostic chưa đủ làm kết luận tải. |
| Repository phụ thuộc service | [Đánh giá kiến trúc](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/System%20Assessment/02_ARCHITECTURE_ASSESSMENT.md) và [bản duyệt thiết kế](../03_ARCHITECTURE_DECISIONS.md) tìm import exception tầng service trong adapter tài khoản và chu trình package. | Đó là coupling cấu trúc; tác động bảo trì cần diễn giải định tính. |
| Quy tắc dự phòng có thể cho qua đường dẫn chưa khai báo | [Đánh giá bảo mật](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/System%20Assessment/06_SECURITY_ASSESSMENT.md) và ma trận đường dẫn cho thấy thiếu bước từ chối cuối chuỗi. | Cần đăng ký đường dẫn thử và kiểm số lần controller được gọi, thay vì chỉ suy luận từ cấu hình. |

## Vấn đề phát sinh trong quá trình cải tiến

Ba lần đo chính thức của phiên bản cải tiến lần đầu ghi nhận `POST /api/cart/items` trả 409 lần lượt 8/5/11 lần; nhật ký ứng dụng liên kết các phản hồi này với deadlock. Cả ba lần chạy vẫn hợp lệ về giao thức và phần cứng. Phép chẩn đoán tiếp theo cho sửa giỏ từ số lượng 1 lên 2 diễn ra đồng thời với thanh toán: cả 12 vòng đều trả hai phản hồi 2xx nhưng đơn giữ số lượng 1, giỏ rỗng và tồn kho giảm 1. Đây là mất cập nhật ngoài phạm vi khóa ban đầu. [Báo cáo đồng thời giỏ hàng](../evidence/G4-CA/TECHNICAL_REVIEW.md) lưu dữ liệu thử và trạng thái cơ sở dữ liệu.

Thay đổi khóa Cart/User ban đầu làm hai smoke test trên Kaggle thất bại khi hai người dùng **khác nhau** cùng tạo giỏ đầu tiên. Sau khi quan sát deadlock này, nhóm tái hiện trên MySQL local; dấu vết InnoDB và phép đối chứng xác định gap lock trên `uq_carts_user` khi đọc giỏ chưa tồn tại ở `REPEATABLE_READ`. Thử cùng tình huống ở `READ_COMMITTED` cho cả hai thao tác thêm giỏ thành công. Phiên bản cuối cùng chỉ đổi mức cô lập của `addToCart`. ZIP thất bại, dấu vết và lần chạy sau sửa được giữ riêng trong [dòng thời gian smoke](smoke-testing.md). Phân tích này không quy nguyên nhân cho deadlock của các phiên đo trước đó.

Các phép chẩn đoán trên định hướng thay đổi và kiểm tra lại. [Bảng từng lần chạy](run-results.md) và [đánh giá ba nhóm](before-after-evaluation.md) trình bày riêng kết quả benchmark và giới hạn so sánh.
