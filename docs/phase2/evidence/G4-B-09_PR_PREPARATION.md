# Chuẩn bị pull request G4-B-09

## Tiêu đề đề xuất

`perf(data-access): implement ADR-002 two-step order fetching [G4-B-09]`

## Thân PR được đề xuất

### Tóm tắt

Triển khai ADR-002 cho các truy vấn danh sách đơn hàng bằng cách sử dụng tìm nạp hai bước:

1. Trang chỉ có phạm vi/sắp xếp ID đơn hàng theo `createdAt DESC, id DESC`.
2. Tìm nạp hàng loạt các Đơn hàng và mục đã chọn mà không cần phân trang tham gia tìm nạp bộ sưu tập.
3. Xác thực và khôi phục thứ tự trang ID, ánh xạ DTO và đếm trong giao dịch dịch vụ chỉ đọc hiện có.

Nhánh này đã được khởi động lại sau khi G4-A/PR #6 được sáp nhập vào `main` tại `c63ece3`. Đầu được cải tiến: `ce68896154d41a3961c68760232c3b26612623d9`.

### Kiến trúc và phạm vi

- Bảo tồn các phương thức khóa ADR-001, ranh giới giao dịch đột biến, thứ tự khóa và ngữ nghĩa HTTP `409 CONCURRENT_UPDATE`.
- Chỉ thay đổi đường dẫn dịch vụ/truy vấn danh sách đơn hàng do G4-B sở hữu và các thử nghiệm của nó, cùng với bằng chứng điều phối/theo dõi đã được liên kết với luồng công việc.
- Không triển khai hoặc sửa đổi hành vi của G4-C/G4-D.
- Không thêm các thay đổi về lược đồ/chỉ mục, điều chỉnh Hibernate toàn cầu, cấu hình kích thước lô, DTO chiếu hoặc thống kê sản xuất.

### Độ phân giải B-R01

B-R01 đã được giải quyết: Spring Cấu trúc phân trang dữ liệu vẫn còn bên trong `OrderRepository` thông qua trình bao bọc kho lưu trữ `findPageIds(..., page, size)`. `OrderService.list` chuyển các giá trị phân trang nguyên thủy và không nhập hoặc xây dựng `PageRequest`, duy trì ranh giới kho lưu trữ/dịch vụ đã được thống nhất cho ADR-002.

### Bằng chứng Rebase và tích hợp

- Cam kết tích hợp cơ sở: `c63ece37afc96606c3d6fd536b6aee68b424eeec` (hợp nhất PR #6/G4-A).
- Đầu G4-B được làm lại: `ce68896154d41a3961c68760232c3b26612623d9`.
- Rebase áp dụng tất cả bảy commit B mà không có xung đột nội dung.
- `git range-diff` bảo quản chính xác sáu patch; delta theo ngữ cảnh duy nhất giữ lại thiết lập kiểm tra `findByIdForUpdate` của A bên cạnh các thay đổi kiểm tra danh sách của B.
- Cổng tích hợp được nhắm mục tiêu A+B: **135/135 đạt**, 0 lỗi/lỗi/bỏ qua.
- Xác minh Maven đầy đủ: **175/175 đạt**, 0 lỗi/lỗi/bỏ qua; ứng dụng JAR được tạo ra.
- Ranh giới kiến trúc: `ArchitectureTest` **5/5 đạt**.
- MySQL không chờ đợi/Bằng chứng 409: `RepositoryNowaitIntegrationTest` **4/4 đạt**.
- Bộ đồng thời: `OrderConcurrencyIntegrationTest` **61/61 đạt**, bao gồm C1/C2/C4, khôi phục, đảo ngược thứ tự nhiều món ăn và phạm vi chuyển tiếp đồng thời.

### Bằng chứng chấp nhận ADR-002

| Kích thước trang | Ứng dụng SELECT | Câu lệnh được ghi nhận | Lần tải collection |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 |
| 5 | 3 | 3 | 0 |
| 20 | 3 | 3 | 0 |
| 50 | 3 | 3 | 0 |

`OrderQueryCountIntegrationTest` đạt 8/8 và xác nhận số lượng truy vấn không đổi, không có mục SELECT cho mỗi đơn hàng, phân trang xác định, phạm vi bộ lọc/quyền sở hữu, hành vi DTO không/nhiều mục và tổng số trang.

Bằng chứng chi tiết: [`docs/phase2/evidence/G4-B-08_REBASE_INTEGRATION.md`](G4-B-08_REBASE_INTEGRATION.md).

### Bản ghi hoàn thành — 02/12/2026

- Project owner xác nhận trực tiếp Hoàng đã review và approve PR #7. Xác nhận này được chấp nhận làm decision basis cho G4-B-09; không yêu cầu thêm GitHub review metadata.
- Hai check `CI / build` của PR #7 đều kết thúc với `SUCCESS`.
- PR #7 được `huyhoang021105` merge vào `main` lúc `2026-12-02T09:22:15Z` (`16:22:15` UTC+07).
- Hợp nhất SHA: `553e9fc35c6509f7980d8749931a00402bbc375b`.
- Query/pagination/API gates vẫn theo evidence G4-B-08: targeted 135/135, Maven verify 175/175, query count 8/8 với 3 SELECT cho page size 1/5/20/50.

G4-B-09 đáp ứng acceptance criteria và chuyển `DONE`.

### Không xác nhận quyền sở hữu rõ ràng

- Xác nhận trực tiếp của project owner là decision basis, không được mô tả thành GitHub review metadata.
- Các integration tests này không phải official AFTER benchmark claim.
