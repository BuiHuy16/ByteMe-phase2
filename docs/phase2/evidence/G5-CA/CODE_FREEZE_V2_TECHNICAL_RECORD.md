# Code Freeze v2 — Hồ sơ nghiệm thu kỹ thuật ứng viên

**Đối soát ngày 13/12/2026 (Asia/Saigon). Kỹ thuật: hoàn tất; formal Code Freeze v2: chưa được phê duyệt.** Chủ dự án cho phép [chuyển tiếp kỹ thuật](../G6_TECHNICAL_CONTINUATION_DECISION.md) trước review của Hoàng; không đổi freeze v1/M4.

| Khóa và gate | Evidence |
|---|---|
| Source ứng viên | `574910d8f1f11c6100c225fd4fa6961e831b81e2`; [manifest ứng viên](574910d8f1f11c6100c225fd4fa6961e831b81e2/CODE_FREEZE_CANDIDATE_MANIFEST.json) ghi identity của source và build inputs. |
| JAR bảo quản | SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`, 66.985.963 bytes; manifest ghi đường dẫn bản bảo quản và checksum copy đã xác minh. Đối soát lại read-only ngày 13/12: file bảo quản tồn tại, size và SHA-256 khớp manifest. |
| Regression và smoke | [Báo cáo kỹ thuật G5-CA](574910d8f1f11c6100c225fd4fa6961e831b81e2/TECHNICAL_REPORT.md): 281/281 regression; 16/16 Docker/API/OpenAPI smoke; teardown PASS. Docker Compose build JAR riêng từ cùng source, khác bytes với JAR bảo quản; không coi smoke là kiểm tra byte identity của JAR bảo quản. |
| AFTER v2 áp dụng ứng viên | [Bundle](../G6-CA/BUNDLE_RECORD.json), [ba run official và aggregate](../G6-CA/AGGREGATION_EVALUATION_REPORT.md) gắn cùng source/JAR; minimum gate G6-CA kỹ thuật `PASS` 3/3 Intel. Đối soát read-only ngày 13/12: SHA-256 cả ba ZIP gốc khớp ba hash trong tracker; source commit là ancestor của `origin/main`. |
| Ứng viên cũ và freeze v1 | `778395f`/JAR `da00132…` bị thay thế sau gap-lock regression; evidence FAIL giữ nguyên. Freeze v1 `780193d`/JAR `75cb655…` đã nghiệm thu riêng theo [G5-07](../G5-07/CODE_FREEZE_MANIFEST.json). |

**Quyết định kỹ thuật:** ứng viên `574910d` đủ hồ sơ source/JAR/provenance, regression và smoke để trình formal refreeze. [Hồ sơ CA chung](../CA_FORMAL_REVIEW_DOSSIER.md) nêu các giới hạn và thứ tự review. Hoàng cần ra quyết định thật cho G3-CA, G4-CA, G5-CA và Code Freeze v2 trước khi ghi `APPROVED` hoặc `DONE`; sau đó mới xét formal G6-CA. Không sử dụng hồ sơ này để ghi approval thay Hoàng.
