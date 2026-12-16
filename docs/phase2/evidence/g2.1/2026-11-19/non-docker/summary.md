# Lượt chạy A chính thức — kiểm thử không dùng Docker

Lệnh:

```powershell
.\mvnw.cmd test "-Dtest=!*IntegrationTest,!DatabaseDesignTests"
```

- Mã thoát: `0`
- Maven/Surefire: Maven `3.9.11`; Surefire `3.5.6`; Nhà cung cấp nền tảng JUnit được tự động phát hiện
- Đã thực hiện: 58
- Đạt: 58
- Lỗi: 0
- Lỗi: 0
- Đã bỏ qua: 0
- Tổng thời lượng Maven: 14.020 giây
- Tổng thời lượng bộ Surefire: 7.339 giây

| Suite | Kiểm tra | Thất bại | Lỗi | Đã bỏ qua | Giây |
|---|---:|---:|---:|---:|---:|
| `AdaptersTest` | 2 | 0 | 0 | 0 | 0.615 |
| `ArchitectureTest` | 5 | 0 | 0 | 0 | 1.458 |
| `AuthWebAndServiceTest` | 8 | 0 | 0 | 0 | 3.426 |
| `FoodCartSecurityTest` | 9 | 0 | 0 | 0 | 0.949 |
| `FoodServiceTest` | 11 | 0 | 0 | 0 | 0.149 |
| `LoginIpFilterTest` | 1 | 0 | 0 | 0 | 0.006 |
| `OrderServiceTest` | 10 | 0 | 0 | 0 | 0.106 |
| `OrderWebTest` | 10 | 0 | 0 | 0 | 0.619 |
| `RateLimiterTest` | 2 | 0 | 0 | 0 | 0.011 |

Cảnh báo được quan sát nhưng không thất bại:

- Cảnh báo tác nhân động Mockito/Byte Buddy trên Java 21.
- Surefire cảnh báo đường dẫn lớp tuyệt đối/gốc khác nhau trong luồng kết xuất.

Không có lỗi kiểm tra hoặc lỗi yêu cầu phân loại nguyên nhân gốc rễ.

