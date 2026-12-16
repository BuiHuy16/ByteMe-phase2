# Kiểm thử và cách đọc kết quả

Hướng dẫn này nêu cách chạy lại các bộ kiểm; số liệu báo cáo được lấy từ bằng chứng đã lưu. Maven Wrapper dùng Java 21. `./mvnw test` (Windows: `.\mvnw.cmd test`) chạy bộ mặc định; các bài dùng MySQL Testcontainers cần Docker. [README gốc](../../../README.md#6-kiểm-thử) ghi lệnh chạy bộ nhẹ và kiểm thử hộp đen.

**Đếm câu SQL.** Tại thư mục gốc, chạy `./mvnw -Dtest=OrderQueryCountIntegrationTest test` hoặc `./mvnw.cmd "-Dtest=OrderQueryCountIntegrationTest" test` trên PowerShell. Cần Docker đang chạy để Testcontainers tạo MySQL cho lớp kiểm thử. [Hồ sơ truy vấn](../evidence/G5-04/SUMMARY.md).

**Kiểm thử HTTP hộp đen.** Cần Python 3 và Docker Compose đang chạy cả backend lẫn dịch vụ `mysql`. Sau khi `/actuator/health` trả HTTP 200, chạy `python -X utf8 scripts/test-endpoints.py` từ thư mục gốc. Mặc định script dùng `http://127.0.0.1:8080`. Nếu đổi địa chỉ, đặt `BYTEME_BASE_URL` tương ứng. Script tự chuẩn bị và dọn dữ liệu thử, đồng thời dùng dịch vụ `mysql` của Compose cho các bước xác minh dữ liệu. [Mã kiểm thử](../../../scripts/test-endpoints.py).

| Lớp kiểm | Nguồn và mục đích |
|---|---|
| Đơn vị, tích hợp, ArchUnit và phân quyền | `src/test/java/`; [hồ sơ tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md) ghi 275/275 ca kiểm, gồm bảy kiểm tra ArchUnit và 82 phép kiểm bảo mật. 45 vòng tranh chấp là vòng lặp trong ca kiểm, không cộng thành 45 ca riêng. |
| API qua HTTP thực | `scripts/test-endpoints.py` trên Compose cô lập; [hồ sơ](../evidence/G5-02/SUMMARY.md) ghi 272/272 phép kiểm, gồm ma trận vai trò và dọn môi trường. |
| SQL và phân trang | Testcontainers và nhật ký SQL; [hồ sơ](../evidence/G5-04/SUMMARY.md) ghi 8/8 ca kiểm có mục tiêu, ba SELECT trên dữ liệu thử sau cải tiến. |
| Docker/API/OpenAPI | [Hồ sơ Compose](../evidence/G5-05/SUMMARY.md) ghi 16/16 phép kiểm và dọn môi trường. |
| Phiên bản cải tiến cuối cùng | [Hồ sơ kỹ thuật](../evidence/G5-CA/CODE_FREEZE_V2_TECHNICAL_RECORD.md) ghi 281/281 ca hồi quy và 16/16 phép kiểm nhanh bằng Docker trên mã nguồn được xác định; [phép chẩn đoán](../evidence/G4-CA/TECHNICAL_REVIEW.md) phân biệt số vòng giao nhau và số ca kiểm. |

Khi kiểm lại, ghi SHA của mã nguồn, phiên bản Java/MySQL/Docker, lệnh, kết quả XML/JSON và môi trường. Trong [phép kiểm đồng thời](../04-experiments/03-concurrency.md), **không phát hiện trường hợp mất cập nhật nào trong 12 vòng kiểm thử** sau khi sửa; đây là 12 vòng lặp của một kịch bản, không phải 12 ca kiểm thử độc lập. Không cộng các tổng 275, 272, 281 hoặc suy kết quả từ một phiên bản mã nguồn sang phiên bản khác.
