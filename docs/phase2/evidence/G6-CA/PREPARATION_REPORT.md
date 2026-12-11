# G6-CA — Chuẩn bị bundle AFTER v2 cho candidate `574910d`

**10/12/2026, Asia/Saigon.** Kết quả G5-CA đã được commit cục bộ tại `12f4de1`. Chủ dự án cho phép chuẩn bị G6-CA tĩnh dựa trên candidate G5-CA đã xác minh; Hoàng chưa formal review và Code Freeze mới chưa được nghiệm thu. Chỉ kiểm tra bundle/notebook tĩnh; không chạy Kaggle smoke hoặc benchmark.

## Bundle và định danh candidate

- Bundle: `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-CA-CANDIDATE\after-bundle-574910d8f1f11c6100c225fd4fa6961e831b81e2`.
- Source ứng dụng: `574910d8f1f11c6100c225fd4fa6961e831b81e2`.
- JAR ứng viên G5-CA: 66.985.963 bytes; SHA-256 `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699`. Bundle tái sử dụng bản JAR đã xác minh, không build lại.
- Bundle manifest SHA-256: `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`.
- Manifest có 21 file. So với Intel BEFORE, 18 file protocol/schema giữ nguyên; chỉ `application.jar`, `build/build-provenance.json` và `build/maven-build.txt` khác.
- Gói cũ source `778395f`, record/manifest cũ và hai ZIP Kaggle smoke `FAIL` được giữ nguyên trong lịch sử; không dùng làm candidate mới và không sửa kết quả FAIL.

## Kiểm tra tĩnh khả năng so sánh

[Kiểm tra tĩnh](verify_static.py) đạt `STATIC_COMPATIBILITY_PASS_RUNTIME_PENDING`: ba Intel BEFORE ZIP và checksum được xác minh; comparator xác nhận nhóm BEFORE comparable; schema manifest, 21 đường dẫn, protocol baseline, configuration lock, schema và workload source khớp baseline. Hai lock `configuration_sha256` và `workload_source_sha256` được xác minh tĩnh.

28 trường runtime về hardware, toolchain và dataset vẫn chờ manifest của lần chạy AFTER thực tế. Chưa có cơ sở tuyên bố candidate này Intel-comparable ở runtime; không mượn số liệu từ treatment cũ. Không sửa protocol, comparator, workload, ngưỡng acceptance hoặc baseline.

## Notebook và bước tiếp theo

Notebook được tái sử dụng và cập nhật các khóa source/JAR/manifest:
[notebook AFTER v2](../../../../kaggle/script/byteme_phase2_g6ca_after_v2_smoke.ipynb).
Preflight xác nhận năm code cell, kiểm tra candidate trước bootstrap, chỉ gọi `run_smoke()` và không gọi `run_official()`. Notebook chưa được chạy.

Dataset Kaggle private mới dự kiến: **`byteme-phase2-after-v2-g6ca-574910d`**. Bundle upload riêng; chỉ gắn toolchain portable đã dùng cho G6-03 AFTER v1 cùng dataset candidate này. Dùng guide [AFTER v2 smoke](AFTER_V2_SMOKE_GUIDE.md) để import notebook và cấu hình inputs. Không thực hiện Kaggle smoke/official run cho tới khi có quyết định cho phép tiếp theo và Code Freeze được nghiệm thu.

**Kết luận:** G6-CA mới đạt bước chuẩn bị tĩnh; task vẫn `IN_PROGRESS`. Không có Kaggle/runtime evidence, benchmark mới, formal approval của Hoàng hoặc quyết định Code Freeze.
