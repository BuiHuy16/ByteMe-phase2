# Nguồn gốc mã, artifact và phép đo

| Cấu hình | Application source commit | JAR SHA-256 | Nguồn định danh |
|---|---|---|---|
| Ban đầu | `510f6415b6af535ceec77213f0b0c7d5082123f7` | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | [Khóa nhóm Intel và checksum JAR](g2.5/2026-11-21/before-baseline-intel.md) |
| Phiên bản cải tiến lần đầu | `780193d86361833453c771c74174de83f9b55c0b` | `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` | [Manifest đóng băng đã chấp thuận](G5-07/CODE_FREEZE_MANIFEST.json), [record bundle](G6-01/BUNDLE_RECORD.json) |
| Ứng viên khóa giỏ bị thay thế | `778395f288bf47a2e5c1a0e6674346190cfc5afd` | `da00132eea2da780039bcdc034371b06b94a4c9e03c492c692cd899482dd2104` | [Manifest ứng viên](G5-CA/CODE_FREEZE_CANDIDATE_MANIFEST.json), [record lịch sử](G6-CA/history/778395f288bf47a2e5c1a0e6674346190cfc5afd/BUNDLE_RECORD.json) |
| Phiên bản cải tiến cuối cùng | `574910d8f1f11c6100c225fd4fa6961e831b81e2` | `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699` | [Hồ sơ JAR mới](G5-CA/CODE_FREEZE_V2_TECHNICAL_RECORD.md), [bundle manifest](G6-CA/BUNDLE_MANIFEST.json), [bundle record](G6-CA/BUNDLE_RECORD.json) |

Manifest bundle hoàn thiện có SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`, gồm 21 file; [SHA256SUMS](G6-CA/SHA256SUMS.txt) và validation record kiểm các artifact/ZIP liên quan. [Aggregate](G6-CA/AGGREGATION_EVALUATION.json) giữ SHA ZIP, run ID, comparator, source/JAR và metric từng phiên. [Bảng từng phiên](../04-experiments/10-run-results.md) cung cấp đường dẫn ZIP cụ thể, kể cả attempt bị loại.

Source/JAR là nhãn của **ứng dụng**; `protocol_baseline_sha`, hash workload/configuration và dataset checksum là nhãn của **giao thức đo**. Comparator yêu cầu phần cứng, toolchain, profile và dữ liệu phù hợp trước khi so sánh. Bản sao JAR ngoài repository ghi trong manifest là artifact bảo quản trên máy tạo, không phải file được Git theo dõi. Một đường dẫn máy cá nhân trong record không bảo đảm artifact còn tồn tại ở máy người đọc; dùng checksum và ZIP/manifest đã công bố để kiểm khi chuyển giao.

Hồ sơ kỹ thuật ứng viên hoàn thiện chưa đồng nghĩa quyết định đóng băng chính thức mới. [Hồ sơ nghiệm thu](acceptance-status.md) giữ ranh giới này; không sửa hồi tố record của phiên bản cải tiến lần đầu.
