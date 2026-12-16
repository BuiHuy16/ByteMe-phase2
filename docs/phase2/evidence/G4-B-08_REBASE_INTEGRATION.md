# Bằng chứng tích hợp và rebase G4-B-08

- **Đã thực thi:** 02/12/2026 (UTC+07)
- **Nhánh:** `feature/g4-b-two-step-fetching`
- **Phạm vi:** Chỉ tích hợp ADR-001 + ADR-002; không có thay đổi triển khai G4-C/G4-D

## Xuất xứ và rebase

- `origin/main` nâng cao từ `b10fbe6` lên PR #6 merge commit `c63ece37afc96606c3d6fd536b6aee68b424eeec`.
- PR #6 được sáp nhập từ head `f81378c88a985f8fa85bb874228a2a6a6bc7c774` tại `2026-12-01T16:54:48Z` (`23:54:48` UTC+07). Cả hai lần kiểm tra CI được ghi lại đều kết luận là `SUCCESS`.
- GitHub trả về `reviews=[]`. Việc xem xét chéo G4-A đã được thực hiện trước khi hợp nhất ở head `f81378c` và chưa được gửi tới GitHub. Kết luận `REQUEST CHANGES` của nó liên quan đến quy trình làm việc Git nội bộ, phạm vi tài liệu và đóng gói bằng chứng; quá trình đánh giá kỹ thuật không tìm thấy khiếm khuyết rõ ràng nào về tính đúng đắn trong quá trình triển khai G4-A.
- `main` cục bộ đã được chuyển tiếp nhanh tới `c63ece3`. Nhánh B được chuyển đổi từ head cũ `3b984e1` thành `ce68896154d41a3961c68760232c3b26612623d9`.
- Rebase áp dụng tất cả bảy commit B mà không có xung đột nội dung. `git range-diff` báo cáo sáu patch giống hệt nhau và một delta chỉ theo ngữ cảnh được mong đợi trong `OrderServiceTest`: Thiết lập `findByIdForUpdate` của A vẫn bên cạnh các thay đổi kiểm tra danh sách của B.
- `git merge-base --is-ancestor origin/main HEAD` đã qua. Delta sau rebase chỉ chứa mã/kiểm tra G4-B hiện có và tài liệu theo dõi/điều phối của nó; không có tệp triển khai G4-C/G4-D nào được thêm hoặc sửa đổi.
- Ban đầu, Windows từ chối các đường dẫn bằng chứng được lồng sâu của PR #6. Việc kích hoạt `core.longpaths=true` cục bộ trong kho lưu trữ cho phép chuyển tiếp nhanh; điều này không thay đổi mã ứng dụng hoặc phạm vi ADR.

## Quyết định ngoại lệ quy trình cho PR #6

Trên 02/12/2026, nhóm dự án đã chấp nhận ngoại lệ Quy trình làm việc Git nội bộ một lần cho PR #6:

- Các phát hiện về quy trình làm việc, phạm vi tài liệu và việc đóng gói bằng chứng được ghi lại nhưng không phải là yếu tố chặn đối với PR #6 đã được hợp nhất.
- Kết quả rà soát kỹ thuật được ghi nhận là không tìm thấy vấn đề rõ ràng về tính đúng đắn; nó không được thể hiện dưới dạng phê duyệt GitHub.
- `reviews=[]` vẫn là trạng thái đánh giá GitHub có thẩm quyền. Không có sự phê duyệt, hành động đánh giá hoặc sự kiện GitHub nào được tạo ra bởi bản ghi quyết định này.
- Merge commit `c63ece3`, PR CI thành công và kết quả tích hợp A+B bên dưới là cơ sở quyết định để đóng phần phụ thuộc tích hợp G4-A-09, G4-B-07 và G4-B-08. Ngoại lệ chỉ áp dụng cho PR #6; nó không từ bỏ các yêu cầu đánh giá/CI đối với G4-B-09.

## Cổng tích hợp mục tiêu A+B

Lệnh:

```text
mvn --batch-mode --no-transfer-progress "-Dtest=ArchitectureTest,RepositoryNowaitIntegrationTest,OrderConcurrencyIntegrationTest,FoodBatchStockTest,OrderMutationBatchTest,FoodServiceTest,OrderServiceTest,OrderIntegrationTest,OrderWebTest,OrderQueryCountIntegrationTest" test
```

Kết quả: `BUILD SUCCESS`; **135 kiểm thử**, 0 thất bại, 0 lỗi, 0 bị bỏ qua.

| Bằng chứng | Kết quả |
|---|---|
| ADR-001 bao phủ kiểm thử đồng thời/khôi phục/bế tắc | `OrderConcurrencyIntegrationTest` 61/61; `FoodBatchStockTest` 6/6; `OrderMutationBatchTest` 3/3 |
| MySQL không chờ đợi và HTTP 409 | `RepositoryNowaitIntegrationTest` 4/4; Giỏ hàng/Món ăn/Đơn hàng được tạo ra `409 CONCURRENT_UPDATE` |
| Hành vi API và giao dịch hiện tại | `OrderIntegrationTest` 14/14; `OrderWebTest` 10/10; `OrderServiceTest` 13/13; `FoodServiceTest` 11/11 |
| Hợp đồng truy vấn/phân trang ADR-002 | `OrderQueryCountIntegrationTest` 8/8 |
| Ranh giới kiến ​​trúc | `ArchitectureTest` 5/5 |

Bộ ứng dụng đồng thời bao gồm C1/C2/C4, khôi phục, đảo ngược thứ tự khóa đa món ăn và kiểm thử chuyển trạng thái đơn hàng đồng thời. Đây là cổng tích hợp xác định/tham số hóa, không phải là yêu cầu benchmark SAU chính thức.

Ngân sách truy vấn từ báo cáo Surefire cuối cùng:

| Kích thước trang | Ứng dụng SELECT | Câu lệnh được ghi nhận | Lần tải collection |
|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 |
| 5 | 3 | 3 | 0 |
| 20 | 3 | 3 | 0 |
| 50 | 3 | 3 | 0 |

## Xác minh đầy đủ

Lệnh: `mvn --batch-mode --no-transfer-progress verify`

Kết quả: `BUILD SUCCESS`; **175 kiểm thử**, 0 thất bại, 0 lỗi, 0 bị bỏ qua; `target/application.jar` được đóng gói lại được tạo ra. Testcontainers đã sử dụng MySQL `8.4.13`.

## Chấp nhận và bàn giao

- Đáp ứng sự chấp nhận kỹ thuật của G4-B-08 cục bộ: Các khóa và kiểm thử thao tác ghi được giữ nguyên, các lần hồi quy được nhắm mục tiêu/bị tác động A+B vượt qua, ngân sách truy vấn và ranh giới kiến ​​trúc đạt, đồng thời không có phạm vi G4-C/G4-D nào được đưa ra.
- Với cơ sở quyết định/ngoại lệ PR #6 đã ghi, G4-B-08 là `DONE` tại `ce68896154d41a3961c68760232c3b26612623d9`.
- Chuẩn bị G4-B-09 là `IN_PROGRESS`. Các điều kiện còn lại của nó không thay đổi: push nhánh sau rebase khi được ủy quyền rõ ràng, lấy CI trên đầu PR chính xác đó, nhận được phê duyệt thực tế của người đánh giá, giải quyết mọi phát hiện kỹ thuật mới, hợp nhất, sau đó ghi lại SHA hợp nhất. Không có lần push nào được thực hiện.
