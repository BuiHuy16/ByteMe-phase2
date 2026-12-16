# Quyết định chọn nền tảng

| Yếu tố | Windows local + Docker Desktop | Kaggle CPU |
|---|---|---|
| Kiểm soát CPU/RAM | Docker báo 12 CPU và 8,171,761,664 byte; benchmark đặt giới hạn riêng cho backend và MySQL | Ghi chú lịch sử nêu 4 vCPU/30 GB, nhưng chưa lưu kiểu CPU, image và mức nhiễu từ tải cùng máy |
| Chuỗi công cụ | Có lưu digest MySQL, tag/digest k6, phiên bản Java và cấu hình Compose | Notebook cũ cài JDK/MySQL/k6 từ các kho apt có thể thay đổi |
| Đặt lại và cách ly | Dự án Compose riêng, volume riêng, thao tác đặt lại có kiểm tra an toàn và checksum logic | Notebook cũ chưa có quy trình đặt lại và kiểm checksum xác định |
| Dữ liệu giám sát | JSON k6 gốc, CPU/RAM Docker, log GC, trạng thái DB/digest truy vấn, log ứng dụng/MySQL | Artifact lịch sử thiếu CSV và log máy chủ gốc, cũng như dữ liệu tài nguyên/DB/pool |
| Nhiễu môi trường | Bộ tạo tải dùng chung máy ảo Docker; thu thập và ghi nhận yếu tố gây nhiễu này | Biến thiên giữa phiên và tải khác dùng chung máy nằm ngoài khả năng kiểm soát của repository |
| Số lần lặp và artifact | Mỗi phiên có thư mục và mã băm riêng; tối thiểu 3 lần, mục tiêu 5 lần lặp | Chưa chứng minh việc giữ phiên bản và đầu ra notebook |

Quyết định tại thời điểm này: dùng Docker local làm nền tảng chính duy nhất để so sánh G2.5. Chỉ dùng Kaggle làm phương án dự phòng nếu có giao thức riêng được cố định, và chỉ so sánh Kaggle trước với Kaggle sau. Số liệu Kaggle lịch sử chỉ cung cấp bối cảnh, không phải mốc cơ sở tương thích.
