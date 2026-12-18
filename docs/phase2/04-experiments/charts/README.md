# Biểu đồ thực nghiệm

`render.py` đọc [JSON tổng hợp](../../evidence/G6-CA/AGGREGATION_EVALUATION.json) và tạo `chart-data.json` cùng các SVG. Hình SELECT dùng [JSON chẩn đoán ban đầu](../../evidence/g2.3/2026-11-19/query/q1-order-listing.json). Hình phân loại C4 đọc trực tiếp `w3/result.json` trong chín ZIP Intel được liệt kê trong bản tổng hợp, đối chiếu HTTP và dữ liệu cuối vòng. Script chỉ dựng hình từ kết quả đã lưu. Mỗi nhóm benchmark gồm ba phiên Intel hợp lệ, phiên bản cải tiến lần đầu được giữ riêng.

Nhãn **Ban đầu**, **Trung gian** và **Hoàn thiện** lần lượt chỉ hệ thống ban đầu, phiên bản cải tiến lần đầu và phiên bản cải tiến cuối cùng trong bảng so sánh.

| Hình | Đơn vị và phép tổng hợp | Giới hạn |
|---|---|---|
| [Danh sách đơn p95](order-list-p95.svg), [p99](order-list-p99.svg) | ms; trung vị của ba percentile theo phiên | Workload đọc khóa tốc độ khoảng 5 request/giây; không đo tải cực đại. |
| [Thanh toán p95](checkout-p95.svg), [p99](checkout-p99.svg) | ms; cột là trung vị, mỗi nhóm có ba điểm theo phiên và đường ngưỡng 52,591/76,844 ms | Xem [kết quả từng phiên](../10-run-results.md) để thấy phiên chậm của phiên bản cải tiến lần đầu. |
| [Tốc độ danh sách đơn](order-list-throughput.svg), [thanh toán](checkout-throughput.svg) | request/giây; trung vị ba phiên | Workload đọc khóa tốc độ, workload ghi không khóa; không suy quan hệ nhân quả chỉ từ cột này. |
| [Vi phạm đồng thời](concurrency-violations.svg) | vòng vi phạm trên 45 vòng/nhóm | Chỉ kịch bản quản trị viên và thanh toán cùng giao thức chính thức. |
| [Phân loại kết quả C4](c4-outcomes.svg) | số vòng thuộc từng nhóm kết quả, tổng 45 vòng/cấu hình | Gồm cả checkout bị từ chối hợp lệ trong kịch bản tranh chấp chủ đích. [Phân tích](../03-concurrency.md#phân-loại-kết-quả-quản-trị-viên-cập-nhật-tồn-kho-đồng-thời-với-checkout-c4) giải thích sự đánh đổi và giới hạn của tỷ lệ từ chối. |
| [HTTP 409 khi thêm giỏ](cart-add-409.svg) | tổng số phản hồi trong ba phiên | Số request giữa các nhóm khác nhau; xem mẫu số trong JSON nguồn. |
| [Queries/request đọc](queries-per-request-read.svg), [ghi](queries-per-request-write.svg) | MySQL status counter / request; trung vị ba phiên | Counter toàn workload, không phải SELECT của riêng endpoint. |
| [SELECT danh sách đơn](sql-query-count.svg) | captured SELECT theo cỡ trang trong diagnostic trước cải tiến | Có một SELECT kiểm tra phiên bản kết nối mỗi request. Không so trực tiếp với test sau cải tiến khác fixture/instrumentation. |

`chart-data.json` lưu giá trị đã đưa vào từng hình cùng đường dẫn evidence. Các cột là mô tả dữ liệu quan sát, không thể hiện khoảng tin cậy.
