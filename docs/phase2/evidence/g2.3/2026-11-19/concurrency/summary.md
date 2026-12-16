# Tóm tắt xác minh đồng thời

## Phương pháp

Bộ công cụ chạy thử dùng API HTTP của backend thực và cơ sở dữ liệu MySQL 8.4 riêng. Mỗi kịch bản gồm 15 vòng độc lập, mỗi vòng có hai yêu cầu đồng thời. `threading.Barrier` cho hai luồng khách đồng thời bắt đầu; dấu thời gian bắt đầu/kết thúc HTTP và trạng thái DB trước/sau mỗi vòng được lưu trong JSON gốc.

Trong cả năm kịch bản, khoảng thời gian xử lý hai yêu cầu HTTP giao nhau ở 15/15 vòng. Chênh lệch thời điểm bắt đầu trung vị là 0 ms ở C1/C2/C3/C5 và 0.628 ms ở C4; chênh lệch lớn nhất là 6.870 ms. Kết quả này chứng minh hai yêu cầu HTTP được gửi gần như đồng thời, nhưng không chứng minh chúng giao nhau trong giao dịch DB. Phép thử không dùng hook nhân tạo trong ứng dụng, DB giả lập, sửa mã nguồn hoặc chỉ giữ lại lần chạy thành công.

## Kết quả đã được đánh giá

| Kịch bản | Vòng | HTTP/kết quả dữ liệu | Phân loại |
|---|---:|---|---|
| C1 — hai khách thanh toán cùng món | 15 | 6 vòng trả về 201+201 và ghi nhận tổng cộng 14 đơn vị từ tồn kho ban đầu 10, trong khi tồn kho cuối là 3. 9 vòng còn lại chỉ ghi nhận một đơn và giữ nguyên giỏ của yêu cầu thua. | **CONFIRMED DEFECT** — bán quá tồn kho và mất cập nhật tồn kho ở 6/15 vòng. |
| C2 — thanh toán cùng giỏ hàng | 15 | Mỗi vòng kết thúc với đúng một đơn, số lượng 2, tồn kho 8 và giỏ rỗng. Yêu cầu thua nhận 11×409, 2×400 `EMPTY_CART`, 2×500 `INTERNAL_ERROR`. | **INCONCLUSIVE** — các bất biến dữ liệu vẫn đúng, nhưng có hai lỗi do hàng dữ liệu cũ không được xử lý. |
| C3 — hai yêu cầu hủy cùng đơn | 15 | Mỗi vòng kết thúc ở `CANCELLED`, tồn kho được hoàn đúng một lần từ 8 lên 10. 13 vòng trả về 200+200; 2 vòng trả về 200+409. | Chỉ **quan sát thấy các bất biến dữ liệu cuối đúng**; không kết luận về những trường hợp chưa thử. |
| C4 — quản trị viên đặt tồn kho đồng thời với thanh toán | 15 | Cả hai yêu cầu đều thành công ở mọi vòng. Tồn kho cuối là 7 ở 12 vòng, 20 ở 2 vòng và 17 ở 1 vòng. | **CONFIRMED DEFECT** — tồn kho cuối 7 nằm ngoài hai kết quả tuần tự hợp lệ 17/20 và làm mất cập nhật tồn kho tuyệt đối đã thành công. |
| C5 — hai yêu cầu tạo giỏ đầu tiên | 15 | Mỗi vòng trả về một 200 và một 409 `CONFLICT`; chỉ còn một giỏ và một mục giỏ có số lượng 1. | Quan sát thấy **xử lý xung đột đúng** trong phạm vi thử nghiệm; rollback bảo toàn dữ liệu. |

## Bất biến và diễn giải

- Tồn kho ban đầu của C1 là 10; mỗi khách đặt 7. Ở sáu vòng, cả hai đơn với tổng số lượng 14 đều được ghi nhận nhưng tồn kho cuối vẫn là 3. Đây là bằng chứng của bán quá tồn kho và mất cập nhật. Không có đơn nào được ghi một phần; cả hai giỏ của yêu cầu thành công đều bị xóa.
- C2 yêu cầu tối đa một đơn và tồn kho bằng `10 - committed quantity`. Cả 15 vòng đều thỏa điều kiện này. Hai phản hồi HTTP 500 vẫn được ghi nhận: log backend cho thấy `ObjectOptimisticLockingFailureException` / `StaleObjectStateException` khi xóa cùng một `CartItem`; ngoại lệ rơi vào bộ xử lý 500 chung.
- C3 hoàn tồn kho đúng một lần, kể cả khi cả hai yêu cầu đều trả về 200. Do hợp đồng API chưa quy định rõ phản hồi cho yêu cầu thua, kết luận chỉ giới hạn ở tính đúng đắn của dữ liệu.
- Hợp đồng C4 đủ rõ để đánh giá: `FoodService.updateFood` đặt `stockQuantity` bằng 20 theo yêu cầu quản trị, còn checkout trừ 3. Nếu thực thi tuần tự, tồn kho cuối phải là 17 (cập nhật rồi checkout) hoặc 20 (checkout rồi cập nhật). Giá trị cuối 7 khi cả hai yêu cầu HTTP đều thành công là kết quả không thể tuần tự hóa và cho thấy mất cập nhật.
- Ràng buộc `uq_carts_user` của C5 từ chối một yêu cầu tạo giỏ với 409 ở mọi vòng; rollback không làm mất giỏ hoặc mục giỏ đã được ghi.

Bản tổng hợp gốc của bộ công cụ chạy thử gắn nhãn `INCONCLUSIVE` một cách thận trọng cho C4. Đánh giá này xác định C4 là **CONFIRMED DEFECT** dựa trên hợp đồng cập nhật tuyệt đối và 12 trạng thái cuối không thể tuần tự hóa đã ghi nhận; đầu ra gốc vẫn được giữ để đối chiếu.
