# Yêu cầu và cơ sở đối chiếu

## Yêu cầu của đề bài Phase 2

Phase 2 kế thừa dịch vụ đặt món của Phase 1 và đánh giá các thuộc tính chất lượng của hệ thống. [Đề bài](../2026.md) yêu cầu khảo sát hệ thống, giải thích lựa chọn kiến trúc, hiện thực phương án phù hợp và đánh giá trước và sau trên cùng một cấu hình phần cứng. Báo cáo dùng các phiên Kaggle CPU tương thích để đối chiếu hiệu năng và bổ sung các phép kiểm có mục tiêu để xác nhận tính đúng đắn.

## Phạm vi hệ thống và cải tiến

ByteMe là backend REST/JSON cho một nhà hàng, hỗ trợ đặt món tại chỗ và giao hàng. Khách hàng quản lý giỏ và đặt món, nhân viên xử lý đơn, quản trị viên quản lý thực đơn và tồn kho. Phase 2 giữ nghiệp vụ và hợp đồng API của 18 ca sử dụng trong [đặc tả Phase 1](../phase1-archive/Project%20KTPM.md). Kiến trúc vẫn là một ứng dụng Spring Boot phân lớp với MySQL/InnoDB. Phạm vi không gồm quản lý nhiều nhà hàng, đặt bàn hoặc tích hợp cổng thanh toán.

| Thuộc tính chất lượng | Câu hỏi đánh giá | Bằng chứng cần đối chiếu |
|---|---|---|
| Tính nhất quán dữ liệu | Khi các thao tác ghi giao nhau, đơn, giỏ và tồn kho có phản ánh một thứ tự thực thi hợp lệ không? | Phản hồi HTTP và trạng thái cuối của cơ sở dữ liệu trong [phép kiểm đồng thời](04-experiments/03-concurrency.md). |
| Hiệu năng truy xuất | Có thể giới hạn số câu SELECT theo yêu cầu và giảm độ trễ danh sách đơn trên cùng tải, đồng thời giữ đúng phân trang, bộ lọc và quyền sở hữu không? | [Nhật ký SQL, kiểm thử truy vấn và kết quả đo tải](04-experiments/04-sql-performance.md). |
| Khả năng bảo trì | Có thể bỏ phụ thuộc ngược từ tầng dữ liệu sang tầng nghiệp vụ mà vẫn giữ hợp đồng lỗi đăng ký và đăng nhập không? | [Quy tắc ArchUnit và kết quả hồi quy](04-experiments/05-dependency-boundaries.md). |
| Phân quyền | Yêu cầu không khớp quy tắc phân quyền nào có bị chặn trước controller, đồng thời quyền của 18 thao tác hiện có vẫn được giữ không? | [Ma trận quyền và phép kiểm đường dẫn nằm ngoài các matcher](04-experiments/06-authorization.md). |

[Khảo sát hệ thống](03-architecture/03-system-assessment.md) giải thích căn cứ chọn bốn vấn đề, bao gồm lý do hoãn tối ưu chỉ mục tìm kiếm/lọc liên quan đến UC05 sau khi đã phân tích kế hoạch truy vấn. [Quyết định kiến trúc](architecture-decisions.md) ghi các ngưỡng kỹ thuật và đánh đổi dùng để đánh giá.

## Hệ thống ban đầu và cơ sở so sánh

Hệ thống ban đầu được đo từ commit ứng dụng `510f6415b6af535ceec77213f0b0c7d5082123f7`. Mốc đối chiếu chính thức gồm ba phiên Kaggle Intel hợp lệ. [Hồ sơ nguồn gốc](evidence/provenance.md) liên kết mã nguồn, SHA-256 của JAR và các tệp kết quả. [Phép đo tải Phase 1](../../kaggle/results/phase1-baseline/README.md) dùng tải khác và thiếu dữ liệu thô để tái tính một số chỉ số, nên chỉ dùng làm tư liệu tham khảo.

Phép so sánh giữ phần cứng tương thích, phiên bản công cụ, lược đồ, bộ dữ liệu, cấu hình và kịch bản tải theo [giao thức đo](04-experiments/02-methodology.md). Mỗi phiên dùng dữ liệu được đặt lại theo quy định của giao thức. Ba cấu hình ứng dụng được tổng hợp riêng. Báo cáo lấy trung vị và khoảng dao động của các chỉ số tính theo từng phiên. Phiên AMD, smoke test và các phép chẩn đoán khác giao thức có bằng chứng riêng.

Tải đọc bị giới hạn tốc độ và mỗi cấu hình có ba phiên hợp lệ. Các kết quả mô tả hành vi dưới tải đã kiểm, với [giới hạn ngoại suy](04-experiments/11-before-after-evaluation.md#giới-hạn-kết-luận) được ghi cùng số liệu.

[Bản khảo sát yêu cầu ban đầu](https://github.com/BuiHuy16/ByteMe-phase2/blob/174310518405a426555cc99d34724da5f235cbbb/docs/phase2/00_REQUIREMENTS_AND_BASELINE.md) ghi nguồn gốc của các yêu cầu và những hạn chế đã nhận diện ở phép đo Phase 1.
