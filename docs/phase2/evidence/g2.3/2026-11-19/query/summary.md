# Tóm tắt chẩn đoán truy vấn

## Q1 — danh sách đơn hàng N+1

MySQL `general_log` chỉ được bật trong thời gian xử lý từng yêu cầu API riêng lẻ, ghi vào bảng MySQL rồi tắt. Các câu lệnh SQL nguyên bản nằm trong `q1-order-listing.json`.

| Số đơn trong trang | SELECT ghi nhận | Truy vấn đơn hàng | Truy vấn `order_items` | Độ trễ API chẩn đoán |
|---:|---:|---:|---:|---:|
| 1 | 4 | 2 | 1 | 68.048 ms |
| 5 | 8 | 2 | 5 | 34.723 ms |
| 20 | 23 | 2 | 20 | 62.575 ms |
| 50 | 53 | 2 | 50 | 50.642 ms |

Ba câu lệnh không tải mục đơn hàng xuất hiện ổn định là SELECT trang, SELECT đếm và SELECT phiên bản kết nối. Mỗi đơn được ánh xạ phát sinh thêm một SELECT `order_items`. Đây là N+1 quan sát được khi chạy, không chỉ suy ra từ ánh xạ: **CONFIRMED DEFECT / DB-07 đã được xác nhận**. Yêu cầu xem chi tiết dùng một SELECT đơn hàng và một SELECT mục đơn hàng, cùng SELECT phiên bản ổn định; vấn đề tăng số truy vấn nằm ở thao tác liệt kê.

## Q2 — tìm kiếm món ăn

Dữ liệu giả lập gồm 100, 1,000 và 5,000 món, với 10% bản ghi khớp điều kiện. `EXPLAIN ANALYZE` cho thấy quét chỉ mục chính và đọc tương ứng 100/1,000/5,000 hàng, cả khi chỉ tìm từ khóa lẫn khi lọc thêm danh mục. Ở mức 5,000 hàng, bộ lọc chạy khoảng 4.29–4.32 ms; một yêu cầu API chẩn đoán mất 53.742 ms khi không lọc danh mục và 44.223 ms khi có lọc. Mẫu tìm kiếm bắt đầu bằng ký tự đại diện kết hợp `LOWER()` không dùng chỉ mục tên duy nhất. Dù có chỉ mục khóa ngoại cho danh mục, bộ tối ưu vẫn chọn quét chỉ mục chính với phân bố dữ liệu giả lập một danh mục và `ORDER BY id` này.

Kế hoạch truy cập trên đã được **xác nhận**. Mức độ ảnh hưởng tới người dùng cuối vẫn **INCONCLUSIVE / giữ lại rủi ro DB-06**: dữ liệu giả lập có quy mô vừa phải, phản hồi trả về 500 bản ghi và G2.3 chưa có tải thử hay ngưỡng SLO đại diện.

## Q3 — lọc đơn hàng, phân trang và sắp xếp

Dữ liệu giả lập gồm 100, 1,000 và 5,000 đơn của 21 người dùng; khách hàng được đo sở hữu lần lượt 5, 48 và 239 đơn. Kế hoạch truy vấn dùng chỉ mục ngầm `fk_orders_user(user_id)`, sau đó lọc trạng thái/loại và sắp xếp theo `created_at DESC, id DESC`. Không có chỉ mục kết hợp cho trạng thái/loại/thứ tự sắp xếp. Ở mức tổng 5,000 hàng, truy vấn của khách đọc 239 hàng thuộc sở hữu, sắp xếp rồi trả 20 hàng trong khoảng 0.459 ms theo `EXPLAIN ANALYZE`; truy vấn đếm cũng quét 239 hàng chỉ mục trong khoảng 0.311 ms. Với offset 100, kế hoạch sắp xếp/giới hạn 120 trong số 239 hàng của khách.

Ở hai mức dữ liệu lớn hơn, API liệt kê 20 đơn tạo 23 SELECT, chủ yếu do N+1 khi tải mục đơn hàng. Độ trễ API chẩn đoán ở ba mức lần lượt là 22.091, 28.855 và 33.573 ms; đây là các phép đo đơn lẻ, không phải kết quả benchmark.

Hành vi của chỉ mục và kế hoạch truy vấn đã được **xác nhận**; kết luận về nút thắt trong môi trường vận hành vẫn **INCONCLUSIVE / giữ lại rủi ro DB-06**. Cơ cấu tải, SLO, bước làm nóng, số lần lặp và quy mô dữ liệu đại diện được dành cho phép đo tải sau đó. Không tạo hoặc sửa chỉ mục.

## Q4 — kiểm soát quy mô dữ liệu

Toàn bộ dữ liệu giả lập chỉ được chèn vào cơ sở dữ liệu riêng cho G2.3 và xóa sau từng lượt. Quy mô nghiệp vụ lớn nhất là 5,000 món hoặc 5,000 đơn với một mục cho mỗi đơn. `ANALYZE TABLE` cập nhật thống kê cho bộ tối ưu truy vấn, không đổi lược đồ hay chỉ mục. Khi bộ công cụ chạy thử kết thúc, `general_log` đã được xác nhận ở trạng thái OFF.
