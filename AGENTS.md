# Hướng dẫn cho coding agent

Khi thực hiện một task ByteMe Phase 2:

1. Tìm Task ID trong [`docs/phase2/TASK_TRACKER.md`](docs/phase2/TASK_TRACKER.md). Kiểm tra phụ thuộc, phạm vi, người phụ trách và tiêu chí nghiệm thu trước khi sửa. Không bắt đầu công việc phụ thuộc khi điều kiện tiên quyết chưa hoàn tất. Với chuỗi G4-B hoặc G4-C trên cùng nhánh, có thể coi task trước đã hoàn tất cục bộ nếu deliverable có local commit gắn Task ID và evidence nghiệm thu kỹ thuật được ghi trong tracker. Điều này chỉ mở task triển khai cục bộ tiếp theo; không chuyển task trước thành `DONE` trước khi đáp ứng quy trình Git.
2. Tuân theo [`docs/phase2/GIT_WORKFLOW.md`](docs/phase2/GIT_WORKFLOW.md) về nhánh, commit, review và tracker. Chỉ commit hoặc push khi được yêu cầu rõ ràng.
3. Với task G4, đọc đúng implementation plan và ADR liên quan trong `docs/phase2/03_ARCHITECTURE_DECISIONS.md`:
   - G4-A: `implementation/G4-A_CONCURRENCY.md`, ADR-001.
   - G4-B: `implementation/G4-B_DATA_ACCESS.md`, ADR-002.
   - G4-C: `implementation/G4-C_DEPENDENCY_BOUNDARIES.md`, ADR-003.
   - G4-D: `implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md`, ADR-004.
   Chỉ đọc các mục liên quan.
4. Tuân theo quyền sở hữu method/file, phụ thuộc task, phạm vi triển khai và thứ tự merge đã thống nhất. Không sửa method hoặc test thuộc workstream khác nếu chưa được cho phép rõ ràng. Không mở rộng phạm vi hay bắt đầu task khác khi chưa được yêu cầu.
5. Chỉ đọc source code, test và tài liệu liên quan trực tiếp đến task được giao. Chỉ tra Requirements, System Assessment, Baseline Benchmark hoặc evidence khi cần giải quyết task đó. Không lặp lại công việc đã hoàn tất hoặc audit toàn dự án khi không cần.
6. Chỉ chạy test và verification gate mà tiêu chí nghiệm thu của task yêu cầu.
7. Báo cáo ngắn gọn các file/hành vi đã đổi, kết quả kiểm tra, trạng thái nghiệm thu và blocker.

## Ngôn ngữ tài liệu

- Tài liệu dự án, báo cáo, ADR, tracker, hướng dẫn và Markdown cell trong notebook phải ưu tiên tiếng Việt.
- Có thể dùng thuật ngữ chuyên ngành tiếng Anh khi cần để giữ chính xác kỹ thuật, nhưng không viết toàn bộ tài liệu bằng tiếng Anh.
- Source code, định danh kỹ thuật và commit message vẫn dùng tiếng Anh.
- Khi tái sử dụng tài liệu hoặc notebook cũ, phải kiểm tra yêu cầu ngôn ngữ trước khi hoàn thành task.
