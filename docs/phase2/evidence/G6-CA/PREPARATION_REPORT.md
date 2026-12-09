# G6-CA — Chuẩn bị phiên bản đánh giá AFTER bổ sung

**09/12/2026, Asia/Saigon.** G5-CA đã có commit cục bộ `58b88d9` đúng mã task. Chủ dự án cho phép **chuẩn bị** G6-CA từ kết quả kỹ thuật `PASS`, trong khi Hoàng chưa thẩm định chính thức và Code Freeze mới chưa được nghiệm thu. Không chạy Kaggle smoke hay benchmark chính thức.

## Bundle và định danh

- [Bundle ứng viên](BUNDLE_RECORD.json) nằm riêng ngoài repo dưới `ByteMe-phase2-freeze-artifacts/G6-CA-CANDIDATE/after-bundle-778395f288bf47a2e5c1a0e6674346190cfc5afd`. Script [đóng gói](package_candidate.py) từ chối ghi đè và kiểm SHA-256 JAR/log G5-CA trước khi copy; không build lại.
- Source ứng dụng `778395f288bf47a2e5c1a0e6674346190cfc5afd`; JAR 66.985.922 bytes, SHA-256 `da00132eea2da780039bcdc034371b06b94a4c9e03c492c692cd899482dd2104`. [Manifest bundle](BUNDLE_MANIFEST.json) có SHA-256 `c5d894b67266a80c2f19aa4ed25d392e3930388e37002f16cc54cda2504cfb94`; 21 file được kiểm checksum và kích thước. [SHA256SUMS](SHA256SUMS.txt) cho ba record evidence.
- Bộ G6-01 và frozen treatment cũ `780193d` không bị sửa hoặc trộn với bundle này. Bundle ứng viên chưa được phê duyệt làm nguồn cho official run.

## Kiểm tra tĩnh khả năng so sánh với Intel BEFORE

[Kiểm tra tĩnh](verify_static.py) và [kết quả JSON](STATIC_COMPATIBILITY.json) đạt: cả ba Intel BEFORE ZIP được xác minh checksum; comparator được dùng khi khóa baseline xác nhận nhóm BEFORE comparable. Bundle mới có cùng schema manifest và cùng 21 đường dẫn với BEFORE. Đúng **18 file protocol/schema giống bytes**; chỉ `application.jar`, `build/build-provenance.json`, `build/maven-build.txt` khác theo treatment. Khóa configuration và workload source, schema, protocol baseline và checksum JAR đều khớp. Comparator repository hiện hành là `benchmarks/phase2/kaggle/compare_manifests.py`; bản comparator lịch sử trong kit vẫn giữ nguyên bytes theo khóa baseline.

Hai trường khóa `locks.configuration_sha256` và `locks.workload_source_sha256` được kiểm tĩnh. **28 trường so sánh runtime còn chờ** hardware, toolchain và dataset từ run manifest AFTER thực tế; chưa thể tuyên bố một run mới Intel-comparable. Không dùng kết quả benchmark treatment cũ để thay thế các trường này.

## Hạ tầng dùng lại cho bước sau

Giữ nguyên kit/harness trong bundle, `kaggle/script/byteme_phase2_g603_after_smoke.ipynb`, các notebook official `g604/g605/g606`, comparator repository và `benchmarks/phase2/tools/aggregate_runs.py`. Chưa sửa hoặc thực thi notebook, workload, comparator, aggregator hay acceptance thresholds. Trước mọi Kaggle smoke/official run, cần quyết định formal về candidate freeze, chuyển đúng bundle/JAR đã kiểm checksum và ghi run manifest mới tách biệt. G6-CA hiện `IN_PROGRESS` ở mức chuẩn bị tĩnh; không có evidence runtime hoặc benchmark mới.
