# Đồng thời và ranh giới giao dịch

## Lựa chọn kỹ thuật

Vấn đề chính là các thao tác ghi đọc cùng tồn kho/giỏ ở hai transaction rồi lưu kết quả dựa trên snapshot cũ. Chỉ kiểm `stock >= quantity` trong service không đủ khi hai request cùng đọc một giá trị. Bản thiết kế được duyệt chọn **khóa bi quan tại MySQL/InnoDB** thay cho retry tối ưu hoặc chỉ thêm `@Transactional`: transaction bảo đảm commit/rollback nguyên tử nhưng tự nó không loại lost update. Khóa lạc quan cần version và chính sách retry/conflict mới cho nhiều đường ghi; phương án đó không được đưa vào phạm vi đã chốt. [Quyết định gốc](../../architecture-decisions.md) và [kế hoạch khóa](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/implementation/G4-A_CONCURRENCY.md) cố định thứ tự lock và tiêu chí kiểm.

Checkout khóa Cart trước khi chụp items, sau đó khóa các Food theo ID tăng; kiểm đủ từng row rồi mới thay tồn kho, tạo Order và xóa giỏ trong cùng transaction. Hủy đơn khóa Order, gom số lượng theo Food, rồi hoàn tồn. Quản trị viên cập nhật/xóa Food dùng cùng khóa Food. `PESSIMISTIC_WRITE` với `jakarta.persistence.lock.timeout=0` được xác minh ở đường MySQL thành `FOR UPDATE NOWAIT`; [bằng chứng NOWAIT](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/G4-A/06_MYSQL_NO_WAIT_VERIFICATION.md) và [source repository](../../../../src/main/java/org/example/repository/FoodRepository.java) cho thấy đây là đường khóa thực, không chỉ annotation. `GlobalErrors` ánh xạ tranh chấp dự kiến thành 409 và rollback, không lộ thông báo SQL. Thứ tự lock là quy ước **ở tầng ứng dụng**, không phải chứng minh không thể có deadlock InnoDB ở mọi index/foreign key.

Trình tự cốt lõi của checkout có thể tóm tắt như sau (mã giả, lược bỏ xác thực và ánh xạ DTO):

```text
transaction:
  cart = lockCart(userId)
  items = snapshot(cart.items)
  for foodId in sortAscending(unique(items.foodId)):
    food = lockFoodNowait(foodId)
    require food.stock >= requestedQuantity(foodId)
  decrementStock(); saveOrderSnapshot(); clearCart()
commit
```

Mọi bước ghi nằm trong cùng giao dịch. Nếu khóa hoặc kiểm tồn kho thất bại, giao dịch rollback; phản hồi xung đột không có nghĩa đơn đã được lưu.

## Bổ sung sau kết quả đầu

Lần benchmark đầu tiên ghi `cart_add` trả 409 ở ba phiên lần lượt 8/5/11 lần. Một phép chẩn đoán riêng tái hiện trường hợp sửa giỏ trả 2xx nhưng thanh toán dùng số lượng cũ. [Thiết kế bổ sung](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/implementation/G3-CA_CART_CONCURRENCY.md) đưa thao tác giỏ vào cùng thứ tự khóa: giỏ đã có thì khóa Cart; giỏ đầu tiên khóa User, đọc lại trạng thái rồi tạo giỏ với ràng buộc duy nhất. Trong [225 vòng có giao dịch giao nhau tại ranh giới khóa](../../evidence/G4-CA/TECHNICAL_REVIEW.md), không còn phản hồi 2xx đi kèm mất cập nhật ở các dữ liệu thử đã chạy. Kết quả này không được ghép với tỷ lệ ở giao thức benchmark để tính phần trăm cải thiện.

Mã ứng viên sau bổ sung làm hai smoke test trên Kaggle thất bại vì deadlock khi hai người dùng khác nhau cùng tạo giỏ đầu tiên. Sau quan sát đó, [dấu vết InnoDB và phép đối chứng trên MySQL local](../../evidence/G4-CA/TECHNICAL_REVIEW.md) xác định gap lock trên `uq_carts_user` khi `REPEATABLE_READ` đọc giỏ chưa tồn tại. Phiên bản cải tiến cuối cùng dùng `READ_COMMITTED` **chỉ cho `CartService.addToCart`**. Phép chẩn đoán 45 vòng với hai người dùng khác nhau cho 90/90 thao tác thêm giỏ hoàn tất, 0 deadlock; smoke test và ba lần chạy chính thức sau đó đạt các điều kiện kỹ thuật. Tác động ở tải khác chưa được chứng minh. [Báo cáo thực nghiệm đồng thời](../../04-experiments/03-concurrency.md) phân biệt các cấp bằng chứng.
