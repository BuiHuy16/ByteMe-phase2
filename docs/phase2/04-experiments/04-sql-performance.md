# Hiệu năng truy xuất SQL và danh sách đơn

## Định nghĩa hai bộ số SELECT

[JSON SQL trước cải tiến](../evidence/g2.3/2026-11-19/query/q1-order-listing.json) lưu các câu lệnh mà nhật ký truy vấn chung của MySQL ghi quanh một yêu cầu API. Ở mỗi cỡ trang, trình điều khiển kết nối phát sinh một câu SELECT `@@version_comment` bên cạnh các truy vấn lấy trang, đếm tổng số đơn và đọc `order_items`. Bảng phân biệt tổng SELECT ghi nhận và SELECT của ứng dụng trong cùng lần thu nhật ký.

| Số đơn trong trang | SELECT ghi trong nhật ký | `@@version_comment` | SELECT ứng dụng sau khi bỏ câu kiểm tra phiên bản | SELECT `order_items` |
|---:|---:|---:|---:|---:|
| 1 | 4 | 1 | 3 | 1 |
| 5 | 8 | 1 | 7 | 5 |
| 20 | 23 | 1 | 22 | 20 |
| 50 | 53 | 1 | 52 | 50 |

Các số **3/7/22/52** là phép đếm suy từ chính mảng `statements` trong JSON bằng cách bỏ query `select @@version_comment limit 1`; [báo cáo gốc](../evidence/g2.3/2026-11-19/query/summary.md) công bố **4/8/23/53 captured SELECT**. Chúng chứng minh N+1 vì số SELECT item tăng đúng theo số đơn, còn 2 SELECT nghiệp vụ cố định là page và count. Chúng không phải “trước cải tiến” được đo bằng harness sau.

[Test truy vấn sau cải tiến](../evidence/G5-04/result.json) chạy trên MySQL Testcontainers với fixture và SQL capture riêng, ghi **3 application SELECT và 3 captured statement** ở từng page size 1/5/20/50: ID page, bulk Order+items, count; không collection fetch riêng. Nó đồng thời kiểm owner/status/type, `createdAt DESC, id DESC`, total, các trang liền kề, đơn 0/nhiều item và DTO. Không tính phần trăm giảm 3/7/22/52→3/3/3/3 hoặc 4/8/23/53→3/3/3/3 vì instrumentation, fixture, source, môi trường và mục tiêu hai phép kiểm khác nhau. Kết luận chắc chắn là **mẫu N+1 trước được quan sát** và **giới hạn ba SELECT sau được test độc lập**.

![SELECT được ghi nhận ở các cỡ trang](charts/sql-query-count.svg)

Hình dùng captured SELECT của diagnostic trước cải tiến; bảng phía trên tách riêng câu lệnh kiểm tra phiên bản kết nối. Hình không đặt cạnh ba SELECT của test sau cải tiến như một so sánh cùng giao thức.

## Phép đo chính thức và đánh đổi

Trong benchmark chính thức cùng Intel/profile, trung vị độ trễ danh sách đơn p95/p99 lần lượt là **27,032/33,971 ms** trước thay đổi, **20,482/25,949 ms** ở phiên bản cải tiến lần đầu và **18,973/25,563 ms** sau bổ sung giỏ. So sánh hệ thống ban đầu với phiên bản cải tiến lần đầu theo cùng giao thức cho p95 giảm 24,23%, p99 giảm 23,62% với tốc độ khoảng 5 request/giây và 0 lỗi. [Bảng tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION_REPORT.md) có khoảng dao động từng nhóm; [đánh giá ban đầu](../evidence/G6-11/BEFORE_AFTER_EVALUATION.md) có ngưỡng và độ biến động.

MySQL digest trong benchmark trước cho thấy nhiều SELECT item riêng, còn giải pháp sau xuất hiện page-ID, bulk-fetch, count. Digest top-N và statement time/rows **không phải trace đầy đủ theo một endpoint**; join fetch có thể tăng row examined ở hai phiên. [Bản đánh giá tính đúng đắn và digest](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/G6/02_CORRECTNESS_EVALUATION.md) ghi hạn chế này. Vì tốc độ workload đọc được khóa, giảm độ trễ ở workload đọc hỗ trợ nhận định về hiệu quả truy xuất, nhưng không thể quy toàn bộ chênh lệch cho số query hoặc ngoại suy thành năng lực tải cực đại. Chi phí workload ghi có thể tăng sau khóa giỏ; xem [đánh giá trước/sau](11-before-after-evaluation.md).

## Phạm vi tối ưu chỉ mục

Yêu cầu nội bộ của UC05 về chỉ mục tìm kiếm/lọc đã được khảo sát qua `EXPLAIN ANALYZE`. Kế hoạch quét dữ liệu của tìm kiếm và chỉ mục của truy vấn lọc đơn cho thấy rủi ro khi quy mô tăng. Với dữ liệu thử hiện có, thời gian xử lý trong DB và workload chưa chứng minh nhu cầu bổ sung index. Nhóm chọn sửa mẫu N+1 đã quan sát và giữ schema hiện có. [Khảo sát hệ thống](../03-architecture/03-system-assessment.md#khảo-sát-hệ-thống-và-vấn-đề-ưu-tiên) trình bày số liệu và lý do hoãn tối ưu chỉ mục.
