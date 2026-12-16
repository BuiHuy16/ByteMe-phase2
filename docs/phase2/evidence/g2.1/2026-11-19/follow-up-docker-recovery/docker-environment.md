# Khôi phục môi trường Docker

Ghi nhận trước khi chạy kiểm thử ngày 2026-11-19, UTC+07:00.

## Lệnh và kết quả

| Kiểm tra | Kết quả | Thoát |
|---|---|---:|
| `docker context show` | `desktop-linux` | 0 |
| `docker version` | Máy khách/Máy chủ `29.9.1`, API `1.56`, máy chủ linux/AMD64 | 0 |
| `docker info` | Máy chủ có thể truy cập được; CPU 12; 8,171,769,856 byte Bộ nhớ Docker; gốc `/var/lib/docker`; lớp phủ | 0 |
| `docker ps` | Máy chủ có thể truy cập được; các container chung hiện có được liệt kê bên dưới và không bị ảnh hưởng | 0 |
| `docker system df` | Hình ảnh 8.243 GB; container 11.42 MB; khối lượng 2.364 GB; xây dựng bộ đệm 1.829 GB | 0 |

Daemon status: **RUNNING/USABLE**. Không đổi context, reset WSL, cài lại Docker hoặc cleanup image/container/volume.

## Đánh giá năng lực

| Tài nguyên | Quan sát |
|---|---:|
| Lưu trữ RAM vật lý | 16,869,146,624 byte (~15.71 GiB) |
| Host free physical RAM trước run | 503,799,808 bytes (~0.47 GiB) |
| Giới hạn bộ nhớ VM Docker | 8,171,769,856 byte (~7.61 GiB) |
| CPU Docker | 12 |
| Drive `D:` free trước run | 34,914,127,872 bytes (~32.51 GiB) |
| Bộ nhớ container đang chạy hiện có | ~0.57 GiB tổng hợp từ `docker stats --no-stream` |

Host free RAM tại thời điểm capture thấp, nhưng Docker VM có 7.61 GiB và disk có 32.51 GiB trống. Điều kiện thực tế được xác nhận bằng hai lượt chạy thành công liên tiếp có MySQL Testcontainers; không xảy ra OOM hoặc disk-capacity failure.

## Vùng chứa dùng chung hiện có

`docker ps` trước run có Mailpit, Busbooking backend/PostgreSQL và Learncloud PostgreSQL. Chúng không được stop/restart/remove và không được dùng làm database test.

## Hình ảnh và cách ly Testcontainers

- Testcontainers `1.21.4`; Ryuk `0.12.0`.
- Hình ảnh yêu cầu: `mysql:8.4`.
- Thông báo hình ảnh/kho lưu trữ đã được giải quyết: `sha256:a81d043930e51745522bd5c430961cf8286f0a23f0a9a2a6e0108f7ea71b0902`.
- Phiên bản cơ sở dữ liệu thời gian chạy do Flyway báo cáo: MySQL `8.4.13`.
- Nền tảng: `linux/amd64`; kích thước hình ảnh cục bộ 1,102,649,117 byte.
- Sau integration run và full run, `docker ps -a --filter label=org.testcontainers=true` trả rỗng: không còn container Testcontainers tạm.

