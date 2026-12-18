# Tổng quan dự án và câu hỏi đánh giá

ByteMe là ứng dụng cung cấp API REST cho một nhà hàng, dùng Java 21, Spring Boot, Spring Security/JWT và MySQL/InnoDB. Người dùng có thể xem món, thao tác giỏ hàng và tạo đơn; nhân viên xử lý trạng thái đơn; quản trị viên quản lý món. Nghiệp vụ và API ban đầu được mô tả trong [đặc tả ca sử dụng](../phase1-archive/Project%20KTPM.md) và [README gốc](../../README.md). Giai đoạn cải tiến giữ phạm vi sản phẩm ấy, tập trung vào chất lượng kiến trúc và tính đúng đắn khi có nhiều thao tác đồng thời.

Báo cáo tập trung vào bốn câu hỏi.

1. Khi thanh toán, sửa giỏ và cập nhật tồn kho diễn ra đồng thời, trạng thái đơn, giỏ và tồn kho có phù hợp một thứ tự thực thi hợp lệ không?
2. Khi danh sách đơn tăng, số câu lệnh SQL và độ trễ có tăng theo số đơn trong trang do tải từng tập `order_items` không?
3. Tầng truy cập dữ liệu có phụ thuộc ngược vào tầng nghiệp vụ và để lộ lỗi lưu trữ dữ liệu không?
4. Yêu cầu không khớp quy tắc phân quyền nào có bị từ chối theo mặc định, trong khi 18 thao tác đã có vẫn đúng quyền không?

Các vấn đề được xác định bằng [khảo sát hệ thống ban đầu](03-architecture/03-system-assessment.md), nhật ký truy vấn SQL, thử nghiệm đồng thời có đối chiếu trạng thái cơ sở dữ liệu cuối cùng và rà soát cấu hình phân quyền. Các quyết định được ghi trong [quyết định kiến trúc](architecture-decisions.md). Ứng dụng vẫn là một khối phân lớp với các thao tác ghi dùng khóa bi quan trong giao dịch, danh sách đơn được truy xuất qua hai bước, lỗi được chuyển đổi tại ranh giới tầng và yêu cầu không khớp quy tắc phân quyền bị từ chối. Kết quả đo đầu tiên dẫn tới bổ sung đồng bộ giỏ hàng, tạo ra một cấu hình mã nguồn và JAR riêng để đánh giá lại. [Thiết kế cải tiến](03-architecture/05-improved-architecture.md) giải thích thay đổi này.

## Cách đánh giá

Bằng chứng được chia theo mục đích. **Phép chẩn đoán** cô lập cơ chế và tái hiện lỗi, có thể dùng dữ liệu thử và giao thức khác phép đo tải. **Smoke test** kiểm tra nhanh khả năng khởi động, đặt lại dữ liệu, chạy tải, thu số liệu và dọn môi trường; kết quả không dùng làm mẫu hiệu năng. **Benchmark chính thức** chỉ tổng hợp ba phiên Intel hợp lệ cho mỗi cấu hình sau khi kiểm tra checksum và các điều kiện so sánh. Phân vị được tính trong từng phiên rồi lấy trung vị giữa các phiên; không gộp yêu cầu hoặc kết quả từ hai loại phần cứng. [Phương pháp](04-experiments/02-methodology.md) ghi chi tiết và [bảng từng lần chạy](04-experiments/10-run-results.md) giữ cả các lần chạy thất bại.

Truy xuất danh sách đơn giảm số truy vấn và độ trễ; kịch bản cập nhật tồn kho đồng thời với thanh toán giảm số vòng vi phạm trên cùng giao thức đo. Đổi lại, độ trễ thanh toán tăng ở phiên bản cải tiến lần đầu. Phép kiểm có mục tiêu không còn ghi nhận lỗi mất cập nhật của giỏ trong tình huống đã tái hiện. Phép đo tải ghi ghi nhận số truy vấn trên mỗi yêu cầu cao hơn ở phiên bản cải tiến cuối cùng. Phép đo này chưa tách được chi phí riêng của khóa giỏ. Ba phiên mỗi cấu hình chưa đủ để kết luận hệ thống không còn deadlock hoặc luôn đạt ngưỡng hiệu năng trong mọi môi trường. [Đánh giá trước và sau](04-experiments/11-before-after-evaluation.md) trình bày số liệu và giới hạn của từng so sánh.
