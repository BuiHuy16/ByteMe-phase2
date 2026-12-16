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

**Ghi đồng thời.** Ngay ở [hệ thống ban đầu](https://github.com/BuiHuy16/ByteMe-phase2/blob/510f6415b6af535ceec77213f0b0c7d5082123f7/src/main/java/org/example/service/OrderService.java#L33), `OrderService.create` đã dùng `@Transactional` để trừ tồn kho, lưu đơn và làm trống giỏ trong một giao dịch. Đường xử lý khi đó đọc giỏ và đọc tồn kho mà chưa dùng khóa phù hợp để tuần tự hóa các thao tác cạnh tranh. Hai giao dịch có thể cùng quyết định dựa trên giá trị cũ dù mỗi giao dịch vẫn ghi hoặc hoàn tác trọn vẹn. [Phép chẩn đoán](../evidence/g2.3/2026-11-19/concurrency/summary.md) tái hiện quá bán ở 6/15 vòng và tồn kho sai khi quản trị viên cập nhật đồng thời với thanh toán ở 12/15 vòng. Phép đo chính thức trên Intel ghi 37/45 vòng vi phạm ở kịch bản quản trị viên/thanh toán, còn kịch bản hai lần thanh toán cùng món là 0/45. Hai giao thức đồng bộ khác nhau nên kết quả chính thức 0/45 không phủ nhận lỗi quá bán đã tái hiện. Với hai yêu cầu thanh toán cùng giỏ, phép đo chính thức không ghi nhận vi phạm dữ liệu trong 45 vòng nhưng có một vòng lỗi máy chủ. Kết quả này xác nhận lỗi phản hồi trong phạm vi đã đo, chưa chứng minh đã tạo hai đơn cho cùng giỏ. [Kết quả theo kịch bản](../04-experiments/03-concurrency.md).

**Đọc dữ liệu.** Khi trả danh sách `Order`, việc duyệt `items` làm phát sinh một câu SELECT riêng cho từng đơn. [Nhật ký SQL](../evidence/g2.3/2026-11-19/query/q1-order-listing.json) ghi trực tiếp mẫu truy vấn này, thay vì chỉ suy đoán từ chú thích JPA.

**Ranh giới và phân quyền.** Lớp truy cập MySQL cho tài khoản từng tham chiếu ngoại lệ của tầng nghiệp vụ, tạo phụ thuộc ngược và chu trình giữa các package. Cấu hình bảo mật đã liệt kê các thao tác được phép, nhưng quy tắc dự phòng cho người dùng đã xác thực có thể cho đường dẫn mới đi qua bộ lọc và để controller xử lý. Điều đó không có nghĩa mọi đường dẫn hiện tại đều mở. [Phân tích kiến trúc gốc](../architecture-decisions.md) mô tả hai rủi ro này.
