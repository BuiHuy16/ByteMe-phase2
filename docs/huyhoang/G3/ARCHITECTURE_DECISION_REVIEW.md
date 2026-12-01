# G3 — đối chiếu quyết định và publication

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> Ngày khảo sát: 30/11/2026 (Asia/Ho_Chi_Minh). Snapshot `main` / `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c`.
> Tác giả phân tích: trợ lý kỹ thuật; không thay reviewer sign-off. Task: G3-02, G3-04; review G3-01, G3-03.
> Tính chất: OBSERVED cho source/artifact; PLANNED cho hướng dẫn; runtime AFTER PENDING.

## Mục tiêu

Xác minh nhiệm vụ G3 đã có decision basis, không tạo approval cá nhân giả và không lặp G3 implementation. Đọc [ADR](../../phase2/03_ARCHITECTURE_DECISIONS.md), [tracker](../../phase2/TASK_TRACKER.md) và bốn plan trong `docs/phase2/implementation/`.

## Kết quả hiện trạng

OBSERVED: bốn ADR ACCEPTED, bốn plan APPROVED theo quyết định dự án 28/11; owners và method ownership giữ nguyên. Git có commit `dac1293`, merge `db39c50d9a8d9d53d2c41d026729e5e7905249aa` (PR #4 theo record), publication closeout `17db6ab`, HEAD merge `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` (PR #5 theo Git subject). VERIFIED giới hạn ở artifact nội bộ và ancestry, không xác minh live GitHub approval.

```bash
git merge-base --is-ancestor dac1293 HEAD
git merge-base --is-ancestor db39c50d9a8d9d53d2c41d026729e5e7905249aa HEAD
git show --stat 17db6ab
```

G3-02/G3-04 có deliverable và decision/publication basis phù hợp trong local clone. Không yêu cầu chữ ký Hoàng/Huy hồi tố; không ghi họ đã review cá nhân. Checklist publication cũ trong ADR/plans là discrepancy, không chặn lại M1 đã DONE.

## Review rationale

ADR-001 chọn row lock tránh schema migration, đánh đổi contention/no-wait conflicts. ADR-002 dùng page IDs rồi fetch items tránh paginate collection join. ADR-003 bỏ reverse imports bằng repository exceptions, giữ service/API semantics. ADR-004 default deny cho unmatched routes, giữ explicit public/roles. Đây là quyết định đã duyệt, chưa là implementation verified.

## Acceptance và giới hạn

- [x] Đủ bốn plan và decision status trong Git.
- [x] Approved publication là ancestor của snapshot.
- [ ] Runtime acceptance của G4/G5/G6: PENDING; không thuộc kết luận G3.
- [ ] Reviewer sign-off/PR approval mới: không được tạo từ tài liệu này.

## Kiểm soát hoàn tất

- [ ] Người thực hiện đối chiếu lại source SHA trước khi dùng hướng dẫn.
- [ ] Bổ sung test report/evidence và review thực tế cho các kết luận PENDING.
- [ ] Đối chiếu acceptance trong [tracker chính thức](../../phase2/TASK_TRACKER.md); tài liệu này không đổi status task.

## Hardening01/12 — G3 gate không reopen

Re-discoverymainHEAD/ancestry/approvedplans giữ nguyên,G3-04DONE mởA-01/D-01. Không đọc elapsedbudgetchưaapproved như thiếuapprovalG3:hint0policy đãduyệt,budgetđolường làOD01implementationverificationdecision. No new individualG3approval fabricated. Baselinepreflight không thay approved ADRs hoặcM1evidence.
