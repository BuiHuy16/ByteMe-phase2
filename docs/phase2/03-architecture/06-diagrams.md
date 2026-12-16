# Sơ đồ kiến trúc và đường xử lý

Các sơ đồ thể hiện lời gọi và ranh giới phụ thuộc quan trọng; chi tiết các lớp nằm trong [mã ứng dụng hiện tại](../../../src/main/java/org/example/). Đường xử lý giỏ hàng được đối chiếu riêng với [CartService](../../../src/main/java/org/example/service/CartService.java). [Bản thảo sơ đồ trước đó](https://github.com/BuiHuy16/ByteMe-phase2/blob/2fc83c8d2455bc3e82b93430abff9e2e223bc5a1/docs/huyhoang/G7/02_ARCHITECTURE_DIAGRAMS.md) chỉ mô tả phiên bản cải tiến lần đầu; thay đổi sang `READ_COMMITTED` thuộc phiên bản cải tiến cuối cùng.

## Triển khai và phụ thuộc

```mermaid
flowchart LR
  Client[Khách hàng / nhân viên / quản trị] --> API[REST + JWT / role policy]
  API --> App[Spring Boot: controller / service / repository]
  App --> DB[(MySQL InnoDB)]
  Driver[k6 và Python trên Kaggle] --> Jar[JAR được khóa]
  Jar --> Portable[(MySQL portable)]
```

Docker Compose build ứng dụng từ source với MySQL container; benchmark Kaggle dùng JAR đã bảo quản và MySQL/k6 portable trong một phiên riêng. Image Compose không tự chứng minh byte identity với JAR benchmark. [Dockerfile](../../../Dockerfile), [Compose](../../../compose.yaml), [bundle record](../evidence/G6-CA/BUNDLE_RECORD.json).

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

Mũi tên lỗi repository → service là **luồng exception lúc chạy**, không là import phụ thuộc repository vào service. Type lỗi được khai báo ở repository; service là bên bắt/chuyển. [ArchUnit](../../../src/test/java/org/example/ArchitectureTest.java) kiểm chiều import tĩnh.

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
  C->>S: owner, filter, page, size
  S->>R: trang ID theo createdAt DESC, id DESC
  R-->>S: ID có thứ tự
  opt trang không rỗng
    S->>R: fetch Order + items theo tập ID
  end
  S->>S: kiểm đủ ID, dựng lại thứ tự và DTO
  S->>R: count cùng filter
  S-->>C: content + total
```

Truy vấn fetch collection không mang `LIMIT/OFFSET`; trang rỗng không phát sinh fetch. [Source truy vấn](../../../src/main/java/org/example/repository/OrderRepository.java).

```mermaid
flowchart TD
  Q[HTTP request] --> P{Đúng route đăng ký/token?}
  P -->|có| Public[Chuỗi công khai cho đăng ký và cấp token]
  P -->|không| JWT{Có Bearer token không hợp lệ?}
  JWT -->|có| E401[401 trước controller]
  JWT -->|không| Food{"GET /api/foods hoặc /api/foods/**?"}
  Food -->|có| Read[Đọc món công khai, kể cả khi không gửi token]
  Food -->|không| Other{Tài liệu API, health hoặc /error?}
  Other -->|có| Allowed[Cho phép truy cập công khai]
  Other -->|không| Role{Khớp quy tắc vai trò?}
  Role -->|có| C[Controller, kiểm quyền sở hữu khi cần]
  Role -->|chưa xác thực| E401
  Role -->|sai vai trò hoặc chưa khai báo, đã xác thực| E403[403 trước controller]
```

Trong chuỗi `protectedApi`, quy tắc công khai cho món ăn chỉ áp dụng với `GET`. Các yêu cầu tạo, cập nhật và ngừng bán món cần quyền `ADMIN`. Bài test route đã đăng ký dùng counter để chứng minh request bị chặn trước controller. [Cấu hình](../../../src/main/java/org/example/config/SecurityConfiguration.java), [bằng chứng test](../../../src/test/java/org/example/FailClosedAuthorizationTest.java).
