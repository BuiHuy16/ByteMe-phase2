# Tóm tắt kiểm thử API hộp đen

- Lệnh: `python -X utf8 scripts/test-endpoints.py`.
- Định tuyến môi trường: `COMPOSE_PROJECT_NAME=byteme-g22`, `BYTEME_BASE_URL=http://127.0.0.1:18080`.
- Đã bắt đầu: `2026-11-19T11:29:53.5510679+07:00`.
- Đã hoàn thiện: `2026-11-19T11:30:06.6666148+07:00`.
- Mã thoát: `0`.
- Kết quả: **196 đạt, 0 thất bại, fatal=null, cleanup Verify=true**.

| Nhóm | Kiểm tra | Đạt | Thất bại |
|---|---:|---:|---:|
| Cơ sở hạ tầng | 3 | 3 | 0 |
| Xác thực | 32 | 32 | 0 |
| Món ăn | 45 | 45 | 0 |
| Giỏ hàng | 27 | 27 | 0 |
| Đặt hàng | 65 | 65 | 0 |
| Thanh toán thất bại | 12 | 12 | 0 |
| Giới hạn tỷ lệ xác thực | 11 | 11 | 0 |
| Dọn dẹp | 1 | 1 | 0 |
| **Tổng cộng** | **196** | **196** | **0** |

Đã quan sát thấy các lần kiểm tra HTTP: 42×200, 15×201, 1×204, 35×400, 17×401, 16×403, 8×404, 17×409 và 1×429. Các bước kiểm tra còn lại xác thực trạng thái phản hồi, quyền sở hữu, hành vi JWT/RBAC, ảnh chụp nhanh/chuyển tiếp đơn hàng, kho/khôi phục và bất biến dọn dẹp.

Số lượng SQL độc lập và `stock_total` sau khi dọn dẹp bằng chính xác các giá trị trước khi chạy. Không có sửa đổi tập lệnh hoặc chạy lại lỗi nào được thực hiện.

