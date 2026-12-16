# Tóm tắt kiểm tra tích hợp và cơ sở dữ liệu

- Lệnh: `.\mvnw.cmd test "-Dtest=AuthIntegrationTest,OrderIntegrationTest,DatabaseDesignTests"`
- Đã bắt đầu: `2026-11-19T10:53:34.5804318+07:00`
- Đã hoàn thành: `2026-11-19T10:57:12.7646419+07:00`
- Tổng số Maven: `03:36 min` (lần chạy đầu tiên bao gồm kéo hình ảnh Ryuk và MySQL)
- Mã thoát: `0`
- Kết quả: **32 đã thực thi, 32 đã đạt, 0 không thành công, lỗi 0, 0 bị bỏ qua**
- Tổng thời gian của bộ Surefire XML: `212.588 s`

| Suite | Kiểm tra | Đạt | Thất bại | Lỗi | Đã bỏ qua | XML giây |
|---|---:|---:|---:|---:|---:|---:|
| `AuthIntegrationTest` | 8 | 8 | 0 | 0 | 0 | 154.026 |
| `DatabaseDesignTests` | 10 | 10 | 0 | 0 | 0 | 23.936 |
| `OrderIntegrationTest` | 14 | 14 | 0 | 0 | 0 | 34.626 |
| **Tổng cộng** | **32** | **32** | **0** | **0** | **0** | **212.588** |

Mỗi suite dùng container `mysql:8.4` riêng; runtime report là MySQL 8.4.13. Không dùng Compose database/volume. Không rerun và không sửa source/test/config.

