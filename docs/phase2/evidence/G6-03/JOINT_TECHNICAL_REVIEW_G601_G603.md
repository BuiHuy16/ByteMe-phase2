# Formal technical review chung G6-01/02/03

**Ngày:** 08/12/2026 · **Phạm vi:** bundle AFTER, khóa so sánh với Intel BEFORE và Kaggle smoke. Đây là đánh giá kỹ thuật độc lập từ evidence hiện có, **không phải approval của Nguyễn Văn Huy Hoàng** và không thay điều kiện Git workflow. Không chạy lại smoke hoặc official benchmark.

## Kết quả theo acceptance criteria

| Task | Đối chiếu evidence | Kết luận kỹ thuật |
| --- | --- | --- |
| G6-01 — tạo AFTER bundle từ frozen G5-07 | [BUNDLE_RECORD.json](../G6-01/BUNDLE_RECORD.json) ghi source `780193d86361833453c771c74174de83f9b55c0b`, JAR SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, checksum trước/sau sao chép khớp; 21/21 file bundle xác minh, 18/18 file protocol/schema giống bytes BEFORE. Đo lại trực tiếp JAR và bundle manifest được bảo quản cho đúng SHA-256 `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` và `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`. Build inputs khớp frozen source; không có build mới. | **PASS** cho bundle, provenance và khóa tĩnh. |
| G6-02 — khóa và comparability | [COMPATIBILITY_EVIDENCE.json](../G6-02/COMPATIBILITY_EVIDENCE.json) xác nhận schema/config/workload hash, ba BEFORE run Intel hợp lệ và comparator Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c`. [Smoke runtime review](SMOKE_RUNTIME_REVIEW.json) dùng đúng comparator: không có mismatch ở 16 trường phần cứng, 11 trường toolchain hoặc hai khóa config/workload; khác duy nhất dataset vì smoke dùng fixture `smoke`. | **PASS** cho các khóa có thể kiểm chứng trước official. Dataset `standard` vẫn là runtime gate bắt buộc trong từng official run, chưa tuyên bố `comparable=true` cho official AFTER. |
| G6-03 — smoke W1/W2/W3, reset, telemetry, cleanup, integrity | [ZIP Kaggle](g603-after-smoke-20261208T141856Z-evidence.zip) SHA-256 `01cd67c9eae22a4bf9e9f2f4a7fbdb6ebd9f5b21ba45ad5c625d2f83b42ddb5c` khớp giá trị Huy cung cấp. [Validator](SMOKE_RUNTIME_REVIEW.json) exit 0: CRC, 42/42 entry checksum, frozen treatment, W1 6/6, W2 8/8, đủ ba scenario W3 × hai vòng, initial/reset hash trùng, telemetry đủ nhãn và sidecar, log DB/JVM, cleanup và secret scan đạt. `official_benchmark=false`. | **PASS** cho smoke acceptance; không thay thế official run hoặc tiêu chí W3 0/45. |

## Finding và mức ảnh hưởng

1. **C4 smoke false positive — không chặn smoke.** Raw vòng C4-1 có checkout `201`, admin `409 CONCURRENT_UPDATE`, stock 7, một order commit số lượng 3 và không có 5xx. W3 harness gắn `NON_SERIALIZABLE_FINAL_STOCK` vì chỉ chọn tập `[17,20]` theo checkout `201`, chưa xét admin rollback. [Quy tắc C4 được Huy chấp nhận](C4_OUTCOME_EVALUATION_RULE.md) phân định tổ hợp này hợp lệ theo hợp đồng G4-A/G5, đồng thời giữ nguyên nhãn raw. Ba ZIP Intel BEFORE vẫn có 37/45 vi phạm thực khi cả checkout và admin đều success nhưng stock 7. Client barrier không chứng minh overlap trong transaction; không suy rộng từ smoke thành official correctness.
2. **Comparator lịch sử trong bundle — giới hạn đã biết.** File đó được giữ để bảo toàn khóa bytes, nhưng có thể báo mismatch sai cho chính BEFORE. Dùng comparator repository đã nghiệm thu ở G2.5 cho phân loại Intel; danh tính blob và SHA-256 đã xác minh. Không có thay đổi harness/protocol.
3. **Dataset standard — runtime gate, không phải lỗi của smoke.** Hash smoke `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50` cố ý khác hash standard BEFORE `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4`. Phải đo dataset `standard`, reset và toàn bộ comparator trên từng official run; nếu không khớp thì run không được phân loại comparable.

## Verdict và điều kiện trước G6-04

**APPROVE về mặt kỹ thuật cho G6-01/02/03 trong phạm vi chuẩn bị và smoke.** Không thấy blocker kỹ thuật buộc sửa application, rebuild JAR, đổi bundle hay chạy lại smoke. Quy tắc C4 đã được ghi trước official AFTER; raw finding không bị xóa và không sửa ngưỡng 0/45.

**G6-04 chưa được mở về quy trình:** ba task vẫn `IN_PROGRESS` vì evidence/tracker chưa commit, push và qua review theo [GIT_WORKFLOW.md](../../GIT_WORKFLOW.md); không có approval của Hoàng trong hồ sơ này. Sau khi các điều kiện đó được hoàn tất, official run mới phải chứng minh dataset `standard` và toàn bộ runtime locks trên chính run manifest; smoke không cấp trước kết luận comparable cho run đó. Finding C4 không phải blocker kỹ thuật để thu thập official evidence, nhưng việc đánh giá C4 cuối cùng phải theo quy tắc bổ sung đã ghi và giữ song song raw count.
