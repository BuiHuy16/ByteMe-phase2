# Ranh giới phụ thuộc và lỗi tài khoản

Luồng lỗi sau khi tách tầng:

```text
MySQL unique violation → DuplicateAccountRecordException
                        → DuplicateAccountException → HTTP 409
MySQL persistence error → AccountRepositoryException
                        → AccountPersistenceException → phản hồi lỗi ổn định
```

Trong bản khảo sát, lớp truy cập tài khoản nhập ngoại lệ của tầng nghiệp vụ. Điều này tạo cạnh ngược repository → service và làm package có chu trình. Nó không nhất thiết đổi phản hồi API ngay lập tức, nhưng khiến thay đổi nghiệp vụ/adapter dễ lan qua ranh giới tầng. [So sánh phương án](../../architecture-decisions.md) ưu tiên sửa chiều phụ thuộc bằng type lỗi tối thiểu ở repository, thay vì tái cấu trúc toàn ứng dụng sang kiến trúc hexagonal.

`MySqlAccountRepository` bắt lỗi persistence và ném `AccountRepositoryException`; trường hợp vi phạm unique khi tạo tài khoản ném `DuplicateAccountRecordException`. `RegisterService` chuyển lỗi duplicate thành `DuplicateAccountException` và lỗi repository khác thành `AccountPersistenceException`; `LoginService` chỉ chuyển lỗi repository chung. Cause được giữ để chẩn đoán nội bộ, còn `AuthErrors` trả mã HTTP/hợp đồng JSON ổn định, không công khai thông điệp vendor. Đây là ranh giới chuyển lỗi có chủ đích, không phải phép catch mọi exception ở controller. [Source adapter](../../../../src/main/java/org/example/repository/MySqlAccountRepository.java), [service đăng ký](../../../../src/main/java/org/example/service/RegisterService.java) và [Thiết kế chuyển đổi ngoại lệ](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/phase2/implementation/G4-C_DEPENDENCY_BOUNDARIES.md) mô tả đầy đủ đường đi.

[ArchUnit](../../../../src/test/java/org/example/ArchitectureTest.java) khóa hai điều kiện: repository không phụ thuộc service và không có cycle ở các package tầng chính; các rule chiều phụ thuộc cũ vẫn tồn tại. [Đánh giá tính đúng đắn](../../04-experiments/05-dependency-boundaries.md) dẫn test và regression Auth. Lợi ích bảo trì ở đây là cấu trúc phụ thuộc dễ kiểm và lỗi có chủ sở hữu rõ, **không có số liệu** chứng minh giảm thời gian phát triển. Hệ thống vẫn dùng DTO/entity chung và Spring annotations; không tuyên bố đã tách hoàn toàn khỏi framework.
