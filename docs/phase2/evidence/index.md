# Chỉ mục kết quả và chứng cứ

Mỗi dòng dẫn tới dữ liệu hoặc hồ sơ của một kết quả. [Báo cáo thực nghiệm](../04-experiments/README.md) giải thích vai trò của phép chẩn đoán, smoke test và phép đo tải chính thức.

| Kết quả | Nguồn gốc và vị trí |
|---|---|
| Khảo sát SQL trước cải tiến: captured SELECT 4/8/23/53, ứng dụng 3/7/22/52 | [JSON từng statement](g2.3/2026-11-19/query/q1-order-listing.json), [tóm tắt](g2.3/2026-11-19/query/summary.md) |
| Chẩn đoán ghi đồng thời ở hệ thống ban đầu và 6/15 vòng quá bán | [Báo cáo](g2.3/2026-11-19/concurrency/summary.md) |
| Sáu lần chạy smoke Docker, gồm cả các lần FAIL | [Danh mục](g2.4/2026-11-20/README.md), [smoke cuối](g2.4/2026-11-20/smoke-summary.md) |
| Smoke Kaggle trước benchmark | [Nghiệm thu](g2.4-k/2026-11-21/ACCEPTANCE.md), [ZIP](g2.4-k/2026-11-21/g24k-smoke-PASS-evidence.zip) |
| Ba phiên baseline Intel và hai phiên AMD được giữ riêng | [Khóa nhóm Intel](g2.5/2026-11-21/before-baseline-intel.md), [bảng từng phiên](../04-experiments/10-run-results.md) |
| Kiểm thử tích hợp, hộp đen, SQL và Docker | [Hồ sơ tích hợp](G5-07/ACCEPTANCE_REVIEW.md), [API](G5-02/SUMMARY.md), [truy vấn](G5-04/SUMMARY.md), [Docker](G5-05/SUMMARY.md) |
| Smoke và ba phiên Intel của phiên bản cải tiến lần đầu; phiên AMD ngoài mẫu Intel | [Smoke](G6-03/RUNTIME_ACCEPTANCE_REVIEW.md), [phiên 1](G6-04/RUN1_VALIDATION_REPORT.md), [phiên 2](G6-05/RUN2_VALIDATION_REPORT.md), [phiên 3 Intel](G6-06/RUN3_INTEL_RETRY_VALIDATION_REPORT.md), [phiên AMD](G6-06/RUN3_VALIDATION_REPORT.md) |
| Chẩn đoán giỏ hàng, 12/12 vòng mất cập nhật, 0/12 vòng khi kiểm lại, 225 vòng có giao dịch giao nhau, dấu vết gap lock và đối chứng mức cô lập | [Hồ sơ kỹ thuật](G4-CA/TECHNICAL_REVIEW.md), [InnoDB trace](G4-CA/GAP_LOCK_INNODB_DEADLOCK_TRACE.txt) |
| Hai smoke FAIL ứng viên giỏ cũ, smoke PASS ứng viên cuối | [Báo cáo smoke](G6-CA/SMOKE_RUNTIME_REPORT_574910d.md), [bảng lịch sử smoke](../04-experiments/08-smoke-testing.md) |
| Lần đo chính thức lỗi khởi động MySQL trước khi tạo tải | [Phân tích](G6-CA/RUN1_HARNESS_FAILURE_ANALYSIS.md), [ZIP gốc](G6-CA/g6ca-after-v2-run1-20261210T034951Z-725579ffe7194119836039a1656bdb3f-evidence.zip) |
| Ba phiên Intel của phiên bản cải tiến cuối cùng | [Validation 1](G6-CA/OFFICIAL_RUN1_VALIDATION_RECORD.json), [2](G6-CA/OFFICIAL_RUN2_VALIDATION_RECORD.json), [3](G6-CA/OFFICIAL_RUN3_VALIDATION_RECORD.json), [ZIP và kết quả từng phiên](../04-experiments/10-run-results.md) |
| Tổng hợp ba cấu hình và mọi phép so sánh được trình bày | [JSON aggregate](G6-CA/AGGREGATION_EVALUATION.json), [báo cáo nguồn](G6-CA/AGGREGATION_EVALUATION_REPORT.md), [báo cáo trước/sau](../04-experiments/11-before-after-evaluation.md) |

Hồ sơ xác minh và dữ liệu tổng hợp ghi đường dẫn ZIP, mã đầy đủ của phiên và SHA-256. Khi đối chiếu kết quả, dùng hồ sơ xác minh của chính phiên được ghi trong bảng.
