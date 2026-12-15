# Hồ sơ kiểm chứng được công bố

Các thư mục dưới đây giữ **371 Git blob nguyên byte** từ đường dẫn gốc `docs/huyhoang/Evidence/` tại commit `1c2fedc4f1a29df194f57752d4920dae5ecbfe55`, để tài liệu Phase 2 dẫn tới bằng chứng trong cây bàn giao. Thư mục có thêm `README.md` này nên gồm **372 file**. Bốn JSON có đường dẫn Windows dài hơn 260 ký tự đã được bổ sung sau lần sao chép đầu. Đã đối chiếu **365/365 mục** trong năm file `SHA256SUMS`; năm file checksum và `final-inventory.json` không tự liệt kê trong các checksum đó nhưng khớp Git blob nguồn. Nội dung, manifest, checksum và trạng thái ghi trong từng hồ sơ không bị sửa hồi tố.

| Thư mục | Vai trò |
|---|---|
| `g5-20261206T082051Z-6df3d9/` | Kết quả hồi quy/tích hợp, gói kiểm chứng và provenance của source được kiểm. |
| `g506-final-20261207T193326Z/` | Quyết định xử lý lỗi, hồ sơ review và chứng cứ phê duyệt liên quan. |
| `g6-review-20261209/` | Đối chiếu đánh giá thực nghiệm và quyết định được ghi tại thời điểm review. |
| `closure-20261207-approvals/` | Quyết định của người có thẩm quyền tại đợt đóng hồ sơ. |
| `closure-20261207-publication-receipt/` | Biên nhận công bố và inventory liên quan. |

Một số script/manifest lịch sử bên trong vẫn ghi đường dẫn gốc `docs/huyhoang/Evidence/` và source commit cũ. Khi cần chạy lại validator lịch sử, khôi phục toàn bộ đường dẫn gốc từ archive ngoài repository theo [hướng dẫn](../../archive/README.md); không sửa script hoặc checksum gốc để chạy ở vị trí mới. Các hồ sơ khác chỉ dùng để truy vết lịch sử được giữ trong archive và Git tại commit cố định.
