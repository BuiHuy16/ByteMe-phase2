# Đánh giá trước và sau cải tiến

## Các nhóm được so sánh

Ba nhóm Intel được tổng hợp **riêng**: hệ thống ban đầu, phiên bản cải tiến lần đầu và phiên bản cải tiến cuối cùng. Mỗi nhóm có ba lần chạy hợp lệ, dùng cùng mã nguồn và JAR trong nhóm; công cụ đối chiếu kiểm tra phần cứng, bộ công cụ, cấu hình, tải và dữ liệu giữa các nhóm. Hai phiên AMD của hệ thống ban đầu, một lần chạy AMD sau cải tiến, các phép smoke test và ZIP lỗi khởi động MySQL không vào mẫu. [Bảng từng lần](10-run-results.md) ghi lý do phân loại; [dữ liệu tổng hợp JSON](../evidence/G6-CA/AGGREGATION_EVALUATION.json) giữ mã phiên, mã băm và các chỉ số đo.

Mỗi ô độ trễ ghi **trung vị [nhỏ nhất–lớn nhất] của ba phân vị tính riêng theo phiên**, đơn vị ms. Khoảng này mô tả độ dao động quan sát được. Tốc độ yêu cầu (RPS) là trung vị theo từng thao tác. Tải đọc dùng tốc độ cố định, vì vậy phép đo chưa xác định thông lượng cực đại.

| Quan sát | Hệ thống ban đầu | Phiên bản cải tiến lần đầu | Phiên bản cải tiến cuối cùng |
|---|---:|---:|---:|
| Danh sách đơn p95 | 27,032 [25,028–28,398] | 20,482 [20,004–21,019] | 18,973 [18,431–24,264] |
| Danh sách đơn p99 | 33,971 [32,126–35,182] | 25,949 [25,608–31,325] | 25,563 [25,277–32,882] |
| Checkout p95 | 47,810 [41,996–51,516] | 50,716 [50,297–68,685] | 49,025 [41,533–51,301] |
| Checkout p99 | 69,858 [60,579–73,407] | 75,608 [71,740–99,404] | 74,411 [59,967–75,163] |
| Checkout RPS | 95,677 [86,658–114,842] | 88,569 [66,75–98,61] | 96,156 [83,61–119,352] |
| `cart_add` HTTP 409 theo từng run | 10 / 15 / 4 | 8 / 5 / 11 | 0 / 0 / 0 |
| Admin/checkout: vi phạm raw trên 45 vòng | 37/45 | 0/45 | 0/45 |
| Hai checkout cùng món: vi phạm raw trên 45 vòng | 0/45 | 0/45 | 0/45 |
| Hai checkout cùng giỏ: vi phạm dữ liệu / vòng 5xx | 0/45; 1/45 | 0/45; 0/45 | 0/45; 0/45 |
| MySQL `Queries`/request đọc, median | 11,260 | 6,508 | 6,508 |
| MySQL `Queries`/request ghi, median | 8,500 | 8,500 | 9,500 |

[Nguồn tổng hợp ba nhóm](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) ghi các thao tác đọc/ghi khác, CPU/RSS, thời gian chờ khóa hàng và dữ liệu không thu được. [Biểu đồ](charts/README.md) thể hiện giá trị từng lần chạy, đường ngưỡng và trung vị; không nối các nhóm thành một chuỗi thời gian.

## So sánh hệ thống ban đầu với hệ thống hoàn thiện

Trên cùng giao thức và nhóm máy Intel, trung vị p95 của danh sách đơn giảm từ 27,032 xuống 18,973 ms (**29,81%**), p99 từ 33,971 xuống 25,563 ms (**24,75%**). Thanh toán p95 tăng từ 47,810 lên 49,025 ms (**2,54%**), p99 từ 69,858 lên 74,411 ms (**6,52%**), còn trung vị tốc độ thanh toán từ 95,677 lên 96,156 yêu cầu/giây. Kịch bản quản trị viên cập nhật tồn kho đồng thời với thanh toán có 37/45 vòng vi phạm ở hệ thống ban đầu và 0/45 ở phiên bản cải tiến cuối cùng. Khi thêm giỏ, hệ thống ban đầu có **29/53.546** phản hồi HTTP 409 (**0,0542%**), phiên bản cải tiến cuối cùng có **0/53.862** (**0%**); phiên bản cải tiến lần đầu có **24/45.752** (**0,0525%**) và được giữ riêng. Đây là kết quả quan sát từ ba phiên mỗi cấu hình, chưa bảo đảm cho mọi tải.

![Danh sách đơn p95](charts/order-list-p95.svg)
![Danh sách đơn p99](charts/order-list-p99.svg)
![Checkout p95](charts/checkout-p95.svg)
![Checkout p99](charts/checkout-p99.svg)
![Tốc độ danh sách đơn](charts/order-list-throughput.svg)
![Tốc độ checkout](charts/checkout-throughput.svg)
![Phản hồi 409 khi thêm giỏ](charts/cart-add-409.svg)
![Queries trên mỗi request đọc](charts/queries-per-request-read.svg)
![Queries trên mỗi request ghi](charts/queries-per-request-write.svg)

Các cột độ trễ và tốc độ là **trung vị của ba giá trị theo phiên**. Hình độ trễ có thêm ba điểm ứng với từng phiên; hình thanh toán có đường ngưỡng p95/p99 **52,591/76,844 ms**. Hình 409 dùng **tổng số lần**; số yêu cầu tương ứng nằm trong bảng trên và JSON nguồn. Queries/request là bộ đếm MySQL cho toàn bộ tải thử nghiệm, không phải số SELECT riêng của danh sách đơn. Nguồn và đơn vị được ghi trong [chỉ mục biểu đồ](charts/README.md).

## Tác động và đánh đổi

**Truy xuất đơn.** Phiên bản cải tiến lần đầu giảm p95/p99 24,23%/23,62% so với hệ thống ban đầu và có mã nguồn, JAR riêng. Lần chạy đầu của phiên bản cải tiến cuối cùng chậm hơn hai lần còn lại; vì vậy bảng giữ cả khoảng dao động bên cạnh trung vị. [Phép ghi SQL và kiểm truy vấn](04-sql-performance.md) giải thích cơ chế, song không dùng chung một bộ đếm trước/sau.

**Ghi và tranh chấp.** Trung vị độ trễ thanh toán của cả hai phiên bản cải tiến đều dưới ngưỡng p95/p99 **52,591/76,844 ms**. Lần chạy Intel thứ ba của phiên bản cải tiến lần đầu vượt cả hai ngưỡng khi xét riêng, nhưng vẫn hợp lệ và được giữ trong mẫu. Phiên bản cải tiến cuối cùng có `Queries/request` ghi cao hơn khoảng một; trung vị p99 của `cart_add` là 65,25 ms, so với 61,35 ms ở hệ thống ban đầu. Bảng dưới đây đối chiếu các chỉ số tài nguyên trong pha tải ghi.

| Chỉ số của pha tải ghi | Hệ thống ban đầu | Phiên bản cải tiến cuối cùng |
|---|---:|---:|
| Lượt chờ khóa hàng, tổng phát sinh trong pha | 1.397 | 102 |
| Thời gian chờ khóa hàng, tổng phát sinh trong pha (ms) | 11.275 | 98 |
| CPU trung bình của backend trong pha (%) | 163,7 | 169,0 |
| RSS tối đa của backend trong pha (MiB) | 784,9 | 807,1 |

Mỗi cột số liệu là trung vị của ba giá trị theo phiên. Hai chỉ số chờ khóa lấy chênh lệch bộ đếm toàn MySQL trong pha ghi, chưa chuẩn hóa theo yêu cầu hay API. CPU của tiến trình có thể vượt 100% khi dùng nhiều lõi. RSS là dung lượng bộ nhớ vật lý tiến trình đang dùng. [Báo cáo tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) có khoảng dao động và số liệu riêng cho MySQL và bộ sinh tải.

Bản cuối ghi nhận tổng thời gian chờ khóa hàng thấp hơn, trong khi số truy vấn mỗi yêu cầu, p95/p99 thanh toán, CPU trung bình và RSS tối đa của backend đều cao hơn ở trung vị quan sát. Chờ khóa chỉ là một phần thời gian đáp ứng. Pha ghi giữ số người dùng ảo và các phiên có số yêu cầu khác nhau, nên tổng chờ khóa cũng chịu ảnh hưởng của lượng công việc. Phép chẩn đoán giải thích cơ chế khóa trong từng kịch bản. Phép đo tải chưa tách được chi phí của từng thay đổi để quy chênh lệch cho riêng việc khóa giỏ hay dùng `READ_COMMITTED`.

**Tính đúng đắn.** Trong kịch bản quản trị viên cập nhật tồn kho đồng thời với checkout, cả hai thao tác thành công nhưng sai dữ liệu giảm từ 37/45 xuống 0/45 vòng. Ở phiên bản cuối, 3/45 vòng có cả hai thao tác thành công và đúng dữ liệu, còn 42/45 vòng (93,33%) checkout bị từ chối hợp lệ bằng `409 CONCURRENT_UPDATE` trong khi quản trị viên cập nhật thành công. Khóa NOWAIT bảo toàn dữ liệu với chi phí một số thao tác phải thực hiện lại khi tranh chấp. Tỷ lệ này chỉ thuộc kịch bản C4 có chủ đích gây tranh chấp. [Bảng phân loại và biểu đồ C4](03-concurrency.md#phân-loại-kết-quả-quản-trị-viên-cập-nhật-tồn-kho-đồng-thời-với-checkout-c4) trình bày đầy đủ ba nhóm kết quả.

Kịch bản hai checkout cùng món đã là 0/45 ở bản đầu theo giao thức chính thức, nên không lấy 6/15 ở phép chẩn đoán khác giao thức làm mẫu trước cho phép tính cải thiện. Phép kiểm có điểm đồng bộ tại ranh giới khóa cung cấp bằng chứng riêng về giao dịch giao nhau và lỗi sửa giỏ. [Phân tích cạnh tranh](03-concurrency.md) ghi phạm vi này.

**Bảo trì và phân quyền.** Khi áp dụng cùng bảy quy tắc ArchUnit lên mã trước và sau sửa ranh giới, số quy tắc đạt tăng từ 5 lên 7, hai import ngược từ repository vào service và một chu trình giữa các package được loại bỏ. Với phân quyền, ba vai trò đã xác thực từng nhận 200 tại đường dẫn thử nằm ngoài mọi quy tắc, sau cải tiến nhận 403 và controller không được gọi. Các đường dẫn khớp mẫu wildcard vẫn kế thừa quyền hiện có. Kết quả xác nhận thay đổi cấu trúc và chính sách trong phạm vi đã kiểm, chưa định lượng năng suất bảo trì hay mức độ an toàn toàn diện. [Ranh giới phụ thuộc](05-dependency-boundaries.md), [phân quyền](06-authorization.md).

## Giới hạn kết luận

Cỡ mẫu ba phiên, biến động tải ghi, dữ liệu I/O tiến trình không khả dụng, digest chưa gán đầy đủ theo API và điểm đồng bộ phía khách chưa chứng minh giao dịch giao nhau tại DB đều giới hạn khả năng ngoại suy. Tải đọc chỉ liệt kê trang đầu của một khách hàng, tải ghi dùng món riêng cho từng người dùng ảo và các pha đọc/ghi tách biệt. Kết quả mô tả hành vi dưới cấu hình tải này, chưa đánh giá tải hỗn hợp, tranh chấp nhiều khách cùng đặt món phổ biến hoặc thông lượng cực đại. [Phương pháp thực nghiệm](02-methodology.md) mô tả các điều kiện và giới hạn của workload.
