# Tóm tắt Khởi động và Sẵn sàng

| Kiểm tra | Kết quả |
|---|---|
| Compose | Thoát `0` |
| Thùng chứa MySQL | `running`, sức khỏe `healthy`, MySQL `8.4.13` |
| Vùng chứa backend | `running`, trạng thái thoát `0` |
| Kết nối cơ sở dữ liệu | Hikari `Start completed`; truy vấn lược đồ và API ứng dụng đã thành công |
| Khóa RSA | UID/GID 10001 đọc cả hai tệp 3072-bit; kiểm tra lối ra `0` |
| `/actuator/health` | HTTP `200`, `{"status":"UP"}` |
| `/api/foods` công khai sau hạt giống | HTTP `200`, 17 món ăn HOẠT ĐỘNG |
| Lỗi nhật ký khởi động nghiêm trọng | 0 `ERROR`, 0 `FATAL`, 0 ngoại lệ/gây ra bởi, quyền truy cập 0 bị từ chối, 0 OOM |

Quá trình xây dựng image, khởi động vùng chứa và mức độ sẵn sàng của ứng dụng được ghi lại dưới dạng kiểm tra riêng biệt. Riêng một container đang chạy không được chấp nhận làm bằng chứng sẵn sàng.

