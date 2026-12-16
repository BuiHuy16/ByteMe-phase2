# Hồi quy tích hợp

Các thay đổi về ghi đồng thời và phân quyền được kiểm cùng những chức năng hiện có. Bộ kiểm gồm các ca ở tầng nghiệp vụ, web và truy cập dữ liệu; MySQL chạy bằng Testcontainers; ArchUnit; ma trận phân quyền; hợp đồng API; khởi động và dọn môi trường Docker; cùng đối chiếu mã nguồn và JAR. Bảng dưới đây trích kết quả từ hồ sơ của từng lần kiểm.

| Phạm vi | Kết quả và hồ sơ | Ý nghĩa và giới hạn |
|---|---|---|
| Phiên bản cải tiến lần đầu | [Hồ sơ tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md) ghi 275/275 ca kiểm, 21 bộ kiểm, 0 thất bại, lỗi hoặc ca bỏ qua. Các phép kiểm truy vấn, kiến trúc, phân quyền và 45 vòng giao nhau là **tập con**, không cộng thêm lần nữa. Hồ sơ gắn mã nguồn và JAR đã bảo quản. | Các hành vi đã kiểm phù hợp với mã nguồn và cơ sở dữ liệu trong hồ sơ. JAR có SHA riêng; số ca hữu hạn không bao phủ mọi thứ tự thực thi. |
| API, truy vấn và Docker | [API qua HTTP](../evidence/G5-02/SUMMARY.md): 272/272 phép kiểm (195 ca hiện có, 72 trường hợp phân quyền, bốn đường dẫn chưa khai báo, một bước dọn môi trường); [SQL và phân trang](../evidence/G5-04/SUMMARY.md): 8/8 ca mục tiêu; [Docker Compose](../evidence/G5-05/SUMMARY.md): 16/16. | Các bộ kiểm có môi trường và dữ liệu thử riêng, không cộng vào 275 ca tích hợp. |
| Khóa giỏ hàng | [Hồ sơ chẩn đoán](../evidence/G4-CA/TECHNICAL_REVIEW.md) ghi 225/225 vòng có giao dịch giao nhau tại ranh giới khóa. Sau khi đổi mức cô lập, lần kiểm tổng hợp đạt **104/104 ca kiểm thử**, gồm sáu ca về giỏ hàng và 98 ca liên quan; sáu ca về giỏ thực hiện **270/270 vòng thực nghiệm** (225 vòng trước đó và 45 vòng tạo giỏ với hai người dùng khác nhau). | Không phát hiện trạng thái cuối sai hoặc lỗi khẳng định trong phạm vi đã kiểm. Số ca kiểm thử và số vòng thực nghiệm có mẫu số khác nhau; các kết quả này không thay thế benchmark chính thức. |
| Phiên bản cải tiến cuối cùng | [Hồ sơ kỹ thuật](../evidence/G5-CA/CODE_FREEZE_V2_TECHNICAL_RECORD.md) ghi 281/281 ca hồi quy và 16/16 phép kiểm nhanh Docker/API/OpenAPI cùng bước dọn môi trường đạt; mã nguồn, JAR và checksum được ghi riêng. | JAR dựng bằng Docker khác byte với JAR dùng cho benchmark. Số ca kiểm khác số vòng tranh chấp. |

Hai smoke test thất bại của mã ứng viên khóa giỏ được giữ riêng vì chúng dẫn tới chẩn đoán gap lock. Kết quả hồi quy, smoke test và benchmark chỉ áp dụng cho mã nguồn, JAR và môi trường ghi trong hồ sơ tương ứng.
