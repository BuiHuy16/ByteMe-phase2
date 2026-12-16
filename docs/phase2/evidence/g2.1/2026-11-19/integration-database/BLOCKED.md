# Giải B chính thức — BLOCKED

Lệnh dự định:

```powershell
.\mvnw.cmd test "-Dtest=AuthIntegrationTest,OrderIntegrationTest,DatabaseDesignTests"
```

Dự kiến: Các phương pháp 32 sử dụng Testcontainers và các vùng chứa `mysql:8.4` bị cô lập.

Lệnh **không được thực thi** vì điều kiện tiên quyết của daemon Docker không khả dụng. Kiểm tra chỉ đọc không có hộp cát đã trả về ứng dụng khách Docker `29.9.1`, Soạn `v5.6.0`, ngữ cảnh `desktop-linux`, sau đó thoát mã `1` vì `//./pipe/dockerDesktopLinuxEngine` không tồn tại. Không phát hiện thấy quy trình hoặc dịch vụ Docker Desktop/backend/dockerd nào.

Phân loại: **Trình chặn môi trường/cấu hình**. Không có đơn đăng ký hoặc yêu cầu đạt/không đạt bài kiểm tra nào được đưa ra.

