# Kiến trúc ban đầu

Hệ thống ban đầu là một ứng dụng Spring Boot đơn khối, chia thành các package `controller`, `service`, `repository`, `entity`, `dto` và `config`, kết nối với MySQL/InnoDB. [Sơ đồ hệ thống ban đầu](../../architecture-single-restaurant.md) mô tả luồng yêu cầu và giao dịch nghiệp vụ; [khảo sát kiến trúc](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/System%20Assessment/02_ARCHITECTURE_ASSESSMENT.md) đánh giá chiều phụ thuộc trong mã nguồn tại thời điểm khảo sát.

```mermaid
flowchart LR
  Client[REST client] --> C[Controller + Security filter]
  C --> S[Service: Auth / Food / Cart / Order]
  S --> R[Repository + JPA]
  R --> D[(MySQL / InnoDB)]
  S -. DTO và entity .-> M[Model dùng chung]
  R -. Entity .-> M
```

**Ghi đồng thời.** Trước khi bổ sung khóa bi quan, thao tác thanh toán đọc giỏ và tồn kho rồi mới ghi. Hai yêu cầu có thể cùng nhìn thấy lượng hàng đủ, cùng tạo đơn hoặc ghi đè cập nhật tồn kho của quản trị viên. [Phép chẩn đoán](../evidence/g2.3/2026-11-19/concurrency/summary.md) tái hiện quá bán ở 6/15 vòng và tồn kho sai khi quản trị viên cập nhật đồng thời với thanh toán ở 12/15 vòng. Phép đo chính thức trên Intel ghi 37/45 vòng vi phạm ở kịch bản quản trị viên/thanh toán, còn kịch bản hai lần thanh toán cùng món là 0/45. Sự khác biệt phản ánh giới hạn của hai giao thức đồng bộ, không phủ nhận lỗi đã tái hiện trong phép chẩn đoán.

**Đọc dữ liệu.** Khi trả danh sách `Order`, việc duyệt `items` làm phát sinh một câu SELECT riêng cho từng đơn. [Nhật ký SQL](../evidence/g2.3/2026-11-19/query/q1-order-listing.json) ghi trực tiếp mẫu truy vấn này, thay vì chỉ suy đoán từ chú thích JPA.

**Ranh giới và phân quyền.** Lớp truy cập MySQL cho tài khoản từng tham chiếu ngoại lệ của tầng nghiệp vụ, tạo phụ thuộc ngược và chu trình giữa các package. Cấu hình bảo mật đã liệt kê các thao tác được phép, nhưng quy tắc dự phòng cho người dùng đã xác thực có thể cho đường dẫn mới đi qua bộ lọc và để controller xử lý. Điều đó không có nghĩa mọi đường dẫn hiện tại đều mở. [Phân tích kiến trúc gốc](../03_ARCHITECTURE_DECISIONS.md) mô tả hai rủi ro này.
