# Khóa cấu hình G2.4

## Mã nguồn và môi trường

| Mục | Giá trị cố định |
|---|---|
| Mã nguồn ứng dụng | `510f6415b6af535ceec77213f0b0c7d5082123f7`; lệnh kiểm tra diff thoát mã `0` trong smoke test cuối |
| Nhánh khi ghi nhận | `main` |
| Docker context / engine | `desktop-linux`; Docker Desktop 4.96.0, engine 29.9.1 |
| Tài nguyên máy ảo Docker | 12 CPU; RAM 8,171,761,664 byte |
| Docker Compose | 5.6.0 |

## Cấu hình môi trường chạy

| Thành phần | Giá trị cố định |
|---|---|
| Backend CPU/RAM | 2 CPU; 1,342,177,280 byte |
| Java | Temurin OpenJDK 21.0.13+9 LTS |
| JVM | G1; `-Xms512m -Xmx768m`; ghi log GC ra stdout |
| Hikari | pool tối đa 10; idle tối thiểu 10 |
| Tomcat | tối đa 200 luồng; tối thiểu 10 luồng dự phòng |
| MySQL | image `mysql@sha256:a81d043930e51745522bd5c430961cf8286f0a23f0a9a2a6e0108f7ea71b0902`; phiên bản chạy 8.4.13 |
| MySQL CPU/RAM | 2 CPU; 1,610,612,736 byte |
| Cấu hình MySQL | REPEATABLE READ; autocommit 1; tối đa 100 kết nối; buffer pool 536,870,912; bật Performance Schema |
| k6 | 0.55.2; image ID/digest `sha256:3cd0ae83b47a29b273193eb998740c3b0e219fc34cdf579b90a8fc1698f5c025` |
| Container k6 | 1 CPU; 512 MiB cho mỗi tiến trình k6 được đo |

Image ID của backend được ghi theo từng phiên vì dựng lại image có thể thay đổi siêu dữ liệu nguồn gốc OCI. Mỗi phiên giữ kết quả xác định base image và toàn bộ log dựng image. Mọi thay đổi cấu hình tạo thành một cấu hình hoặc phiên bản đánh giá mới, không được gộp vào cùng nhóm tổng hợp.

## Khóa dữ liệu và tải thử

- Cấu hình tiêu chuẩn: 10 danh mục, 5,000 món phục vụ tải đọc, 500 đơn phục vụ tải đọc, hai mục/đơn, 20 cặp tác nhân ghi/món riêng, bốn tác nhân tranh chấp, tồn kho cho tải ghi 1,000,000 và tồn kho dùng chung 10.
- Cấu hình smoke test dùng để xác minh: 3 danh mục, 60 món phục vụ tải đọc, 20 đơn phục vụ tải đọc, hai mục/đơn, hai tác nhân ghi và bốn tác nhân tranh chấp.
- Checksum dữ liệu ban đầu/sau đặt lại của smoke test cuối: `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`.
- SHA-256 của bộ Docker Compose benchmark khi xác minh smoke test: `d5841d80e0776b4eb6a07a26ed0095dce6940e04e2d12ebcaa52c64b43c99e60`.
- W1 tiêu chuẩn: liệt kê món 10 RPS, tìm món 5 RPS, liệt kê đơn 5 RPS, kích thước trang 20, thời lượng 180 s.
- W2 tiêu chuẩn: 10 VU cố định, các cặp tác nhân/món được tách riêng, thời lượng 180 s.
- W3 tiêu chuẩn: 15 vòng dùng barrier cho mỗi kịch bản; báo cáo riêng với độ trễ và thông lượng.
- Làm nóng: 60 s với tốc độ thấp, không tính vào kết quả. Hạ tải: 30 s. Đặt lại dữ liệu và kiểm checksum giữa các tải.
- Số lần lặp: tối thiểu 3, mục tiêu 5 phiên độc lập; báo cáo từng phiên và trung vị/giá trị nhỏ nhất/giá trị lớn nhất/CV trên các phiên hợp lệ có thể so sánh.

Mã băm xác định của mã nguồn nằm trong `benchmark-source-SHA256SUMS.txt`. Mỗi phiên G2.5 chính thức phải ghi lại các mã băm đó và loại khỏi nhóm tổng hợp nếu không khớp.
