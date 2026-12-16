# Xác minh nguồn gốc G2.1 cho G2.2

## Bằng chứng GitHub độc lập

- Fork page: <https://github.com/BuiHuy16/ByteMe-phase2> — GitHub hiển thị `forked from maaL6/ByteMe`.
- Thượng nguồn: <https://github.com/maaL6/ByteMe>.
- Cam kết tái cấu trúc ngược dòng: <https://github.com/maaL6/ByteMe/commit/1ee1cbf7b8d6d37f71c8a30ef57e0d68a3497763> — tệp 67, `cfe2222…` gốc, trình tái cấu trúc từng gói.
- Ứng viên đường cơ sở ngược dòng: <https://github.com/maaL6/ByteMe/commit/510f6415b6af535ceec77213f0b0c7d5082123f7>.
- `git ls-remote --symref https://github.com/maaL6/ByteMe.git HEAD refs/heads/master` trực tiếp đã trả về HEAD/master ngược dòng ở mức SHA `510f6415b6af535ceec77213f0b0c7d5082123f7` đầy đủ.

## Xác minh cục bộ

- Nhánh địa phương: `main`.
- HEAD cục bộ: `510f6415b6af535ceec77213f0b0c7d5082123f7`.
- Cây Git: `9b8972489beffd34ac9873f1ff7f88c1c9f6b21a`.
- Cả hai SHA ngược dòng đều phân giải cục bộ dưới dạng đối tượng cam kết.
- `git diff 510f641… -- src pom.xml compose.yaml Dockerfile .dockerignore .env.example scripts` trả về lối ra `0`: nguồn đã kiểm tra, kiểm tra, tài nguyên/cấu hình ứng dụng, định nghĩa xây dựng/triển khai và tập lệnh hộp đen khớp với cam kết cơ bản.
- Cây công trình không có vết trôi; chỉ `docs/phase2/` là bằng chứng/báo cáo chưa được theo dõi.

## Quyết định phạm vi

`1ee1cbf…` là **công cụ tái cấu trúc lịch sử ngược dòng được kế thừa bởi đợt phân nhánh**, không phải là bằng chứng về sự cải tiến trong tương lai do công việc Giai đoạn 2 của nhóm này tạo ra. Đối với việc xác minh này, “tiền cải tiến” có nghĩa là nguồn gốc trước bất kỳ biện pháp xử lý mới nào được nhóm đưa ra sau khi đường cơ sở bị đóng băng. Trong phạm vi rõ ràng đó, `510f641…` được chấp nhận làm ứng cử viên nguồn tiền cải tiến của nhóm.

Kết luận này không yêu cầu quyền sở hữu `1ee1cbf…`, không gắn nhãn lại cho nó thành một nhóm có thể phân phối Giai đoạn 1 và không coi thông điệp cam kết của nó là bằng chứng về ý định. Các cải tiến 2 trong giai đoạn tương lai phải được phân biệt với SHA này. Không có thẻ, nhánh, cam kết hoặc đẩy nào được tạo.

