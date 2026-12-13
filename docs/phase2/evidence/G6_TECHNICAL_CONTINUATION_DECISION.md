# Quyết định chuyển tiếp kỹ thuật G6 ngày 13/12/2026

**Nguồn quyết định:** chỉ đạo trực tiếp của chủ dự án trong phiên làm việc ngày 13/12/2026 (Asia/Saigon), trước hạn vấn đáp 16/12. Đây là quyền tiếp tục hoàn thiện hồ sơ kỹ thuật trước formal review của Nguyễn Văn Huy Hoàng; không phải approval hoặc chữ ký của Hoàng.

1. Hoàn thiện G6-13 từ bản `ASSESSMENT_DRAFT.md` dù G6-11 còn `IN_REVIEW`; hoàn thiện hồ sơ nghiệm thu kỹ thuật G6-11, G3-CA → G6-CA, Code Freeze v2 và M5 từ evidence đã có. Không đổi ngưỡng, không chạy lại benchmark, không sửa production code hoặc triển khai G7.
2. Các dependency G6-11 → G6-13 và G3-CA → G4-CA → G5-CA → G6-CA được phép **chuyển tiếp kỹ thuật** trên evidence hiện có. Trạng thái formal `DONE` vẫn đòi hỏi approval thực tế đúng task và quy trình Git. Minimum-run gate `PASS` của G6-09 và G6-CA chỉ là gate số run/khả năng so sánh, không phải M5 hoặc Code Freeze v2 acceptance.
3. Hạn nội bộ 08/12/2026 của G6-11, G6-13, M5 và các mục G6 liên quan đã trễ. Báo cáo G6-13 được hoàn thiện kỹ thuật ngày 13/12/2026. Quyết định này cho phép tiếp tục để chuẩn bị vấn đáp, **không** backdate, gia hạn hồi tố, hay xác nhận đạt tiêu chí “báo cáo hoàn thành đúng hạn” của G6-13. Formal disposition tiêu chí này còn chờ khi xét nghiệm thu.
4. PR #27 có CI `SUCCESS` nhưng chưa có approval reviewer theo [Git workflow](../GIT_WORKFLOW.md); chỉ merge khi đủ gate. PR #28 tiếp tục trên `docs/g6-finalization`; chỉ chuyển base sang `main` sau khi #27 merge.

**Phạm vi evidence:** [G6-11](G6-11/TECHNICAL_ACCEPTANCE_RECORD.md), [G6-13](G6-13/ASSESSMENT_REPORT.md), [M5](M5_TECHNICAL_ACCEPTANCE_RECORD.md), [chuỗi CA và Code Freeze v2](CA_FORMAL_REVIEW_DOSSIER.md). Quyết định này không ghi nhận bất kỳ formal approval nào thay Hoàng.
