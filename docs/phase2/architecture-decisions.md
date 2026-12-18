# Quyết định kiến trúc

Bốn quyết định giữ kiến trúc ứng dụng Spring Boot đơn khối, phân lớp và dùng một cơ sở dữ liệu MySQL. Phạm vi tập trung vào các vấn đề đã quan sát được trên đường ghi, truy xuất danh sách đơn, xử lý lỗi tài khoản và phân quyền. [Khảo sát hệ thống](03-architecture/03-system-assessment.md) trình bày bằng chứng và các vấn đề ngoài phạm vi cải tiến.

[Bản quyết định được chấp thuận ngày 28/11/2026 và phụ lục khóa giỏ ngày 09/12/2026](https://github.com/BuiHuy16/ByteMe-phase2/blob/174310518405a426555cc99d34724da5f235cbbb/docs/phase2/03_ARCHITECTURE_DECISIONS.md) lưu đầy đủ nội dung gốc. Các ngưỡng dưới đây là tiêu chí kỹ thuật của đồ án. Kết quả đối chiếu từng tiêu chí nằm trong [ma trận truy vết](03-architecture/07-traceability.md).

## ADR-001 — Tính nhất quán khi ghi đồng thời

Hệ thống ban đầu đọc rồi cập nhật tồn kho mà chưa tuần tự hóa các thao tác tranh chấp. Phép chẩn đoán tái hiện quá bán và mất cập nhật. Phép đo chính thức ghi 37/45 vòng sai tồn kho khi quản trị viên cập nhật cùng lúc với thanh toán. [Bằng chứng đồng thời](04-experiments/03-concurrency.md).

| Phương án | Lý do lựa chọn hoặc giới hạn |
|---|---|
| Khóa hàng bi quan trong giao dịch hiện có | **Được chọn.** Dùng cùng khóa cho các thao tác thay đổi tồn kho. Khóa giỏ trước khi đọc và khóa món theo thứ tự ID tăng dần. Giữ được mô hình dữ liệu và ranh giới hoàn tác. |
| Khóa lạc quan với `@Version` | Phát hiện xung đột khi ghi. Cần thay lược đồ, bổ sung xử lý xung đột và bảo vệ giỏ riêng. Việc thử lại yêu cầu tạo đơn khó bảo đảm khi API chưa có khóa chống lặp yêu cầu. |
| Cập nhật SQL nguyên tử có điều kiện | Có thể chặn việc trừ tồn vượt số lượng. Vẫn cần xử lý riêng thao tác cùng giỏ, dữ liệu chụp vào đơn và tính nhất quán với trạng thái JPA. |

Tranh chấp khóa dự kiến được hoàn tác và trả `409 CONCURRENT_UPDATE`. Khóa có thể làm tăng độ trễ ghi. Phạm vi khóa giỏ được bổ sung sau khi tái hiện mất cập nhật giữa sửa giỏ và thanh toán. Phiên bản cải tiến cuối cùng dùng `READ_COMMITTED` riêng cho thao tác thêm vào giỏ để xử lý gap lock đã tái hiện khi tạo giỏ lần đầu. [Thứ tự khóa, hoàn tác và bằng chứng đối chứng](03-architecture/04-decisions/01-concurrency-and-transactions.md).

**Tiêu chí kỹ thuật.** Kịch bản cập nhật tồn kho đồng thời với thanh toán cần 0/45 vòng vi phạm và 0 vòng lỗi máy chủ trên ba phiên Intel hợp lệ. Phép kiểm hai yêu cầu cùng mua một món cần ít nhất 45 vòng có bằng chứng giao dịch giao nhau, không quá bán hoặc mất cập nhật. Hai yêu cầu thanh toán trên cùng giỏ chỉ được ghi tối đa một đơn, trừ tồn một lần và không có vòng vi phạm hoặc lỗi máy chủ trong 45 vòng. Trung vị theo phiên của p95/p99 thanh toán không vượt 52,591/76,844 ms, tương ứng mức tăng tối đa 10%. Các hành vi thanh toán, hủy, hoàn tác, quyền và bản chụp đơn phải đạt kiểm thử hồi quy.

## ADR-002 — Truy xuất danh sách đơn theo hai bước

Phân trang đơn rồi tải từng tập `order_items` gây N+1. Lựa chọn cần giảm số lượt truy vấn mà vẫn giữ đúng trang đơn, số lượng kết quả và dữ liệu món trong mỗi đơn. [Kết quả ghi SQL](04-experiments/04-sql-performance.md).

| Phương án | Lý do lựa chọn hoặc giới hạn |
|---|---|
| Phân trang ID, sau đó tải đơn cùng các mục | **Được chọn.** Giới hạn truy vấn theo một trang ID và giữ nguyên hợp đồng API. Truy vấn đếm dùng cùng bộ lọc. |
| Tải theo lô | Ít thay đổi mã hơn. Số truy vấn vẫn phụ thuộc cỡ lô và hành vi của ORM. |
| Chiếu trực tiếp sang DTO | Có thể tránh tải entity. Dữ liệu phẳng lặp hàng đơn khi có nhiều mục, làm phức tạp phân trang và tăng phần ánh xạ hợp đồng API trong tầng dữ liệu. |

Truy vấn lấy các mục có thể trả nhiều hàng cho một đơn. Tầng nghiệp vụ phải dựng lại thứ tự theo trang ID và kiểm tra đơn bị thiếu hoặc trùng. [Cách truy vấn, phân trang và xử lý trang rỗng](03-architecture/04-decisions/02-efficient-order-reading.md).

**Tiêu chí kỹ thuật.** Tối đa 4 câu SELECT được ghi trên mỗi yêu cầu ở cỡ trang 1/5/20/50, loại bỏ truy vấn riêng cho từng đơn và giữ hợp đồng phân trang, lọc, quyền sở hữu và DTO. Trên ít nhất ba phiên hợp lệ, tải danh sách đơn giữ khoảng 5 yêu cầu/giây và không có lỗi hoặc từ chối nghiệp vụ. Trung vị p95/p99 không vượt 28,384/35,670 ms, tương ứng mức tăng tối đa 5%. Chỉ kết luận độ trễ cải thiện khi ít nhất một phân vị giảm từ 10% trở lên, tương ứng p95 ≤24,329 ms hoặc p99 ≤30,574 ms. Số câu SQL, thời gian thực thi và số hàng đọc được xem cùng độ trễ.

## ADR-003 — Ranh giới phụ thuộc và lỗi tài khoản

Lớp truy cập tài khoản từng nhập hai ngoại lệ của tầng nghiệp vụ, tạo một chu trình giữa hai tầng. Kiến trúc chọn khai báo ngoại lệ dữ liệu ngay ở repository và chuyển đổi tại các dịch vụ đăng ký, đăng nhập. Cách này giữ nguyên hợp đồng lỗi. Dùng gói `common` chỉ chuyển chỗ hai kiểu lỗi mà chưa làm rõ ranh giới trách nhiệm. Tách các cổng ứng dụng và mô hình riêng đòi hỏi thay đổi rộng hơn phạm vi đã khảo sát. Đánh đổi là thêm kiểu ngoại lệ và phép chuyển đổi rõ ràng tại tầng nghiệp vụ. [Thiết kế ranh giới lỗi](03-architecture/04-decisions/03-dependency-boundaries.md).

**Tiêu chí kỹ thuật.** ArchUnit kiểm 0 phụ thuộc `repository → service` và 0 chu trình giữa các package tầng chính. Kiểm thử đăng ký và đăng nhập giữ hợp đồng lỗi, gồm `409 ACCOUNT_CONFLICT` cho tài khoản trùng và phản hồi không lộ chi tiết hệ quản trị khi lưu trữ thất bại. Kết quả đánh giá thay đổi cấu trúc phụ thuộc, chưa định lượng công sức bảo trì. [Kết quả kiểm chứng](04-experiments/05-dependency-boundaries.md).

## ADR-004 — Phân quyền từ chối theo mặc định

Quy tắc dự phòng của hệ thống ban đầu có thể cho người đã xác thực đi qua đường dẫn không khớp bất kỳ quy tắc nào. Kiến trúc giữ các quy tắc công khai và theo vai trò, rồi kết thúc chuỗi bảo vệ bằng `denyAll`. Giữ quy tắc cũ phụ thuộc vào việc rà thủ công từng đường dẫn. Thêm các mẫu từ chối theo tiền tố làm chính sách phức tạp và vẫn có thể bỏ sót. Với quy tắc được chọn, yêu cầu nằm ngoài tất cả matcher bị từ chối, còn endpoint khớp wildcard kế thừa quyền của mẫu đó. Khi thêm API, cần kiểm tra phương thức HTTP, mẫu đường dẫn và quyền đang áp dụng, sau đó kiểm thử quyền dự kiến. [Thiết kế phân quyền](03-architecture/04-decisions/04-fail-closed-authorization.md).

**Tiêu chí kỹ thuật.** Giữ quyền của 18 thao tác qua ma trận bốn loại người gọi. Với đường dẫn thử đã đăng ký nằm ngoài mọi matcher hiện có, ba vai trò đã xác thực nhận `403`, khách chưa xác thực nhận `401` và controller không được gọi. Kiểm thử hồi quy tiếp tục bảo vệ hợp đồng lỗi và các header hiện có. [Kết quả kiểm chứng](04-experiments/06-authorization.md).
