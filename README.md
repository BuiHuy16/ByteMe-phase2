# ByteMe — Hệ thống Đặt đồ ăn (Restaurant Ordering Backend)

> Bài tập lớn Kiến trúc phần mềm – Phase 2: Khảo sát, cải tiến kiến trúc
> và đánh giá các thuộc tính chất lượng của hệ thống ByteMe.
>
> Đề bài: [Phase 1 & Phase 2](docs/2026.md#yêu-cầu-pha-1)
>
> Repository gốc: [ByteMe – Phase 1](https://github.com/maaL6/ByteMe)
>
> Báo cáo tổng hợp phase 2: [Summary report](docs/phase2/README.md)

## 1. Tổng quan

ByteMe cung cấp API REST cho một nhà hàng có một cơ sở, phục vụ ăn tại chỗ và giao hàng. Ứng dụng dùng **Java 21, Spring Boot 3.5.16, Spring Data JPA và MySQL 8.4**, xác thực bằng Spring Security và JWT ký RSA (RS256). Dự án dùng Maven Wrapper để build và Docker Compose để chạy ứng dụng cùng cơ sở dữ liệu. [Cấu hình Maven](pom.xml) · [Docker Compose](compose.yaml) · [Tài liệu Phase 2](docs/phase2/README.md)

## 2. Tính năng và vai trò

Khách chưa đăng nhập có thể xem, lọc và tìm món trong thực đơn, đăng ký tài khoản hoặc đăng nhập để lấy token.

| Vai trò | Phạm vi sử dụng |
|---|---|
| `CUSTOMER` | Quản lý giỏ, tạo đơn, xem và liệt kê đơn của mình. Chỉ được hủy đơn đang ở `PENDING`. |
| `EMPLOYEE` | Xem đơn của mọi khách, xác nhận đơn và cập nhật trạng thái theo quy tắc nghiệp vụ. Danh sách mặc định gồm các đơn đang chờ hoặc đang xử lý, kể cả đơn đang giao. Khi chỉ định `status`, danh sách lọc theo trạng thái yêu cầu. |
| `ADMIN` | Thêm, chỉnh sửa và ngừng bán món. Có thể cập nhật giá và tồn kho. |

Khi tạo đơn, backend lấy món và giá từ giỏ hiện tại. Lưu đơn, trừ tồn kho và làm trống giỏ diễn ra trong cùng giao dịch. Mục đơn lưu tên và đơn giá tại lúc đặt. Khi một yêu cầu hủy hợp lệ chuyển đơn sang `CANCELLED`, hệ thống hoàn tồn trong cùng giao dịch.

- **Ăn tại chỗ (`DINE_IN`)** cần số bàn, hỗ trợ `CASH` hoặc `BANK_TRANSFER`. Đơn đi từ `PROCESSING` thẳng tới `COMPLETED`.
- **Giao hàng (`DELIVERY`)** cần tên, số điện thoại và địa chỉ người nhận, hỗ trợ `COD` hoặc `BANK_TRANSFER`. Đơn qua `SHIPPING` trước khi hoàn tất.

Các hình thức thanh toán được ghi trên đơn. [Hợp đồng API](src/main/resources/static/openapi.yaml) mô tả các trường bắt buộc và quy tắc chuyển trạng thái.

## 3. Cải tiến kiến trúc

| Vấn đề phát hiện | Giải pháp | Thuộc tính chất lượng |
|---|---|---|
| Hai thao tác ghi có thể cùng đọc tồn kho hoặc giỏ rồi cập nhật theo dữ liệu cũ. | Khóa bi quan các hàng liên quan trong giao dịch, áp dụng thứ tự khóa nhất quán và đồng bộ thao tác sửa giỏ với checkout. Riêng thao tác thêm giỏ dùng `READ_COMMITTED` để xử lý kiểu tranh chấp khóa đã tái hiện khi tạo giỏ lần đầu. | Bảo vệ tính nhất quán của đơn, giỏ và tồn kho trong các kịch bản đã kiểm. |
| Liệt kê đơn phát sinh thêm một truy vấn mục đơn cho mỗi đơn trong trang. | Phân trang ID trước, tải đơn và các mục theo tập ID, đếm theo cùng bộ lọc và khôi phục thứ tự trang. | Giới hạn số truy vấn trong kiểm thử có mục tiêu, giữ hợp đồng phân trang và dữ liệu trả về. |
| Lớp truy cập tài khoản dùng ngoại lệ của tầng nghiệp vụ, tạo phụ thuộc ngược và chu trình. | Repository phát ngoại lệ của tầng dữ liệu. Service chuyển đổi sang lỗi nghiệp vụ hoặc lỗi lưu trữ phù hợp. ArchUnit kiểm chiều phụ thuộc và chu trình. | Ranh giới dễ kiểm tra hơn, giữ hợp đồng lỗi đăng ký và đăng nhập. |
| Quy tắc dự phòng từng cho người đã xác thực đi qua đường dẫn nằm ngoài các mẫu phân quyền. | Giữ các quy tắc công khai và theo vai trò, kết thúc chuỗi bảo vệ bằng `denyAll`. | Yêu cầu không khớp quy tắc nào bị chặn trước controller. Các đường dẫn khớp wildcard vẫn kế thừa quyền tương ứng và 18 API hiện hữu được kiểm hồi quy. |

[Khảo sát hệ thống](docs/phase2/03-architecture/03-system-assessment.md) · [Quyết định kiến trúc](docs/phase2/architecture-decisions.md) · [Ma trận truy vết tới mã và bằng chứng](docs/phase2/03-architecture/07-traceability.md)

## 4. Kết quả trước và sau cải tiến

So sánh hệ thống ban đầu với phiên bản hoàn thiện trên **ba phiên Kaggle CPU Intel hợp lệ cho mỗi cấu hình**, với dữ liệu, tải và bộ công cụ tương thích. Các giá trị độ trễ là trung vị của phân vị tính riêng theo phiên.

| Chỉ số | Hệ thống ban đầu | Phiên bản hoàn thiện |
|---|---:|---:|
| Danh sách đơn, p95 (ms) | 27,032 | 18,973 |
| Danh sách đơn, p99 (ms) | 33,971 | 25,563 |
| Thanh toán, p95 (ms) | 47,810 | 49,025 |
| Thanh toán, p99 (ms) | 69,858 | 74,411 |
| Vòng vi phạm khi quản trị viên cập nhật tồn kho đồng thời với thanh toán | 37/45 | 0/45 |
| Vòng checkout bị từ chối hợp lệ trong cùng kịch bản tranh chấp | 0/45 | 42/45 |
| MySQL `Queries` trên mỗi yêu cầu trong tải ghi, trung vị | 8,500 | 9,500 |

Danh sách đơn phản hồi nhanh hơn. Đổi lại, độ trễ thanh toán và số truy vấn trên mỗi yêu cầu ghi tăng trong phép đo. Trong kịch bản tranh chấp tồn kho có chủ đích, khóa NOWAIT bảo toàn dữ liệu nhưng 42/45 checkout bị từ chối hợp lệ và có thể cần thực hiện lại. Tỷ lệ này chỉ áp dụng cho kịch bản đã kiểm. Bộ đếm `Queries` bao trùm toàn pha tải ghi, nên chưa thể quy mức tăng cho riêng thao tác khóa giỏ. Tải đọc dùng tốc độ cố định, vì vậy kết quả chưa xác định thông lượng cực đại. Ba phiên và số vòng tranh chấp hữu hạn cũng chưa đủ để kết luận hệ thống hết deadlock ở mọi tải.

[Đánh giá trước và sau](docs/phase2/04-experiments/11-before-after-evaluation.md) · [Phương pháp](docs/phase2/04-experiments/02-methodology.md) · [Kết quả và bằng chứng từng phiên](docs/phase2/04-experiments/10-run-results.md)

## 5. Kiến trúc và mã nguồn

ByteMe là một ứng dụng Spring Boot đơn khối dùng một cơ sở dữ liệu MySQL/InnoDB. Luồng chính đi từ HTTP qua bộ lọc bảo mật, controller, service, repository rồi tới MySQL. Service điều phối giao dịch và áp dụng quy tắc nghiệp vụ, gồm phạm vi sở hữu đơn.

| Package | Trách nhiệm |
|---|---|
| [`controller`](src/main/java/org/example/controller) | Nhận HTTP/JSON, kiểm đầu vào và chuyển yêu cầu đến service. |
| [`service`](src/main/java/org/example/service) | Thực hiện nghiệp vụ và quản lý ranh giới giao dịch. |
| [`repository`](src/main/java/org/example/repository) | Truy vấn, ghi và khóa dữ liệu thông qua Spring Data JPA. |
| [`entity`](src/main/java/org/example/entity), [`dto`](src/main/java/org/example/dto) | Mô hình lưu trữ và dữ liệu yêu cầu, phản hồi. |
| [`config`](src/main/java/org/example/config), [`platform`](src/main/java/org/example/platform) | Cấu hình phân quyền và thành phần kỹ thuật như ký JWT, băm mật khẩu, giới hạn đăng nhập. |
| [`common`](src/main/java/org/example/common), [`shared/api`](src/main/java/org/example/shared/api) | Xử lý lỗi dùng chung, vai trò và định danh người dùng đã xác thực. |

[Sơ đồ và trình tự xử lý](docs/phase2/03-architecture/06-diagrams.md) · [Lược đồ MySQL](src/main/resources/db/schema.sql)

<a name="3-cài-đặt-và-khởi-chạy"></a>

## 6. Cài đặt và khởi chạy

Chạy các lệnh từ thư mục gốc repository. Cần **Docker có Compose** và **Python 3**. Dockerfile cung cấp Java 21 cho cách chạy bằng Compose. Cài **JDK 21** nếu chạy backend trực tiếp hoặc chạy Maven.

### Chuẩn bị khóa JWT

Linux hoặc macOS:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install cryptography==50.0.2
.venv/bin/python scripts/generate-keys.py
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install cryptography==50.0.2
.\.venv\Scripts\python.exe scripts/generate-keys.py
```

Script lưu cặp khóa trong `.local/` và giữ cặp khóa hiện có. Với Compose, chạy `scripts/prepare-docker-keys.py` bằng Python trong môi trường vừa tạo để chuẩn bị bản sao tại `.local/docker-keys/`:

```sh
# Linux / macOS
.venv/bin/python scripts/prepare-docker-keys.py
```

```powershell
# Windows
.\.venv\Scripts\python.exe scripts/prepare-docker-keys.py
```

### Chạy bằng Docker Compose

```sh
docker compose up --build -d
docker compose ps
```

Backend chờ MySQL sẵn sàng. Kiểm tra [health](http://localhost:8080/actuator/health) và [Swagger UI](http://localhost:8080/swagger-ui/index.html) sau khi backend khởi động. Các cổng mặc định chỉ được công bố trên `127.0.0.1`. Nếu backend trên Linux báo lỗi quyền đọc khóa của bind mount, kiểm tra quyền của tiến trình trong container (UID `10001`) với thư mục và bản sao khóa, hoặc chọn cách chạy JVM bên dưới.

### Chạy backend bằng JVM trên máy

Khởi động MySQL với `docker compose up -d mysql` và đợi dịch vụ báo healthy. Với cấu hình Compose mặc định, chạy một trong hai lệnh sau:

```sh
DB_URL=jdbc:mysql://localhost:3306/starter DB_USERNAME=starter DB_PASSWORD=local-development-only ./mvnw spring-boot:run
```

```powershell
$env:DB_URL = 'jdbc:mysql://localhost:3306/starter'
$env:DB_USERNAME = 'starter'
$env:DB_PASSWORD = 'local-development-only'
.\mvnw.cmd spring-boot:run
```

JVM dùng khóa trong `.local/` theo mặc định. Nếu đổi cổng hoặc thông tin MySQL, cập nhật các biến `DB_*` tương ứng. [Hướng dẫn triển khai](docs/phase2/06-guides/01-deployment.md) ghi chi tiết cấu hình.

### Nạp dữ liệu mẫu

Compose nạp schema khi tạo volume MySQL mới. Để thử bằng tài khoản mẫu, mở shell trong container bằng `docker compose exec mysql sh` rồi nạp seed một lần trên cơ sở dữ liệu phát triển:

```sh
mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE" < /opt/byteme/seed.sql
exit
```

Mật khẩu chung của các tài khoản demo là `ByteMeDemo!2026`.

| Vai trò | Email mẫu |
|---|---|
| Quản trị viên | `admin@byteme.example` |
| Nhân viên | `huong.employee@byteme.example` |
| Khách hàng | `an.customer@byteme.example` |

## 7. API và kiểm thử

Mở [Swagger UI](http://localhost:8080/swagger-ui/index.html) khi ứng dụng đang chạy, hoặc đọc [OpenAPI YAML](src/main/resources/static/openapi.yaml) trong repository. Đăng nhập tại `POST /api/auth/token` bằng email và mật khẩu, rồi dùng `accessToken` trong header `Authorization: Bearer <token>` cho các API yêu cầu xác thực. [Hướng dẫn API theo vai trò](docs/phase2/06-guides/02-api.md) tóm tắt các nhóm thao tác.

<a name="6-kiểm-thử"></a>

### Kiểm thử

| Phạm vi | Lệnh và điều kiện |
|---|---|
| Bộ nhẹ, gồm kiểm thử nghiệp vụ, web và ArchUnit | `./mvnw test -Dtest="!*IntegrationTest,!DatabaseDesignTests"` |
| Toàn bộ bộ kiểm | `./mvnw test`. Cần Docker đang chạy cho MySQL Testcontainers. |
| HTTP hộp đen | `python -X utf8 scripts/test-endpoints.py`. Cần backend và dịch vụ `mysql` trong Compose đang chạy. |

Trên PowerShell, dùng `.\mvnw.cmd` thay cho `./mvnw` và đặt đối số Maven có dấu phẩy trong dấu ngoặc kép. [Hướng dẫn kiểm thử và hồ sơ kết quả](docs/phase2/06-guides/03-testing.md)

## 8. Tài liệu kỹ thuật

| Giai đoạn | Tài liệu |
|---|---|
| Phase 1 · Hệ thống ban đầu | [Đặc tả 18 ca sử dụng](docs/phase1-archive/Project%20KTPM.md), [kiến trúc](docs/phase1-archive/architecture-single-restaurant.md), [thiết kế cơ sở dữ liệu](docs/phase1-archive/database-design.md), [báo cáo bảo mật](docs/phase1-archive/security-report.md), [kết quả đo tải Phase 1](kaggle/results/phase1-baseline/README.md). |
| Phase 2 · Khảo sát và cải tiến | [Mục lục báo cáo](docs/phase2/README.md), [đánh giá thực nghiệm](docs/phase2/04-experiments/11-before-after-evaluation.md), [chỉ mục bằng chứng](docs/phase2/evidence/index.md), [hướng dẫn tái lập](docs/phase2/06-guides/04-benchmark-reproduction.md). |
