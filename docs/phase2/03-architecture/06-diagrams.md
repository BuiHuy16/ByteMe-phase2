# Sơ đồ kiến trúc và đường xử lý

Các sơ đồ thể hiện lời gọi và ranh giới phụ thuộc quan trọng; chi tiết các lớp nằm trong [mã ứng dụng hiện tại](../../../src/main/java/org/example/). Đường xử lý giỏ hàng được đối chiếu riêng với [CartService](../../../src/main/java/org/example/service/CartService.java).

## Triển khai và phụ thuộc

```mermaid
flowchart LR
  Client[Khách hàng / nhân viên / quản trị] --> API[REST + JWT / role policy]
  API --> App[Spring Boot: controller / service / repository]
  App --> DB[(MySQL InnoDB)]
  Driver[k6 và Python trên Kaggle] --> Jar[JAR được khóa]
  Jar --> Portable[(MySQL portable)]
```

Docker Compose dựng ứng dụng từ mã nguồn và chạy MySQL trong container. Phép đo trên Kaggle dùng bản JAR đã lưu cùng MySQL và k6 trong một môi trường riêng. Hai môi trường có hồ sơ JAR riêng để đối chiếu SHA-256. [Dockerfile](../../../Dockerfile), [Compose](../../../compose.yaml), [bundle record](../evidence/G6-CA/BUNDLE_RECORD.json).

```mermaid
flowchart TB
  C[Controller] --> S[Service]
  S --> R[Repository]
  R --> DB[(MySQL)]
  C -. request/response .-> M[DTO]
  S -. nghiệp vụ .-> M
  R -. persistence .-> E[Entity]
  R -. lỗi dữ liệu .-> S
```

Mũi tên từ repository về service biểu diễn ngoại lệ khi chương trình chạy. Repository khai báo kiểu lỗi, còn service bắt và chuyển đổi lỗi. [ArchUnit](../../../src/test/java/org/example/ArchitectureTest.java) kiểm chiều import tĩnh.

## Checkout có khóa và rollback

```mermaid
sequenceDiagram
  participant C as Controller
  participant O as OrderService transaction ngoài
  participant K as CartRepository
  participant F as FoodRepository
  participant D as MySQL
  C->>O: tạo đơn
  O->>K: khóa giỏ và chụp số lượng
  K->>D: SELECT FOR UPDATE NOWAIT
  O->>F: khóa Food theo ID tăng
  F->>D: SELECT FOR UPDATE NOWAIT
  O->>O: kiểm tất cả hàng trước khi sửa
  alt hợp lệ
    O->>D: trừ tồn, lưu đơn/items, làm sạch giỏ
    O->>D: COMMIT
    O-->>C: 201
  else lỗi hoặc tranh chấp
    O->>D: ROLLBACK
    O-->>C: lỗi nghiệp vụ hoặc 409
  end
```

`COMMIT/ROLLBACK` trong hình là kết quả Spring transaction interceptor, không là câu lệnh do service tự phát. Hủy đơn dùng thứ tự Order→Food; quản trị viên dùng Food lock. [Đường checkout](../../../src/main/java/org/example/service/OrderService.java), [đường tồn kho](../../../src/main/java/org/example/service/FoodService.java).

## Tạo giỏ lần đầu sau bổ sung

```mermaid
sequenceDiagram
  participant A as CartService.addToCart
  participant U as UserRepository
  participant K as CartRepository
  participant D as MySQL
  Note over A,D: Transaction READ COMMITTED chỉ ở addToCart
  A->>K: thử tìm Cart
  alt Cart đã có
    A->>K: khóa Cart trước khi đọc items
  else Cart chưa có
    A->>U: khóa User
    A->>K: đọc lại Cart dưới khóa
    A->>D: tạo Cart và item nếu vẫn vắng
  end
  Note over A,D: unique carts.user_id bảo vệ race cuối
```

Đường xử lý này được bổ sung sau lần đo tải đầu tiên. Phép chẩn đoán ở `REPEATABLE_READ` cho thấy gap lock khi hai người dùng khác nhau cùng tạo Cart; `READ_COMMITTED` giới hạn vào `addToCart` để tránh gap lock đó. [Dấu vết và phép kiểm lại](../evidence/G4-CA/TECHNICAL_REVIEW.md).

## Danh sách đơn và phân quyền

```mermaid
sequenceDiagram
  participant C as OrderController
  participant S as OrderService.list
  participant R as OrderRepository
  C->>S: ID người gọi, vai trò, bộ lọc, trang và cỡ trang
  S->>S: xác định phạm vi sở hữu theo vai trò
  S->>R: trang ID theo createdAt DESC, id DESC
  R-->>S: ID có thứ tự
  opt trang không rỗng
    S->>R: fetch Order + items theo tập ID
  end
  S->>S: kiểm đủ ID, dựng lại thứ tự và DTO
  S->>R: count cùng filter
  S-->>C: content + total
```

Truy vấn tải các mục không có `LIMIT/OFFSET`. Service bỏ truy vấn này khi trang rỗng nhưng vẫn đếm số đơn khớp bộ lọc. Khi đọc danh sách, service giới hạn `CUSTOMER` vào đơn của chính họ, còn `EMPLOYEE` xem theo bộ lọc và hàng đợi mặc định. Khi đọc chi tiết, service kiểm tra chủ sở hữu nếu người gọi là khách hàng. [Source truy vấn](../../../src/main/java/org/example/repository/OrderRepository.java).

```mermaid
flowchart TD
  Q[HTTP request] --> P{Đúng route đăng ký/token?}
  P -->|có| Public[Chuỗi công khai cho đăng ký và cấp token]
  P -->|không| JWT{Có Bearer token không hợp lệ?}
  JWT -->|có| E401[401 trước controller]
  JWT -->|không| Food{"GET /api/foods hoặc /api/foods/**?"}
  Food -->|có| Read[Cho phép theo mẫu GET món công khai]
  Food -->|không| Other{Tài liệu API, health hoặc /error?}
  Other -->|có| Allowed[Cho phép truy cập công khai]
  Other -->|không| Role{Khớp matcher vai trò và có đúng quyền?}
  Role -->|có| C[Controller nhận yêu cầu và chuyển ID người gọi, vai trò]
  C --> S[Service áp dụng phạm vi sở hữu khi đọc đơn]
  Role -->|không| Auth{Đã xác thực?}
  Auth -->|không| E401
  Auth -->|có| E403[403 trước controller]
```

Trong chuỗi `protectedApi`, quy tắc công khai cho món ăn chỉ áp dụng với `GET`. Các yêu cầu tạo, cập nhật và ngừng bán món cần quyền `ADMIN`. Endpoint mới khớp wildcard sẽ được xét theo quyền của mẫu đó, còn yêu cầu không khớp matcher nào bị từ chối theo quy tắc cuối chuỗi. Bộ đếm trong phép kiểm đường dẫn đã đăng ký ngoài các matcher chứng minh yêu cầu bị chặn trước controller. [Cấu hình](../../../src/main/java/org/example/config/SecurityConfiguration.java), [bằng chứng trước/sau](../04-experiments/06-authorization.md).
