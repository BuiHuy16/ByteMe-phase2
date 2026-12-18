# Kiểm chứng ranh giới phụ thuộc

Mục tiêu là chặn chiều phụ thuộc sai và giữ nguyên phản hồi xác thực. Trong mã ban đầu, lớp truy cập tài khoản nhập `AccountPersistenceException` và `DuplicateAccountException` từ package `service`, tạo một chu trình phụ thuộc. [Quyết định kiến trúc](../architecture-decisions.md) giới hạn sửa đổi ở ngoại lệ tầng repository, cách chuyển lỗi tại `RegisterService`/`LoginService` và các quy tắc ArchUnit.

## So sánh trước và sau khi sửa chiều phụ thuộc

Hai quy tắc kiểm phụ thuộc ngược và chu trình được bổ sung trước khi sửa mã nghiệp vụ. [Báo cáo XML trước cải tiến](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/Evidence/hardening-20261201T061747Z/PF21-C01-surefire/TEST-org.example.ArchitectureTest.xml) ghi nhận 7 phép kiểm, trong đó 2 thất bại đúng tại các quy tắc mới. [Báo cáo ArchUnit sau cải tiến](../evidence/records/g5-20261206T082051Z-6df3d9/reports/surefire-reports/org.example.ArchitectureTest.txt) ghi 7 phép kiểm đạt, 0 thất bại, lỗi hoặc bỏ qua.

| Quan sát | Trước khi sửa | Sau khi sửa |
|---|---:|---:|
| Số quy tắc ArchUnit đạt (bộ bảy quy tắc) | 5/7 | 7/7 |
| Import từ repository tới các kiểu ngoại lệ của service | 2 | 0 |
| Lời gọi constructor ngoại lệ service từ repository được ArchUnit phát hiện | 4 | 0 |
| Chu trình phụ thuộc giữa các package tầng chính | 1 | 0 |

Bốn lời gọi constructor nằm ở ba phương thức `createCustomer`, `existsByEmailOrPhone` và `findCredentialByEmail` của [adapter trước cải tiến](https://github.com/BuiHuy16/ByteMe-phase2/blob/be286edba09372261d483f0dbe585d920d976a0a/src/main/java/org/example/repository/MySqlAccountRepository.java). Hai kiểu ngoại lệ được import và chu trình `service ↔ repository` giải thích cụ thể hai quy tắc thất bại. Sau cải tiến, [adapter hiện tại](../../../src/main/java/org/example/repository/MySqlAccountRepository.java) phát sinh ngoại lệ của tầng dữ liệu, service tiếp nhận và chuyển đổi lỗi.

## Kiểm thử hành vi sau cải tiến

| Điều kiện | Bằng chứng sau thay đổi | Cách đọc |
|---|---|---|
| Repository không phụ thuộc service, không có chu trình giữa các tầng chính | [ArchitectureTest](../../../src/test/java/org/example/ArchitectureTest.java) và [hồ sơ kiểm tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md) | 0 phụ thuộc repository → service và 0 chu trình giữa các package được kiểm. |
| Ràng buộc duy nhất của MySQL khi ghi đồng thời | [MySqlAccountRepository](../../../src/main/java/org/example/repository/MySqlAccountRepository.java), [RegisterService](../../../src/main/java/org/example/service/RegisterService.java), [test repository](../../../src/test/java/org/example/repository/MySqlAccountRepositoryTest.java) | Trong ca ghi đồng thời trùng thông tin tài khoản, chỉ một lần ghi thành công. Kiểm thử yêu cầu lỗi của lần ghi còn lại giữ nguyên nguyên nhân vi phạm ràng buộc duy nhất MySQL 1062. |
| Ánh xạ ngoại lệ ở tầng nghiệp vụ | [AuthServiceExceptionMappingTest](../../../src/test/java/org/example/service/AuthServiceExceptionMappingTest.java) | Kiểm thử mô phỏng lỗi repository. Service chuyển lỗi trùng thành `DuplicateAccountException` và lỗi lưu trữ khác khi đăng ký hoặc đăng nhập thành `AccountPersistenceException`. |
| Phản hồi HTTP | [AuthIntegrationTest](../../../src/test/java/org/example/AuthIntegrationTest.java), [AuthErrors](../../../src/main/java/org/example/controller/AuthErrors.java) | Đăng ký trùng email hoặc số điện thoại trả `409 ACCOUNT_CONFLICT`. Ca tích hợp kiểm cả mã lỗi và nội dung phản hồi để xác nhận phản hồi không lộ SQL hay tên ràng buộc. |

[Ma trận tiêu chí](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/G6/03_ADR_ACCEPTANCE_MATRIX.md) ghi kết quả từng rule. Việc đổi chiều phụ thuộc và chuyển lỗi tại service có thể kiểm tự động. Không có phép đo để gán tỷ lệ phần trăm cải thiện bảo trì; DTO/entity chung, Spring/JPA và các liên kết ngoài hai rule vẫn tồn tại.
