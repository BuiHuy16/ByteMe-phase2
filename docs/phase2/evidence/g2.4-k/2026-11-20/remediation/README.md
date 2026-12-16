# G2.4-K đánh giá độc lập bằng chứng khắc phục

Ngày: 2026-11-20 Asia/Saigon. Không có thời gian chạy Kaggle hoặc benchmark G2.5 chính thức nào được thực thi.

## Kết quả

- Đạt các bài kiểm tra đơn vị/đối thủ Python của 18/18.
- Đột biến sau tải thử hiện đã thông qua một chính sách nhất quán riêng biệt; cùng một trạng thái không xác thực được trạng thái ban đầu một cách chính xác và dữ liệu mồ côi vẫn không thành công.
- bản tổng hợp k6 có kiểm tra không thành công, số lượng yêu cầu sai, HTTP/tải thử/lỗi không mong muốn bị từ chối ngay cả khi một quy trình có thể thoát khỏi số 0.
- Đo từ xa tài nguyên chỉ dành cho tiêu đề, đặt lại không khớp và dọn dẹp smoke test lực lỗi `FAIL`.
- Cấu trúc bằng chứng W3 hợp lệ vượt qua ngay cả khi nó chứa các vi phạm cơ bản/phát hiện HTTP 500.
- Đạt phân tích cú pháp hạn ngạch cgroup v2 và các bài kiểm tra so sánh đóng không thành công.
- Các bài kiểm tra liên kết cứng và liên kết cứng tar thoát đường dẫn đạt (cả hai đều bị từ chối).
- Đạt thử nghiệm tạo đường dẫn lỗi ZIP và phát hiện rò rỉ bí mật.
- Trình tạo gói đã từ chối tệp không bị theo dõi đối nghịch trong `src` trước khi tạo đầu ra.
- Maven Wrapper `clean package` thực tế đã thành công. JAR SHA-256 thu được là `ff3d8e1c8cbdf93e07c38f25f4a732a7655accd5684307c556a110d267c475aa`; nó khớp với cả bảng kê khai gói và bản kê khai xuất xứ bản dựng.
- Gói cuối cùng chứa các tệp được liệt kê 17 không có lỗi tổng kiểm tra và độ phân giải gói thời gian chạy đã được thông qua.

## Tệp

- `unit-adversarial-tests.txt`, `test-summary.json`: đầu ra thử nghiệm thô và tóm tắt thoát/đếm.
- `static-validation.txt`: kiểm tra AST/PowerShell/JSON/notebook/Git.
- `bundle-untracked-adversarial.txt`: kiểm tra nguồn không bị theo dõi đóng lỗi.
- `build/`: Nhật ký Maven, xuất xứ bản dựng, bảng kê khai gói, xác thực và đầu ra độ phân giải thời gian chạy.
- `remediated-source-SHA256SUMS.txt`: băm bộ điều hợp/tải thử/nguồn kiểm tra hiện tại.
- `SHA256SUMS.txt`: bản kê khai bằng chứng khắc phục này, không bao gồm chính nó.

Bằng chứng G2.4-K trước khi khắc phục vẫn không thay đổi trong thư mục mẹ. Xác thực thời gian chạy Kaggle vẫn là PENDING.
