# Kiểm chứng tính đúng đắn khi ghi đồng thời

## Các bất biến và cách quan sát

Một lần thanh toán thành công phải tạo đúng một đơn với bản chụp các món, làm trống giỏ và giảm tồn kho đúng số lượng; nếu yêu cầu bị từ chối, toàn bộ thay đổi liên quan phải được hoàn tác. Hai lần thanh toán cùng giỏ không được cùng tiêu thụ hàng. Việc quản trị viên gán tồn kho và thao tác thanh toán phải cho kết quả tương ứng với một thứ tự thực thi tuần tự. HTTP 409 do khóa NOWAIT là **phản hồi từ chối**, không phải một giao dịch đã ghi dữ liệu. [Quy tắc đối chiếu phản hồi với cơ sở dữ liệu cuối](../evidence/G6-03/C4_OUTCOME_EVALUATION_RULE.md) giải thích vì sao chỉ nhìn tồn kho có thể gắn nhãn sai một vòng quản trị viên bị hoàn tác.

**Ví dụ quản trị viên cập nhật tồn kho đồng thời với thanh toán (C4).** Tồn kho ban đầu là 10, khách mua 3 và quản trị viên gán tồn kho thành 20. Đối chiếu mã HTTP với trạng thái đơn, giỏ và tồn kho cuối.

| HTTP thanh toán / quản trị viên | Cách đọc trạng thái cuối |
|---|---|
| `201` / `200` | Một đơn số lượng 3 được ghi, giỏ rỗng. Tồn kho 17 nếu quản trị viên ghi trước, hoặc 20 nếu thanh toán ghi trước. Tồn kho 7 trong trường hợp này cho thấy cập nhật của quản trị viên bị mất. |
| `201` / `409 CONCURRENT_UPDATE` | Một đơn số lượng 3 được ghi, giỏ rỗng và tồn kho còn 7. Kết quả hợp lệ vì phép gán thành 20 đã bị từ chối. |
| `409 CONCURRENT_UPDATE` / `200` | Không có đơn mới, giỏ vẫn giữ số lượng 3 và tồn kho là 20. Kết quả hợp lệ vì giao dịch thanh toán không ghi dữ liệu. |

Nếu cả hai thất bại, phản hồi ngoài hợp đồng hoặc dữ liệu không khớp thao tác đã ghi, cần xem lại bằng chứng. Lỗi 5xx được ghi riêng. Vì vậy, **không có vi phạm dữ liệu** vẫn có thể đi cùng một yêu cầu bị từ chối hợp lệ. [Quy tắc phân loại C4](../evidence/G6-03/C4_OUTCOME_EVALUATION_RULE.md).

| Cấp bằng chứng | Hệ thống ban đầu | Phiên bản cải tiến lần đầu | Phiên bản cải tiến cuối cùng |
|---|---|---|---|
| Chẩn đoán hai lần thanh toán cùng món | 6/15 vòng quá bán ở [báo cáo chẩn đoán](../evidence/g2.3/2026-11-19/concurrency/summary.md) | [Phép kiểm 45 vòng có giao dịch giao nhau tại ranh giới khóa](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/G5/02_CONCURRENCY_VERIFICATION_PLAN.md) và [báo cáo tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md): 0 vi phạm | [Hồ sơ hồi quy bản cuối](../evidence/G5-CA/574910d8f1f11c6100c225fd4fa6961e831b81e2/TECHNICAL_REPORT.md) ghi `OrderConcurrencyIntegrationTest` đạt 61/61 lượt, gồm bộ kiểm cùng món. Kết quả hồi quy được đọc riêng với phép đo chính thức. |
| Benchmark chính thức: cùng món / cùng giỏ | 0/45 vi phạm dữ liệu cùng món; cùng giỏ 0/45 vi phạm dữ liệu, một vòng lỗi máy chủ | 0/45 mỗi bất biến, 0 lỗi máy chủ | 0/45 mỗi bất biến, 0 lỗi máy chủ; đồng bộ phía khách chưa chứng minh giao dịch giao nhau trong cơ sở dữ liệu. |
| Benchmark chính thức: quản trị viên / thanh toán | **37/45** vòng vi phạm (12/15, 12/15, 13/15) | **0/45** theo nhãn gốc và sau đối chiếu phản hồi với cơ sở dữ liệu cuối | **0/45** theo hai cách đọc tương ứng |
| Chẩn đoán sửa giỏ / thanh toán | Chưa có phép so tương đương | 12/12 vòng có hai phản hồi 2xx nhưng đơn dùng số lượng cũ, ghi nhận sau benchmark đầu | Không phát hiện mất cập nhật trong 12 vòng kiểm lại; phép kiểm khóa riêng có 225 vòng, không vi phạm bất biến hoặc lỗi 5xx. |

[Bản tổng hợp ba nhóm](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) và [báo cáo đánh giá lần đầu](../evidence/G6-11/BEFORE_AFTER_EVALUATION.md) là nguồn của số liệu chính thức. Mức giảm 37→0 được quan sát trên cùng giao thức. Không tính tỷ lệ giảm quá bán bằng cách ghép 6/15 vòng chẩn đoán với 0/45 vòng chính thức: đồng bộ ở phía khách không chứng minh hai giao dịch đã giao nhau trong cơ sở dữ liệu; nhóm ban đầu cũng đã có 0/45 ở kịch bản cùng món theo giao thức chính thức.

### Phân loại kết quả quản trị viên cập nhật tồn kho đồng thời với checkout (C4)

Đối chiếu từng cặp phản hồi HTTP với trạng thái đơn, số lượng đã đặt, giỏ và tồn kho cuối vòng trong `w3/result.json` của chín [ZIP benchmark Intel chính thức](10-run-results.md). Mỗi cấu hình có 45 vòng, chia đều cho ba phiên. Kết quả gồm ba nhóm dưới đây.

| Kết quả | Hệ thống ban đầu | Phiên bản cải tiến lần đầu | Phiên bản cải tiến cuối cùng |
|---|---:|---:|---:|
| Cả hai thao tác thành công, dữ liệu đúng | 8 | 3 | 3 |
| Cả hai thao tác thành công, dữ liệu sai | 37 | 0 | 0 |
| Checkout bị từ chối hợp lệ (`409 CONCURRENT_UPDATE`), quản trị viên thành công | 0 | 42 | 42 |
| **Tổng số vòng** | **45** | **45** | **45** |

![Phân loại 45 vòng C4 theo kết quả HTTP và trạng thái dữ liệu cuối](charts/c4-outcomes.svg)

Ở hệ thống ban đầu, cả hai yêu cầu đều thành công trong 45 vòng nhưng 37 vòng có tồn kho cuối bằng 7, cho thấy phép cập nhật của quản trị viên bị mất. Ở mỗi phiên bản cải tiến, ba vòng có cả hai yêu cầu thành công và tồn kho đúng. Trong 42/45 vòng còn lại (93,33%), checkout nhận `409 CONCURRENT_UPDATE`, giỏ vẫn còn món, đơn chưa được tạo và tồn kho bằng 20 theo phép cập nhật của quản trị viên.

Khóa NOWAIT bảo vệ tính nhất quán bằng cách hoàn tác checkout khi xảy ra tranh chấp. Đổi lại, khách hàng có thể phải gửi lại yêu cầu để hoàn tất đặt món. Ở mỗi cấu hình sau cải tiến, cả 45 vòng có trạng thái dữ liệu hợp lệ và không có lỗi máy chủ, trong đó ba vòng hoàn tất cả hai thao tác ngay lần đầu. Tỷ lệ từ chối 93,33% thuộc tình huống chủ động cho hai yêu cầu tranh chấp cùng một món, không đại diện cho tỷ lệ checkout bị từ chối trong tải thông thường. Dữ liệu theo từng phiên được ghi trong [JSON biểu đồ](charts/chart-data.json), dựa trên [quy tắc phân loại](../evidence/G6-03/C4_OUTCOME_EVALUATION_RULE.md).

## Tranh chấp khi sửa giỏ và gap lock

[Hồ sơ chẩn đoán giỏ hàng](../evidence/G4-CA/TECHNICAL_REVIEW.md) đặt điểm đồng bộ ngay trước khi khóa Cart hoặc User, xác nhận các giao dịch thực sự giao nhau tại vị trí tranh chấp. Năm tình huống × 45 vòng bao gồm thêm món vào giỏ đã có, tạo giỏ mới, xóa hoặc sửa giỏ đồng thời với thanh toán, và hai yêu cầu cùng tạo giỏ đầu tiên; 225/225 vòng đủ điều kiện, không có trạng thái cuối sai hoặc lỗi 5xx. Các cặp phản hồi trong hồ sơ 225 vòng có một thao tác nhận `409` do tranh chấp khóa. Phép kiểm xác nhận trạng thái cuối ứng với thao tác thực sự ghi dữ liệu. Hai smoke test trên mã ứng viên sau đó mỗi lần ghi một phản hồi `cart_add` 409 cùng lỗi MySQL 1213. Khi tái hiện trên MySQL local, [dấu vết InnoDB](../evidence/G4-CA/GAP_LOCK_INNODB_DEADLOCK_TRACE.txt) cho thấy hai lệnh thêm Cart của hai người dùng tranh chấp `supremum` trên chỉ mục duy nhất sau lệnh đọc có khóa ở `REPEATABLE_READ`. [Phép đối chứng](../evidence/G4-CA/TECHNICAL_REVIEW.md) với `READ_COMMITTED` không tạo chu trình chờ đó; 45 vòng với hai người dùng khác nhau cho 90/90 thao tác thêm giỏ trả 200, không ghi nhận deadlock. Phiên bản cải tiến cuối cùng chỉ đặt `READ_COMMITTED` cho `CartService.addToCart`.

Trong tình huống sửa số lượng giỏ đồng thời với thanh toán, mã trước bổ sung ghi **12/12 vòng mất cập nhật** dù cả hai phản hồi HTTP đều 2xx. Sau khi sửa, **không phát hiện mất cập nhật trong 12 vòng kiểm lại**. Đây là số vòng lặp của một kịch bản, không phải 12 ca kiểm thử độc lập. Phép kiểm 225 vòng và 45 vòng tạo giỏ đầu tiên là các thí nghiệm khác, có điểm đồng bộ tại ranh giới khóa. [Hồ sơ kỹ thuật](../evidence/G4-CA/TECHNICAL_REVIEW.md) ghi trạng thái cơ sở dữ liệu cuối.

![Vi phạm tồn kho trong benchmark chính thức](charts/concurrency-violations.svg)

## Chi phí và giới hạn

Ba lần chạy chính thức của phiên bản cải tiến lần đầu còn 8/5/11 phản hồi `cart_add` 409. Trung vị p95/p99 thanh toán tăng từ 47,810/69,858 lên 50,716/75,608 ms, vẫn dưới ngưỡng +10%; riêng phiên Intel thứ ba đạt 68,685/99,404 ms và vượt ngưỡng. Phiên bản cải tiến cuối cùng ghi 0/0/0 phản hồi `cart_add` 409 và không có lỗi MySQL 1213 trong ba lần chạy; trung vị p95/p99 thanh toán là 49,025/74,411 ms, dưới ngưỡng. Số `Queries/request` của tải ghi tăng khoảng 8,5→9,5. [Bảng hiệu năng](11-before-after-evaluation.md) giữ khoảng dao động và cả phiên chậm.

Chưa có đồ thị chờ khóa để xác định nguyên nhân deadlock ở phiên bản cải tiến lần đầu. Dấu vết gap lock thuộc ứng viên bổ sung khóa giỏ được kiểm sau đó. Các phép đo hiện có chưa tách được tác động của từng thay đổi lên độ trễ và thời gian chờ khóa. Số vòng hữu hạn và ba phiên benchmark không chứng minh ứng dụng hết deadlock trong mọi tải.
