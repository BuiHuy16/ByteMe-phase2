## Ứng viên đóng băng mã G5-07

PR này xuất bản G5-01 thông qua đánh giá chấp nhận G5-06, liên kết nguồn ứng viên với JAR và đóng trình theo dõi G5-05/G5-06. Nó **không** đánh dấu G5-07 hoặc M4 DONE, ghi lại sự chấp thuận của Hoàng hoặc khởi động G6.

- Nguồn ứng dụng đầy đủ SHA: `780193d86361833453c771c74174de83f9b55c0b` (hợp nhất PR #15; danh tính đầu vào xây dựng/thực thi không thay đổi từ nguồn G5 được chấp nhận).
- Đo trực tiếp JAR SHA-256: `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`; kích thước byte 66,985,480.
- Bản dựng: Trình bao bọc Maven 3.9.11, Oracle JDK 21.0.12, `clean package` đã bỏ qua các bài kiểm tra; thoát 0. Không có bài kiểm tra G5 nào được chạy lại. Lỗi đối số lệnh ban đầu trước khi biên dịch được giữ lại trong nhật ký bằng chứng.
- JAR được bảo quản: bản sao cục bộ chỉ đọc bên ngoài kho lưu trữ và `target/`, được ghi trong `ARTIFACT_COPY.json`; Các byte JAR không có trong Git. Mỗi lần chuyển hoặc gói SAU đều phải kiểm tra cùng một SHA-256.
- Đánh giá: G5-01 275/275 (bao gồm kiến trúc/Auth), G5-02 272/272, G5-03 C1 45/45 plus C2/C4/NOWAIT/toàn vẹn, G5-04 8/8 với ba LỰA SELECT, G5-05 16/16 Docker/API/OpenAPI/dọn dẹp, G5-06 NO_FIX_NEEDED không có lỗi bắt buộc/P0/P1 chưa được giải quyết.
- Các giới hạn không chặn vẫn được ghi lại: CRLF so với Git LF, bản dựng Docker được lưu trong bộ nhớ đệm, tổng kiểm tra JAR do chủ sở hữu báo cáo trước đó và phạm vi bằng chứng lịch sử nguồn/thời gian chạy.

Bằng chứng: `docs/phase2/evidence/G5-07/ACCEPTANCE_REVIEW.md`, `CODE_FREEZE_MANIFEST.json`, `MEASUREMENT.json`, `ARTIFACT_COPY.json`, nhật ký xây dựng và `SHA256SUMS`.

**Yêu cầu của người xem xét:** Hoàng nên xem xét chính xác nguồn/ràng buộc JAR và hồ sơ chấp nhận G5, sau đó ghi lại quyết định thực tế về G5-07/M4. Cho đến khi được phê duyệt, đây chỉ là một ứng cử viên và SAU KHI việc sử dụng benchmark không được phép.
