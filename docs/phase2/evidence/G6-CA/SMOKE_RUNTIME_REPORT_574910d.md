# G6-CA — Xác minh smoke AFTER v2 trên `574910d`

**10/12/2026 (Asia/Saigon).** ZIP gốc: [g6ca-after-v2-smoke-20261210T003948Z-evidence.zip](g6ca-after-v2-smoke-20261210T003948Z-evidence.zip), SHA-256 `b8b2ece91ab26b818a0eb5cb2a3f5931cd7d3f2f03d051eabc856e2ecd7e54a1`. Run ID `g6ca-after-v2-smoke-20261210T003948Z`, 00:39:48–00:42:16 UTC. [Validator record](SMOKE_RUNTIME_REVIEW_574910d.json) kết luận **smoke evidence PASS**; `profile=smoke`, `official_benchmark=false`. Không phân loại ZIP này là official AFTER run.

## Định danh và toàn vẹn

- ZIP qua CRC, không trùng tên member; đủ **42/42** checksum entry trong `SHA256SUMS.txt`, không thiếu file ngoài danh mục. ZIP của hai smoke cũ cũng qua CRC và **31/31** checksum entry mỗi ZIP.
- `manifest/run-manifest.json` ghi application SHA `574910d8f1f11c6100c225fd4fa6961e831b81e2`, repository SHA `12f4de1661b2cff6b0181b274b0b0753a9548f50`, protocol baseline `510f6415b6af535ceec77213f0b0c7d5082123f7`, JAR SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`. Source SHA có commit local G4-CA tương ứng; repository SHA có commit local G5-CA tương ứng.
- `environment/bundle-manifest.json` trong ZIP có SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`, khớp [bundle record](BUNDLE_RECORD.json). Bản `application.jar` **66.985.963 byte** và `bundle-manifest.json` ở bundle ứng viên local được hash độc lập, cùng hai SHA-256 trên. ZIP chỉ chứa manifest và JAR hash trong run manifest, không chứa bytes JAR; phép kiểm JAR dựa trên artifact bundle local cùng dấu vết runtime.
- Khóa cấu hình `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` và workload source `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` khớp [static compatibility](STATIC_COMPATIBILITY.json). Bộ 21 file bundle đã được kiểm trước smoke; 18 file protocol/schema giữ nguyên so với Intel BEFORE.
- Manifest runtime ghi Intel Xeon 2.20 GHz, 4 logical cores, Ubuntu 24.04, Java 21.0.13, MySQL 8.4.13, k6 0.55.2, cùng các SHA-256 executable/libaio. Comparator G2.5 đã duyệt (`92c9f7bb…`, Git blob `b46b9e3…`) so với Intel BEFORE chỉ nêu **một** mismatch: `locks.dataset_sha256`, vì smoke dùng `1563f0bc…` còn profile official `standard` kỳ vọng `ce932b24…`. Các trường phần cứng/toolchain/configuration/workload còn lại khớp trong preflight này. `comparable=false` cho cặp BEFORE–smoke là đúng; phải kiểm lại manifest của official run với dataset `standard`.

## Workload, correctness và teardown

| Hạng mục | Evidence trong ZIP | Đánh giá |
|---|---|---|
| W1 | 6/6 check, 6 request; 0 HTTP failure, 0 unexpected response | PASS |
| W2 | 8/8 check, 8 request; `cart_add` 2×200, `cart_update` 2×200, checkout 2×201, cancel 2×200; 0 HTTP 409/5xx | PASS |
| W3 | Ba scenario `same_food_checkout`, `same_cart_checkout`, `admin_stock_vs_checkout`, mỗi scenario 2 vòng; **0/6** vòng có raw violation, **0/6** server-error round. Năm 409 `CONCURRENT_UPDATE` do NOWAIT, năm checkout 201 và hai admin 200; trạng thái order/cart/stock sau mỗi vòng thỏa invariant harness | PASS trong phạm vi 6 vòng smoke |
| Dataset | Initial và after-reset cùng SHA-256 `1563f0bc27189c805d600347a497830593289542cfc3543d3b73d29117961e50`; post-workload `ea2255f8…`; cả ba snapshot `all_invariants_pass=true`, `reset_matches_initial=true` | PASS |
| Telemetry/logs | W1/W2/W3 có 12/12/9 dòng resource mẫu, đủ backend/MySQL/driver, CPU/RSS hợp lệ và sidecar cho I/O không khả dụng; có JVM GC, backend, MySQL và database snapshots | PASS |
| Cleanup | Backend và MySQL dừng; runtime secret đã xóa, `errors=[]`, secret scan không có vi phạm | PASS |

Backend log của smoke mới có **0 MySQL 1213/deadlock**; năm SQL 3572 là tranh chấp NOWAIT trong W3 được ánh xạ thành HTTP 409. Phân biệt 409 hợp lệ của W3 với 409 `cart_add` do deadlock khiến W2 của hai smoke cũ thất bại.

## Đối chiếu candidate cũ và giới hạn kết luận

Hai ZIP cũ [16:23:39Z](g6ca-after-v2-smoke-20261209T162339Z-evidence.zip) và [16:36:12Z](g6ca-after-v2-smoke-20261209T163612Z-evidence.zip) chạy source `778395f`/JAR `da00132…`, đều `FAIL`: W1 6/6, W2 4/5 check trên 5 request, mỗi ZIP có một `cart_add` 409, backend log ghi một MySQL 1213/deadlock; W3 và reset không được chạy. Cả hai cleanup thành công. ZIP mới chạy source/JAR khác, cùng khóa cấu hình/workload, hoàn tất W1/W2/W3 và reset. Sự thay đổi này **ủng hộ hiệu quả bản sửa gap-lock/insert-intention của `addToCart` trên candidate `574910d`**, phù hợp diagnostic và kiểm tra local G4-CA. Một smoke ngắn không đủ chứng minh loại bỏ mọi deadlock hoặc dự báo tỷ lệ lỗi/tail latency ở tải official; không quy lock cycle này cho deadlock của treatment AFTER v1 khi thiếu trace.

**Điều kiện trước official Run 01:** Hoàng formal review chuỗi G3-CA/G4-CA/G5-CA và nghiệm thu Code Freeze mới với source/JAR/manifest `574910d`; công bố/review evidence theo Git workflow; xác nhận có quyền chuyển sang runtime official. Notebook G6-CA hiện chỉ gọi `run_smoke()`; cần chuẩn bị và kiểm tra trước notebook official gọi `run_official()` trên cùng bundle/toolchain đã khóa, không đổi protocol hoặc ngưỡng. Chạy profile `standard` trong phiên Kaggle Intel mới, kiểm checksum dataset `ce932b24…`, rồi xác minh ZIP official, comparator và phân loại attempt. Smoke này không tính vào điều kiện **ít nhất ba Intel official run hợp lệ cùng treatment SHA**, minimum-run gate hoặc đánh giá BEFORE/AFTER. G6-CA giữ `IN_PROGRESS`; không thay kết quả official của treatment cũ.

**Cập nhật quyết định 10/12/2026:** đoạn điều kiện trên là snapshot tại thời điểm xác minh smoke. Chủ dự án sau đó cho phép chạy official trên candidate `574910d` trước formal review để hoàn thành AFTER v2, và [notebook Run 01](../../../../kaggle/script/byteme_phase2_g6ca_after_v2_official_run1.ipynb) đã qua preflight tĩnh. Quyền chạy kỹ thuật này không phải nghiệm thu Code Freeze hay approval của Hoàng; các điều kiện kiểm tra runtime official trong [hướng dẫn mới](OFFICIAL_RUN1_GUIDE.md) vẫn áp dụng.
