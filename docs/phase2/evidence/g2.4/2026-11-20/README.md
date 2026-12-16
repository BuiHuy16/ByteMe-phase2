# Bằng chứng G2.4 — 2026-11-20 (Asia/Saigon)

Thư mục này chỉ ghi lại việc chuẩn bị benchmark. Không có G2.5 chính thức nào trước/sau khi chạy được thực thi. Dấu thời gian thời gian chạy là UTC trên 2026-11-19; thư mục bằng chứng sử dụng ngày dự án địa phương.

## Kết quả

- Nền tảng chính: Windows + Docker Desktop cục bộ, dự án và khối lượng Compose chuyên dụng.
- Dự phòng: Kaggle CPU chỉ khi cục bộ không khả dụng; kết quả từ các nền tảng khác nhau không được so sánh.
- Nguồn ứng dụng cơ bản: `510f6415b6af535ceec77213f0b0c7d5082123f7`, với lối thoát khác nhau có thể thực hiện được `0` trong quá trình smoke test thành công.
- Xác thực cuối cùng: `smoke-attempt-6`, trạng thái `PASS`, không phải benchmark chính thức.
- Tổng kiểm tra tập dữ liệu logic ban đầu và sau khi đặt lại: `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`.
- W1: Kiểm tra 6/6 đã đạt; W2: Kiểm tra 8/8 đã thành công. Số lần lặp nhỏ khiến độ trễ/RPS của chúng không phù hợp làm kết quả cơ bản.
- W3 cố tình sao chép hành vi đồng thời đã biết: vi phạm bất biến về món ăn giống nhau trong vòng 2/2, cùng giỏ hàng HTTP 500 trong vòng 2 và vi phạm trạng thái cuối cùng của kho quản trị viên trong vòng 2. Đây là những tín hiệu chính xác, không phải phần trăm thông lượng.
- Trạng thái MySQL và ảnh chụp nhanh thông báo Performance Schema tồn tại trước/sau W1, W2 và W3; Các mẫu Docker CPU/RAM tồn tại cho cả ba tải thử.
- Dọn dẹp đã loại bỏ các vùng chứa, mạng, volume, hình ảnh backend, trình nghe và thông tin xác thực/khóa tạm thời. Tài nguyên Docker được chia sẻ không được sửa đổi.

## Các lần thử được bảo lưu

| Cố gắng | Kết quả | Lý do/giá trị xác nhận |
|---|---|---|
| `smoke-attempt-1` | FAIL | Trình thu thập môi trường coi stderr thông tin Java là lỗi; việc dọn dẹp đã trôi qua. |
| `smoke-attempt-2` | FAIL | Xung đột tên Python W3; Đạt W1/W2; việc dọn dẹp đã trôi qua. |
| `smoke-attempt-3` | FAIL | Xung đột tên địa phương W3 thứ hai; Đạt W1/W2; việc dọn dẹp đã trôi qua. |
| `smoke-attempt-4` | PASS | Chuyển từ đầu đến cuối đầu tiên với việc thiết lập lại và dọn dẹp xác định. |
| `smoke-attempt-5` | FAIL | Người dùng DB ứng dụng thiếu đặc quyền Performance Schema một cách chính xác; bộ thu thập không đóng được; việc dọn dẹp đã trôi qua. |
| `smoke-attempt-6` | PASS | Bộ cuối cùng: chụp môi trường ổn định, đo từ xa gốc chỉ đọc, mẫu tài nguyên W1/W2/W3, đặt lại và dọn dẹp. |

Các lỗi được giữ lại và không bị ẩn khi chạy lại. Mỗi lần thử có kết quả thô và bảng kê khai tổng kiểm tra riêng.

## Bản đồ hiện vật

- `platform-decision.md`: so sánh và lựa chọn cục bộ/Kaggle.
- `configuration-lock.md`: điều khiển chuỗi công cụ/thời gian chạy/tập dữ liệu/tải thử bị đóng băng.
- `smoke-summary.md`: giải thích và hạn chế về smoke test cuối cùng.
- `smoke-attempt-*/`: xây dựng, khởi động, môi trường, tập dữ liệu, tải thử, đo từ xa DB/tài nguyên, nhật ký, mã thoát và bằng chứng dọn dẹp.
- `benchmark-source-SHA256SUMS.txt`: hàm băm của bộ benchmark được phiên bản.
- `SHA256SUMS.txt`: bản kê khai cây bằng chứng, không bao gồm chính nó.

Mật khẩu thời gian chạy, JWT, tiêu đề ủy quyền và tài liệu khóa RSA bị cố tình vắng mặt. Tệp mã thông báo chỉ tồn tại dưới `.local/phase2-benchmark/` và đã bị xóa trong quá trình dọn dẹp.
