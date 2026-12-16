# Đề nghị đánh giá — Bùi Công Huy

Khuyến nghị: G5-01/G5-03 đạt kỹ thuật PASS; G5-06 là NO_FIX_NEEDED trong phạm vi đã kiểm thực tế. Cả ba ở REVIEW_READY, quyết định của người đánh giá vẫn PENDING_REVIEW. Bắt đầu từ [kết quả thực thi](../EXECUTION_RESULT.md), rồi đối chiếu mã nguồn và định danh, điều kiện trước khi chạy, báo cáo/SQL gốc và kết quả phân tích, truy vết. Chưa có phê duyệt của người đánh giá hoặc trạng thái DONE/đóng băng chính thức.

- [ ] Xác nhận đúng mã nguồn tích hợp trong worktree sạch, căn cứ nghiệm thu của bốn commit merge và định danh môi trường chạy/cấu hình/kiểm thử.
- [ ] Kiểm danh mục21/140/275 và bảo đảm không có thất bại, lỗi hay bỏ qua chưa giải thích; các xác nhận kiến trúc C/Auth và ranh giới D vẫn đạt.
- [ ] Kiểm mã băm của cả45 trường hợp C1 giữa dữ liệu gốc↔XML/sidecar và bằng chứng giao nhau khi giữ khóa; trạng thái DB cuối đúng,0 bán quá tồn kho/mất cập nhật/5xx.
- [ ] Đánh giá các xác nhận C2/C4, đảo thứ tự khóa, nhiều món, hủy, trạng thái, rollback và khóa của quản trị viên; phân biệt phản hồi500 cố ý dùng để kiểm lỗi.
- [ ] Đánh giá phạm vi đo thời gian lời gọi repository NOWAIT đã duyệt, thời lượng giữ khóa và bằng chứng SQL/nguyên nhân/409/no-store/rollback; sáu trường hợp đi qua tuyến production hoàn thiện bằng chứng theo giai đoạn.
- [ ] Xác nhận danh sách lỗi trong phạm vi kiểm rỗng và NO_FIX_NEEDED có căn cứ; không ghi nhận bản sửa mã hoặc lần chạy lại không tồn tại.
- [ ] Kiểm manifest, việc bảo quản và dọn dẹp; công bố các trường không có dữ liệu cùng giới hạn về số lịch chạy và phạm vi mô phỏng.
- [ ] Đưa ra quyết định đánh giá thực tế; đối chiếu riêng G5-02/04/05 trước G5-07, không tự động đóng băng mã.
