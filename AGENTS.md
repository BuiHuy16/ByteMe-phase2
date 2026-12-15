# Hướng dẫn cho coding agent

Khi làm việc với ByteMe Phase 2:

1. Đọc [README](README.md) và [tài liệu Phase 2](docs/phase2/README.md) để xác định phạm vi. Chỉ đọc source, test và evidence trực tiếp liên quan đến việc được giao.
2. Bảo toàn tài liệu và notebook Phase 1. Không sửa raw evidence, manifest hoặc checksum để làm khớp lời văn báo cáo.
3. Khi thay đổi kiến trúc, đối chiếu [các quyết định đã duyệt](docs/phase2/03_ARCHITECTURE_DECISIONS.md) và source hiện tại. Hồ sơ công việc cũ nằm trong lịch sử Git hoặc archive; `chore/` chỉ là nơi làm việc local, bị Git ignore và không phải dependency của ứng dụng hay báo cáo.
4. Chỉ chạy test hoặc benchmark khi nhiệm vụ yêu cầu. Chỉ commit hoặc push khi người dùng yêu cầu rõ ràng. Không suy kết quả kiểm tra kỹ thuật thành quyết định nghiệm thu.
5. Báo cáo ngắn gọn file đã đổi, kết quả kiểm tra và giới hạn còn lại.

## Ngôn ngữ tài liệu

- Tài liệu dự án, báo cáo, quyết định kiến trúc, hướng dẫn và Markdown cell trong notebook ưu tiên tiếng Việt.
- Có thể dùng thuật ngữ chuyên ngành tiếng Anh khi cần để giữ chính xác kỹ thuật, nhưng không viết toàn bộ tài liệu bằng tiếng Anh.
- Source code, định danh kỹ thuật và commit message vẫn dùng tiếng Anh.
- Khi tái sử dụng tài liệu hoặc notebook cũ, phải kiểm tra yêu cầu ngôn ngữ trước khi hoàn thành task.
