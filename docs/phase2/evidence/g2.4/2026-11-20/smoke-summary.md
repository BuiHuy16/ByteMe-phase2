# Kết quả smoke test cuối cùng

`smoke-attempt-6` chạy từ 2026-11-19 18:37:59Z đến 18:39:59Z và hoàn thành với mã thoát 0. Nó xác nhận sự phối hợp chứ không phải hiệu suất.

| Kiểm tra | Kết quả |
|---|---|
| Chuẩn bị bộ dữ liệu | PASS; Người dùng 8, danh mục 3, món ăn 63, đơn hàng 20, mặt hàng đặt hàng 40 |
| Đường dẫn đọc W1 | PASS; kiểm tra 6/6 k6; Tỷ lệ hỏng hóc HTTP 0 |
| Luồng ghi W2 | PASS; kiểm tra 8/8 k6; Tỷ lệ hỏng hóc HTTP 0 |
| Bộ công cụ chạy thử chính xác W3 | PASS làm bộ công cụ chạy thử; nó bảo vệ các vi phạm về hàng hóa/quản trị viên giống nhau và bằng chứng HTTP 500 cùng giỏ hàng |
| Chụp CPU/RAM | PASS; Các mẫu được gắn dấu thời gian 7 W1, 9 W2 và 13 W3 bao gồm tiêu đề |
| Chụp DB/SQL | PASS; bốn ảnh chụp nhanh với trạng thái MySQL và tối đa các bản tổng hợp truy vấn chuẩn hóa 200 |
| Chụp JVM/GC/config | PASS; Các điều khiển Java/G1/heap cộng với Hikari/Tomcat đã được ghi lại |
| Đặt lại | PASS; tổng kiểm tra logic sau khi thiết lập lại khớp chính xác với tổng kiểm tra ban đầu |
| Dọn dẹp | PASS; không còn hình ảnh vùng chứa/mạng/khối lượng/người nghe/backend dự án |

Các tệp tổng hợp chạy một lần chỉ thực hiện trình tổng hợp. Các giá trị p50/p95/p99/RPS của chúng không phải là đường cơ sở, không có sức mạnh thống kê và không được xuất hiện trong tuyên bố hiệu suất Giai đoạn 2.

Hạn chế đã biết: mức tiếp xúc với bộ truyền động hiện tại không cung cấp đồng hồ đo Hikari trực tiếp. Bộ công cụ này ghi lại cấu hình Hikari, kết nối DB/luồng/thông báo truy vấn, tài nguyên vùng chứa và nhật ký, nhưng nó phải gắn nhãn trạng thái bão hòa nhóm là không khả dụng thay vì suy ra nó. Trình tạo tải cục bộ cũng dùng chung máy ảo Docker, do đó vùng chứa CPU/RAM của nó là một phần của bằng chứng chạy.
