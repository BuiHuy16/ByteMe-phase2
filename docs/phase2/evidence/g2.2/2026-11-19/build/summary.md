# Tóm tắt xây dựng image

- Lệnh: `docker compose -p byteme-g22 --env-file <ignored> -f compose.yaml -f <ignored-override> build --progress plain`
- Đã bắt đầu: `2026-11-19T11:15:52.7424173+07:00`
- Đã hoàn thành: `2026-11-19T11:27:17.2148247+07:00`
- Mã thoát: `0`
- Gói Maven: `BUILD SUCCESS`; các thử nghiệm bị Dockerfile cơ sở (`-Dmaven.test.skip=true`) cố tình bỏ qua, với bằng chứng hồi quy G2.1 được giữ lại riêng biệt.
- Hình ảnh: `byteme-g22-backend:latest`.
- ID hình ảnh/thông báo: `sha256:374e18d9da9322de83cfae202353ef6e9f268db6cd6289a295cf5af581da7022`.
- Kích thước: 583,684,096 byte.
- Thông báo hình ảnh cơ sở được giữ nguyên ở đầu ra bản dựng thô.

Kết quả: **PASS**. Thời lượng ban đầu bị chi phối bởi các lượt tải xuống phần phụ thuộc Temurin/Maven lần đầu tiên.

