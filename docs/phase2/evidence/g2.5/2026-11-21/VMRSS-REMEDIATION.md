# G2.5 Run 01 — Khắc phục vòng đời VmRSS

Môi trường local: READY; chạy lại trên Kaggle: PENDING. Không có benchmark chính thức nào được thực hiện trong quá trình thay đổi này.

## Ranh giới chứng cứ và nguyên nhân

Truy nguyên được cung cấp sẽ thiết lập VmRSS bị thiếu trong luồng nền của ResourceSampler.
Không tìm thấy bằng chứng Run 01 ZIP trong thư mục bằng chứng địa phương. Nhãn và pha của PID 415
do đó vẫn là UNKNOWN. Một cuộc đua zombie/thoát khỏi được tái tạo bằng các thử nghiệm, nhưng không thể được khẳng định
là nguyên nhân thực sự của PID 415 mà không có nhật ký ban đầu.

Trước đây, người đọc coi mọi VmRSS bị thiếu là lỗi đo từ xa trong quá trình hoạt động;
nó không kiểm tra trạng thái/thời gian bắt đầu của quy trình hoặc phân biệt driver chấm dứt với dịch vụ.
Bây giờ, nó kiểm tra trạng thái thống kê và thời gian bắt đầu của Linux, ghi lại các sidecar trong vòng đời và chỉ bỏ qua
quá trình kết thúc được phép. Việc không có sẵn CPU/RSS bắt buộc đang hoạt động vẫn gây tử vong.
Việc sử dụng lại PID được kiểm tra trên cả các mẫu và giữa các lần đọc trạng thái/trạng thái. Phần cuối/MySQL
lối ra là gây tử vong; lối ra của driver được đối chiếu với trạng thái thoát của quy trình do cha mẹ sở hữu.
I/O tùy chọn vẫn ở trạng thái NA có lý do. Các hàng hợp lệ sẽ được thêm ngay lập tức để sau này
lỗi quá trình không loại bỏ chúng. Không có giá trị RSS bị thiếu nào được thay thế bằng 0.

Mỗi tải thử bị ảnh hưởng sẽ ghi tài nguyên.lifecycle.jsonl cùng với tài nguyên.tsv, với
nhãn/PID/trạng thái/thời gian bắt đầu/mã thoát/lý do. Thư mục của nó xác định Warmup/W1/W2/W3.
Lối ra MySQL cũng được kiểm tra bởi vòng lặp tải thử gốc và được ghi lại trong
môi trường/mysql-workload-exit.json. Chẩn đoán backend hiện tại và truy nguyên vẫn còn.

Các giai đoạn k6 chính thức yêu cầu các hàng CPU/RSS cho backend/mysql/driver và bao gồm một khoảng mẫu
ít nhất 95% thời lượng pha được định cấu hình (khởi động của 57; 171 được đo W1/W2), tính bằng
ngoài việc xác nhận thời lượng tóm tắt k6 hiện có. Khóa cấu hình không được thay đổi.

## Các thử nghiệm thực sự được thực hiện

- Windows Python 3.12: tổng 94, 90 PASS, 4 SKIP, 0 FAIL, 0 ERROR.
- WSL Ubuntu 22.04 Python 3.11: 94 tổng, 94 PASS, 0 SKIP, 0 FAIL, 0 ERROR.
- Tích hợp Linux bao gồm một tiến trình con thực sự chuyển sang zombie sau đó được gặt hái,
bảo tồn các mẫu CPU/RSS trước đó và từ chối I/O quá trình UID thực tế.
- Hồi quy bao gồm RSS bị thiếu hoạt động, quyền bị từ chối, thoát khỏi cuộc đua, zombie, tái sử dụng PID
giữa/trên các mẫu, thoát driver thông thường, thoát khỏi dịch vụ, nhãn/số mẫu bắt buộc,
không đủ thời gian đo từ xa và bảo toàn các hàng hợp lệ trước khi một quy trình khác thất bại.
- git diff --kiểm tra PASS. Cây thực thi pha 1 khớp với đường cơ sở.
- profile.json, prepare_dataset.py, W1/W2/W3 và configure-lock.json khớp với cấu hình trước đó
gói chính thức từng byte. Máy tính xách tay và máy phát điện không được thay đổi trong lần khắc phục này.

## Hiện vật

- Trình tạo chính thức: PASS, đầu ra mới kaggle/dataset-g25-vmrss-20261121/.
- Ứng dụng SHA: 510f6415b6af535ceec77213f0b0c7d5082123f7.
- JAR SHA-256: 715818ac684af061fa7dfc31918e09c7c97cbf1af12124cec10dc11b11b0f256.
- So với các mục JAR chính thức trước đó: 278, không có sự khác biệt về nội dung, sự khác biệt về dấu thời gian của 87.
- ZIP: kaggle/byteme-g25-vmrss-20261121.zip; byte 60026027.
- ZIP SHA-256: 955f8df0d7ca4d2b36a6fc0e5504e0ac5fc115fd155dd1c9165e51e20a5538be.
- Trích xuất thử nghiệm: các mục nhập 22 POSIX, các giá trị băm của tệp kê khai 21/21 khớp; không có thư mục bên ngoài.

Giữ bằng chứng Run 01 bị lỗi. Tải lên gói mới và sử dụng lại gói chính thức không thay đổi
Bộ dữ liệu sổ ghi chép/chuỗi công cụ cho ID chạy mới. Các thử nghiệm cục bộ không thiết lập Kaggle PASS.
