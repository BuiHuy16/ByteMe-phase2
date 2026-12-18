# Báo cáo tổng hợp ByteMe Phase 2

ByteMe là backend đặt món cho một nhà hàng, phục vụ khách ăn tại chỗ và giao hàng. Phase 2 khảo sát hệ thống đã xây dựng ở Phase 1 để cải thiện tính nhất quán dữ liệu, hiệu năng truy xuất, khả năng bảo trì và phân quyền. Nhóm dựa trên lỗi đã tái hiện, phân tích mã nguồn và thực nghiệm trước/sau trên Kaggle CPU để lựa chọn và đánh giá các giải pháp kiến trúc.

## Mục lục

| Thứ tự | Nội dung | Tài liệu |
|---|---|---|
| 01 | Tổng quan | [Bài toán và câu hỏi đánh giá](01-project-overview.md) |
| 02 | Yêu cầu và cơ sở đối chiếu | [Phạm vi, thuộc tính chất lượng và mốc so sánh](02-requirements-and-baseline.md) |
| 03 | Kiến trúc | [Khảo sát hệ thống](03-architecture/03-system-assessment.md), [quyết định kiến trúc](architecture-decisions.md), [thiết kế sau cải tiến](03-architecture/05-improved-architecture.md), [sơ đồ](03-architecture/06-diagrams.md), [ma trận truy vết](03-architecture/07-traceability.md) |
| 04 | Thực nghiệm | [Chỉ mục thực nghiệm](04-experiments/README.md), [phương pháp](04-experiments/02-methodology.md), [kết quả từng phiên](04-experiments/10-run-results.md), [đánh giá trước và sau](04-experiments/11-before-after-evaluation.md) |
| 05 | Kết luận | [Kết quả, đánh đổi và hướng đánh giá tiếp theo](05-conclusion.md) |
| 06 | Hướng dẫn | [Triển khai](06-guides/01-deployment.md), [API](06-guides/02-api.md), [kiểm thử](06-guides/03-testing.md), [tái lập phép đo](06-guides/04-benchmark-reproduction.md) |

## 1. Mục tiêu và phạm vi cải tiến

ByteMe sử dụng Java 21, Spring Boot, Spring Security/JWT, MySQL/InnoDB và Docker Compose. Hệ thống kế thừa 18 ca sử dụng của Phase 1, gồm quản lý tài khoản, thực đơn, giỏ hàng và đơn hàng với ba vai trò khách hàng, nhân viên và quản trị viên.

Nhóm giữ kiến trúc ứng dụng đơn khối phân lớp (`Controller → Service → Repository → MySQL`) và hợp đồng REST API hiện có. Phạm vi cải tiến tập trung vào những đường xử lý có vấn đề chất lượng đã được quan sát trong nghiệp vụ một nhà hàng.

- Bảo toàn dữ liệu đơn, giỏ và tồn kho khi các yêu cầu ghi diễn ra đồng thời.
- Giảm chi phí truy xuất danh sách đơn, giữ đúng phân trang, bộ lọc và quyền sở hữu.
- Loại bỏ phụ thuộc ngược từ tầng dữ liệu vào tầng nghiệp vụ.
- Từ chối yêu cầu không khớp quy tắc phân quyền nào, đồng thời giữ quyền của các API hiện hữu.

Xem [đề bài](../2026.md), [đặc tả 18 ca sử dụng](../phase1-archive/Project%20KTPM.md) và [kiến trúc ban đầu](03-architecture/02-original-architecture.md).

## 2. Các vấn đề phát hiện trong hệ thống ban đầu

Các phép chẩn đoán và kiểm thử bổ sung cho khảo sát mã nguồn, giúp xác nhận bốn vấn đề cần ưu tiên.

| Vấn đề | Bằng chứng trước cải tiến | Tác động đến hệ thống |
|---|---|---|
| Mất cập nhật tồn kho khi ghi đồng thời | Checkout đã dùng `@Transactional` nhưng thiếu khóa phù hợp khi đọc rồi cập nhật tồn kho. Chẩn đoán hai khách cùng mua một món ghi nhận 6/15 vòng quá bán. Trong benchmark chính thức, quản trị viên cập nhật tồn kho đồng thời với thanh toán (C4) có 37/45 vòng sai dữ liệu dù cả hai yêu cầu thành công. [Kết quả đồng thời](04-experiments/03-concurrency.md) | Sai lệch tồn kho, ảnh hưởng trực tiếp đến tính đúng đắn của việc đặt món. |
| N+1 khi liệt kê đơn | Nhật ký SQL ghi 4/8/23/53 câu SELECT khi trả trang 1/5/20/50 đơn, gồm một câu kiểm tra phiên bản kết nối và một SELECT `order_items` cho mỗi đơn. [Nhật ký SQL gốc](evidence/g2.3/2026-11-19/query/q1-order-listing.json) | Số lượt truy vấn tăng theo số đơn trong trang. |
| Phụ thuộc ngược giữa các tầng | `MySqlAccountRepository` nhập hai ngoại lệ của service, tạo một chu trình `repository → service → repository`. Khi áp dụng bộ bảy quy tắc ArchUnit, hai quy tắc phát hiện vi phạm. [Bằng chứng cấu trúc phụ thuộc](04-experiments/05-dependency-boundaries.md) | Tăng liên kết giữa tầng dữ liệu và nghiệp vụ, làm thay đổi lỗi tài khoản khó cô lập hơn. |
| Quy tắc phân quyền dự phòng quá rộng | Với `.anyRequest().authenticated()`, đường dẫn thử đã đăng ký nằm ngoài các mẫu phân quyền trả HTTP 200 và controller chạy một lần với mỗi vai trò đã xác thực. [Bản ghi kiểm thử trước cải tiến](04-experiments/06-authorization.md) | Đường dẫn ngoài các quy tắc hiện có có thể được truy cập chỉ bằng một token hợp lệ. |

Kết quả về quá bán từ phép chẩn đoán và kết quả tải chính thức dùng giao thức đồng bộ khác nhau. Mỗi phép kiểm được xét theo phạm vi riêng trong [khảo sát hệ thống](03-architecture/03-system-assessment.md) và [quá trình phát hiện vấn đề](04-experiments/01-problem-discovery.md).

## 3. Bốn quyết định cải tiến kiến trúc

### ADR-001 — Tính nhất quán khi xử lý đồng thời

Chọn khóa bi quan ở cấp bản ghi trong các giao dịch MySQL hiện có. Checkout khóa giỏ trước, sau đó lấy khóa các món theo ID tăng dần. Kiểm tra tồn kho, lưu đơn và bản chụp món, trừ tồn kho và làm trống giỏ cùng thuộc một transaction. Hủy đơn khóa Order trước khi hoàn tồn, còn quản trị viên sử dụng cùng cơ chế khóa Food khi cập nhật món. Tranh chấp khóa NOWAIT trả `409 CONCURRENT_UPDATE` và hoàn tác giao dịch.

Phương án này tận dụng ranh giới transaction và schema hiện tại. Khóa lạc quan cần quản lý phiên bản và xử lý xung đột tại nhiều đường ghi. Cập nhật tồn kho bằng SQL nguyên tử vẫn cần bảo vệ riêng tính nhất quán của giỏ và đơn.

Sau lần đo đầu tiên, nhóm tái hiện mất cập nhật giữa sửa giỏ và checkout trong 12/12 vòng chẩn đoán. Giải pháp được bổ sung khóa Cart, khóa User khi tạo giỏ lần đầu và kiểm tra lại giỏ dưới khóa. Hai smoke test sau đó ghi nhận deadlock khi tạo giỏ. Phép tái hiện với hai người dùng khác nhau trên MySQL và dấu vết InnoDB xác định gap lock tại `uq_carts_user` dưới `REPEATABLE_READ`. Nhóm chỉ đổi sang `READ_COMMITTED` cho `CartService.addToCart`. Phép kiểm lại không còn ghi nhận mất cập nhật trong 12 vòng tương ứng. Bộ kiểm đồng thời của giỏ hàng gồm 225 vòng kiểm tranh chấp tại ranh giới khóa và 45 vòng tạo giỏ với hai người dùng khác nhau, đều có kết quả hợp lệ.

[Thiết kế khóa và giao dịch](03-architecture/04-decisions/01-concurrency-and-transactions.md) · [OrderService](../../src/main/java/org/example/service/OrderService.java) · [CartService](../../src/main/java/org/example/service/CartService.java) · [FoodRepository](../../src/main/java/org/example/repository/FoodRepository.java) · [Hồ sơ chẩn đoán và dấu vết khóa](evidence/G4-CA/TECHNICAL_REVIEW.md)

### ADR-002 — Truy xuất danh sách đơn theo hai bước

Thay cơ chế lấy từng tập `order_items` bằng truy vấn trang ID đơn theo người sở hữu, trạng thái, loại đơn và thứ tự `createdAt DESC, id DESC`. Sau đó lấy Order cùng items bằng một truy vấn `LEFT JOIN FETCH` trên tập ID, dựng lại thứ tự trang và đếm tổng số đơn theo cùng bộ lọc.

Tách việc xác định trang khỏi truy vấn tải tập hợp món giúp giữ đúng số đơn trên trang khi mỗi đơn có nhiều mục. Phép kiểm trên MySQL Testcontainers xác nhận cả bốn cỡ trang 1/5/20/50 đều dùng ba câu SELECT, giữ đúng dữ liệu, thứ tự và quyền sở hữu.

[Thiết kế truy vấn](03-architecture/04-decisions/02-efficient-order-reading.md) · [OrderRepository](../../src/main/java/org/example/repository/OrderRepository.java) · [OrderService](../../src/main/java/org/example/service/OrderService.java) · [Kiểm chứng SQL](04-experiments/04-sql-performance.md) · [Kết quả kiểm thử](evidence/G5-04/result.json)

### ADR-003 — Ranh giới phụ thuộc và xử lý lỗi tài khoản

`MySqlAccountRepository` phát sinh ngoại lệ thuộc tầng repository và giữ nguyên nguyên nhân lỗi. `RegisterService` và `LoginService` chuyển đổi các ngoại lệ này thành lỗi của tầng nghiệp vụ. Hợp đồng đăng ký, đăng nhập và phản hồi `409 ACCOUNT_CONFLICT` được giữ qua kiểm thử hồi quy.

Hai quy tắc ArchUnit được thêm để cấm repository phụ thuộc service và cấm chu trình giữa các package tầng chính. Cách sửa này tập trung vào đúng chiều phụ thuộc đã vi phạm, với phạm vi thay đổi nhỏ hơn việc thiết kế lại toàn bộ mô hình ứng dụng.

[Thiết kế ranh giới lỗi](03-architecture/04-decisions/03-dependency-boundaries.md) · [MySqlAccountRepository](../../src/main/java/org/example/repository/MySqlAccountRepository.java) · [RegisterService](../../src/main/java/org/example/service/RegisterService.java) · [ArchitectureTest](../../src/test/java/org/example/ArchitectureTest.java) · [Kết quả trước/sau](04-experiments/05-dependency-boundaries.md)

### ADR-004 — Phân quyền từ chối theo mặc định

Giữ các quy tắc công khai và theo vai trò, đổi quy tắc cuối của chuỗi bảo vệ từ `.anyRequest().authenticated()` sang `.anyRequest().denyAll()`. Yêu cầu nằm ngoài tất cả matcher bị chặn trước controller. Endpoint mới khớp các mẫu wildcard như `GET /api/foods/**`, `/api/cart/**` hoặc `GET /api/orders/**` vẫn kế thừa quyền tương ứng, do đó cần kiểm tra quyền khi mở rộng API.

Nhóm kiểm thử bằng một controller được đăng ký ngoài mọi matcher, kết hợp ma trận phân quyền của 18 thao tác với bốn loại người gọi. Bộ đếm số lần vào controller cho phép xác định chính xác yêu cầu bị chặn ở tầng bảo mật.

[Thiết kế phân quyền](03-architecture/04-decisions/04-fail-closed-authorization.md) · [SecurityConfiguration](../../src/main/java/org/example/config/SecurityConfiguration.java) · [FailClosedAuthorizationTest](../../src/test/java/org/example/FailClosedAuthorizationTest.java) · [Bản ghi trước/sau](04-experiments/06-authorization.md)

Xem [các phương án đã cân nhắc và tiêu chí đánh giá](architecture-decisions.md), [sơ đồ kiến trúc sau cải tiến](03-architecture/06-diagrams.md) và [ma trận truy vết từ vấn đề đến mã nguồn và thực nghiệm](03-architecture/07-traceability.md).

## 4. Phương pháp thực nghiệm

Nhóm sử dụng ba cấp bằng chứng. Chẩn đoán và kiểm thử có mục tiêu để tái hiện lỗi, kiểm cơ chế và bất biến nghiệp vụ. Smoke test xác nhận bộ chạy, triển khai, thu số liệu và reset dữ liệu. Benchmark chính thức đánh giá trước/sau theo cùng giao thức tải.

| Thành phần | Cấu hình thực nghiệm chính thức |
|---|---|
| Phần cứng và công cụ | Kaggle CPU Intel Xeon 2,20 GHz, quota 4 core, Ubuntu 24.04, Java 21.0.13, MySQL 8.4.13, k6 0.55.2 |
| Dữ liệu | 10 danh mục, 5.000 món phục vụ tải đọc, 500 đơn của một khách hàng (hai mục/đơn), 20 tài khoản ghi với món riêng và một món dùng chung để kiểm tranh chấp |
| W1 — Tải đọc | 60 giây làm nóng, 180 giây đo. Liệt kê món, tìm món và liệt kê đơn lần lượt 10/5/5 yêu cầu/giây. Danh sách đơn dùng trang đầu, cỡ trang 20 |
| W2 — Tải ghi | 10 người dùng ảo trong 180 giây, lặp lần lượt thêm món, sửa giỏ, checkout và hủy đơn |
| W3 — Tranh chấp | Hai checkout cùng món, hai checkout cùng giỏ, quản trị viên cập nhật tồn kho đồng thời với checkout. Mỗi tình huống có 15 vòng/phiên, đối chiếu HTTP với trạng thái DB cuối vòng |
| Chỉ số | Độ trễ p50/p95/p99, RPS, phản hồi HTTP, vi phạm dữ liệu, thống kê truy vấn MySQL, khóa và tài nguyên CPU/RSS |

Ba cấu hình ứng dụng được tổng hợp riêng, mỗi cấu hình có ba phiên Intel hợp lệ. Commit mã nguồn ứng dụng tương ứng là `510f641` (ban đầu), `780193d` (cải tiến lần đầu) và `574910d` (hoàn thiện). Nhóm đối chiếu manifest về phần cứng, toolchain, cấu hình ứng dụng, workload và checksum dữ liệu. Các lần chạy AMD và lần lỗi khởi động MySQL trước khi tạo tải được lưu riêng. Các phiên hợp lệ có độ trễ cao hoặc phản hồi xung đột vẫn được giữ để đánh giá.

Độ trễ được tính phân vị trong từng phiên, sau đó lấy trung vị của ba giá trị theo phiên. Biểu đồ độ trễ thể hiện trung vị bằng cột và phân vị từng phiên bằng điểm tròn. Các nhãn **Ban đầu**, **Trung gian** và **Hoàn thiện** tương ứng với hệ thống ban đầu, phiên bản cải tiến lần đầu và phiên bản cải tiến cuối cùng.

[Giao thức và giới hạn thực nghiệm](04-experiments/02-methodology.md) · [Cấu hình benchmark](../../benchmarks/phase2/kaggle/configuration-lock.json) · [Bảng và ZIP của từng phiên](04-experiments/10-run-results.md) · [Nguồn gốc mã nguồn và JAR](evidence/provenance.md) · [Hướng dẫn tái lập](06-guides/04-benchmark-reproduction.md)

## 5. Kết quả định lượng trước và sau

### Tính nhất quán dữ liệu

Trong kịch bản C4, tồn kho ban đầu bằng 10, khách đặt 3 món và quản trị viên gán tồn kho mới bằng 20. Khi cả hai thao tác thành công, tồn kho cuối phải là 17 hoặc 20 tùy thứ tự thực hiện. Trước cải tiến, 37/45 vòng có tồn kho cuối bằng 7 dù cả hai yêu cầu thành công. Sau cải tiến, kết quả dữ liệu phù hợp với các thao tác đã thực hiện trong cả 45 vòng của mỗi cấu hình.

![Phân loại kết quả 45 vòng quản trị viên cập nhật tồn kho đồng thời với checkout](04-experiments/charts/c4-outcomes.svg)

Phiên bản hoàn thiện có 3/45 vòng cả hai thao tác thành công và dữ liệu đúng. Trong 42/45 vòng còn lại (93,33%), checkout nhận `409 CONCURRENT_UPDATE`, đơn chưa được tạo, giỏ vẫn còn món và phép cập nhật tồn kho của quản trị viên thành công. Kết quả **37/45 → 0/45 vòng vi phạm**, 0 lỗi máy chủ, đi cùng chi phí từ chối checkout khi tranh chấp. Tỷ lệ từ chối 93,33% chỉ thuộc kịch bản chủ động gây tranh chấp này. [Bảng phân loại và bằng chứng từng vòng](04-experiments/03-concurrency.md#phân-loại-kết-quả-quản-trị-viên-cập-nhật-tồn-kho-đồng-thời-với-checkout-c4).

### Hiệu năng truy xuất và chi phí ghi

| Chỉ số | Hệ thống ban đầu | Cải tiến lần đầu | Phiên bản hoàn thiện |
|---|---:|---:|---:|
| Danh sách đơn p95 (ms) | 27,032 | 20,482 | **18,973** |
| Danh sách đơn p99 (ms) | 33,971 | 25,949 | **25,563** |
| Checkout p95 (ms) | 47,810 | 50,716 | 49,025 |
| Checkout p99 (ms) | 69,858 | 75,608 | 74,411 |
| Checkout RPS | 95,677 | 88,569 | 96,156 |
| MySQL Queries/request đọc | 11,260 | 6,508 | 6,508 |
| MySQL Queries/request ghi | 8,500 | 8,500 | 9,500 |
| HTTP 409 khi thêm giỏ trong W2 | 29/53.546 | 24/45.752 | **0/53.862** |

![Độ trễ p95 danh sách đơn trên ba cấu hình](04-experiments/charts/order-list-p95.svg)

Ở phiên bản hoàn thiện, p95 và p99 danh sách đơn giảm lần lượt **29,81% và 24,75%** trên cùng tải đọc khoảng 5 yêu cầu/giây, với 0 lỗi HTTP. Phép chẩn đoán SQL trước cải tiến ghi mẫu N+1, còn kiểm thử sau cải tiến xác nhận ba SELECT ứng dụng ở các cỡ trang đã kiểm. Hai phép kiểm SQL sử dụng fixture và phương pháp thu truy vấn khác nhau, nên tỷ lệ cải thiện độ trễ dựa trên benchmark chính thức.

![Độ trễ p99 checkout và ngưỡng đánh giá](04-experiments/charts/checkout-p99.svg)

Checkout có trung vị p95 tăng 2,54% và p99 tăng 6,52%, trong khi RPS trung vị gần với hệ thống ban đầu. Cả hai trung vị độ trễ của phiên bản cuối nằm dưới ngưỡng chấp nhận tăng 10% mà nhóm chọn trước khi đo (52,591/76,844 ms). Biểu đồ giữ cả phiên chậm ở nhóm cải tiến lần đầu, có p99 vượt ngưỡng.

[Báo cáo đánh giá ba cấu hình và khoảng dao động](04-experiments/11-before-after-evaluation.md) · [Dữ liệu tổng hợp](evidence/G6-CA/AGGREGATION_EVALUATION.json) · [Các biểu đồ thực nghiệm](04-experiments/charts/README.md)

### Ranh giới phụ thuộc, phân quyền và hồi quy

| Chỉ số hoặc phép kiểm | Trước cải tiến | Sau cải tiến |
|---|---|---|
| Quy tắc ArchUnit đạt khi áp dụng bộ bảy quy tắc | 5/7 | 7/7 |
| Import ngoại lệ từ service vào repository | 2 | 0 |
| Chu trình giữa các package tầng chính được kiểm | 1 | 0 |
| Ba vai trò đã xác thực gọi đường dẫn thử ngoài mọi matcher | 200, mỗi yêu cầu vào controller một lần | 403, controller không được gọi |
| Khách chưa xác thực gọi cùng đường dẫn thử | 401, controller không được gọi | 401, controller không được gọi |
| Quyền của 18 thao tác hiện có | Chính sách nghiệp vụ ban đầu | Ma trận 72/72 trường hợp đạt |

Kiểm thử tích hợp xác nhận hợp đồng lỗi tài khoản và quyền sở hữu đơn hàng. Ở giai đoạn cải tiến lần đầu, nhóm đạt 275/275 ca hồi quy và 272/272 phép kiểm hộp đen qua HTTP trên Compose. Sau khi bổ sung khóa giỏ, phiên bản hoàn thiện đạt **281/281 ca hồi quy** và **16/16 phép kiểm nhanh Docker/API/OpenAPI**. Các tổng này thuộc những bộ kiểm và lần kiểm khác nhau.

[Kiểm chứng phụ thuộc](04-experiments/05-dependency-boundaries.md) · [Kiểm chứng phân quyền](04-experiments/06-authorization.md) · [Kết quả hồi quy và hồ sơ từng lần kiểm](04-experiments/07-regression.md)

## 6. Sự đánh đổi và hạn chế

- **Nhất quán và khả năng hoàn thành yêu cầu.** NOWAIT tránh tiếp tục ghi khi bản ghi cần thiết đang bị khóa, nhưng khách hàng có thể phải gửi lại checkout sau phản hồi 409. Bộ đếm MySQL `Queries` toàn pha ghi tăng khoảng một trên mỗi yêu cầu. Phép đo hiện tại chưa cô lập chi phí riêng của khóa giỏ hay `READ_COMMITTED` và chưa đo quá trình thử lại checkout.
- **Hiệu năng và phạm vi truy vấn.** Tải đơn theo hai bước giảm số lượt SQL, đồng thời cần thêm logic dựng lại trang. `JOIN FETCH` có thể tăng số hàng SQL khi mỗi đơn có nhiều mục. Tải đọc còn giới hạn ở trang đầu, một người dùng và cỡ trang 20. Tải ghi dùng món riêng cho từng khách hàng ảo và các pha đọc/ghi chạy tách biệt, nên kết quả chưa bao phủ tải hỗn hợp hoặc nhiều khách cùng đặt món phổ biến.
- **Bảo trì và phân quyền.** ArchUnit xác nhận cải thiện cấu trúc phụ thuộc, song chưa có phép đo công sức bảo trì. Service vẫn sử dụng DTO, entity và một số thành phần của Spring. Các mẫu wildcard giữ nguyên quyền kế thừa khi API được mở rộng, do đó quyền của endpoint mới cần được kiểm tra theo cấu hình thực tế.
- **Giới hạn bằng chứng.** Ba phiên mỗi cấu hình cho thấy mức độ dao động nhưng chưa đủ để ngoại suy thành năng lực tải cực đại hoặc kết luận loại bỏ mọi deadlock. Benchmark chính thức cùng món có 0/45 vi phạm ở cả trước và sau, nên lỗi quá bán được đánh giá riêng bằng thử nghiệm có chủ đích và kiểm thử giao dịch giao nhau. Bộ đếm MySQL theo toàn pha cũng chưa thể quy mọi chênh lệch độ trễ cho một thay đổi cụ thể.

Nhóm đã khảo sát thêm yêu cầu chỉ mục tìm kiếm và lọc (UC05). `EXPLAIN ANALYZE` xác nhận mẫu tìm kiếm `LOWER()` với wildcard đầu chuỗi gây quét dữ liệu, nhưng ở quy mô 5.000 món, thời gian lọc trong DB khoảng 4,29–4,32 ms. Chưa có tải thực tế hoặc dữ liệu quy mô lớn hơn chứng minh phần này là nút thắt đáng kể. Vì vậy, nhóm ưu tiên xử lý N+1 và hoãn thay đổi chỉ mục. [Khảo sát và căn cứ lựa chọn phạm vi](03-architecture/03-system-assessment.md).

## 7. Kết luận

Phase 2 đạt mục tiêu cải tiến bốn thuộc tính chất lượng trong phạm vi đã đánh giá. Các phép kiểm cho thấy việc khóa trong transaction bảo toàn dữ liệu trước tranh chấp, truy vấn hai bước giảm độ trễ danh sách đơn, quy tắc ArchUnit kiểm soát được chiều phụ thuộc và chính sách từ chối mặc định chặn yêu cầu nằm ngoài các mẫu phân quyền. Kiểm thử hồi quy xác nhận các hành vi nghiệp vụ được kiểm vẫn đáp ứng hợp đồng API.

Việc đồng bộ giỏ hàng và xử lý gap lock là hai điều chỉnh thiết kế xuất phát từ kết quả thực nghiệm. Chi phí ghi tăng và khả năng hoàn thành checkout dưới tranh chấp giảm là những đánh đổi cần tiếp tục theo dõi. Hướng đánh giá tiếp theo là mở rộng tải hỗn hợp, tải tranh chấp tồn kho và số phiên đo để kiểm chứng hành vi khi quy mô tăng. [Kết luận chi tiết](05-conclusion.md).

## Tài liệu tham khảo và bằng chứng

- [Đề bài](../2026.md) và [đặc tả ca sử dụng Phase 1](../phase1-archive/Project%20KTPM.md).
- [Chỉ mục bằng chứng](evidence/index.md) và [nguồn gốc mã nguồn, JAR và phép đo](evidence/provenance.md).
- [Chỉ mục lưu trữ](archive/README.md) dẫn đến bản khảo sát, quyết định gốc và hồ sơ nghiệm thu theo thời điểm.
