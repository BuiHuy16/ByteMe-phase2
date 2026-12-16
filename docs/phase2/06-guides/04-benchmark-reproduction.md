# Tái lập benchmark trên Kaggle

Benchmark Phase 2 dùng [bộ chạy](../../../benchmarks/phase2/kaggle/), [khóa cấu hình](../../../benchmarks/phase2/kaggle/configuration-lock.json), [cấu hình dữ liệu](../../../benchmarks/phase2/profiles.json) và các notebook trong [`kaggle/script/`](../../../kaggle/script/). Notebook `byteme_kaggle_benchmark.ipynb` thuộc Phase 1, không dùng làm nguồn so sánh chính thức Phase 2. Hướng dẫn này mô tả đầu vào để tái lập; [các phiên đã công bố](../04-experiments/10-run-results.md) vẫn là nguồn kết quả báo cáo.

Các gói **đầu vào** của smoke test lịch sử được lưu riêng ngoài Git. [Chỉ mục lưu trữ](../archive/README.md) ghi đường dẫn, mã SHA-256 và cách lấy lại. Ba nhóm đo chính thức dùng các gói trong bảng bên dưới. ZIP **kết quả** của các smoke test vẫn ở `docs/phase2/evidence/` và được dẫn từ [dòng thời gian smoke](../04-experiments/08-smoke-testing.md).

## Đối soát kết quả và tái lập phép đo

Đối soát từ repository có thể thực hiện bằng cách lần từ bảng từng phiên đến ZIP gốc, đối chiếu SHA-256, kiểm danh mục tệp và so kết quả với bản tổng hợp. Việc này kiểm tra nguồn và cách tổng hợp của các số liệu đã công bố.

Để chạy lại với đúng artifact lịch sử, cần có bản gốc của JAR, gói đầu vào và bộ công cụ khớp mã băm, cùng môi trường đáp ứng điều kiện so sánh. ZIP kết quả ghi nhận danh tính các đầu vào này. Quyền lấy các bộ dữ liệu Kaggle hoặc bản lưu ngoài Git cần được xác nhận riêng. Nếu không lấy được đúng tệp, vẫn có thể đối soát kết quả cũ từ ZIP. Phép đo dùng gói dựng lại khác mã băm cần được ghi là phép đo mới.

## Chọn đúng nguồn và nơi lấy artifact

| Cấu hình | Commit mã nguồn / SHA-256 của JAR | Notebook và nơi lấy gói |
|---|---|---|
| Hệ thống ban đầu | `510f6415b6af535ceec77213f0b0c7d5082123f7` / `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | [Notebook smoke](../../../kaggle/script/byteme_phase2_g24k.ipynb) dùng gói đầu vào trong [chỉ mục lưu trữ](../archive/README.md). [Notebook chính thức](../../../kaggle/script/byteme_phase2_g25_official.ipynb) dùng bộ dữ liệu riêng trên Kaggle hoặc bản sao do nhóm lưu. [Hồ sơ gói của lần cải tiến đầu](../evidence/G6-01/BUNDLE_RECORD.json) lưu mã SHA-256 của manifest gốc tại trường `reference_before_bundle_manifest_sha256`. |
| Phiên bản cải tiến lần đầu | `780193d86361833453c771c74174de83f9b55c0b` / `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` | [Notebook smoke](../../../kaggle/script/byteme_phase2_g603_after_smoke.ipynb), các notebook chính thức [phiên 1](../../../kaggle/script/byteme_phase2_g604_after_official_run1.ipynb), [phiên 2](../../../kaggle/script/byteme_phase2_g605_after_official_run2.ipynb), [phiên 3](../../../kaggle/script/byteme_phase2_g606_after_official_run3.ipynb). Gói 21 tệp chứa JAR đã đo nằm trong bản lưu ngoài Git; [hồ sơ bundle](../evidence/G6-01/BUNDLE_RECORD.json) ghi SHA-256 của manifest là `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`. |
| Phiên bản cải tiến cuối cùng | `574910d8f1f11c6100c225fd4fa6961e831b81e2` / `145de307ed6ae655a328c6872600230cb7056bae320ab6276c789b4319bd0699` | [Notebook smoke](../../../kaggle/script/byteme_phase2_g6ca_after_v2_smoke.ipynb), [notebook chính thức](../../../kaggle/script/byteme_phase2_g6ca_after_v2_official.ipynb). Gói 21 tệp chứa JAR đã đo nằm trong bản lưu ngoài Git; [hồ sơ](../evidence/G6-CA/BUNDLE_RECORD.json) ghi manifest SHA-256 `bee7310a14f728195af28d241c5330b72b2ef42395bbf32b9abe0bdedca96345`. |

Cả ba commit ứng dụng còn truy xuất được từ Git. `benchmarks/phase2/` giữ `prepare_dataset.py`, profile, ba workload, adapter Kaggle, script tạo bundle/notebook, comparator và [script tổng hợp](../../../benchmarks/phase2/tools/aggregate_runs.py). Các bundle/JAR đã đo là artifact nhị phân ngoài Git; Git cho phép lấy lại source và *tạo bundle mới*, nhưng không bảo đảm JAR build lại trùng byte. Đối chiếu JAR, mọi file trong `bundle-manifest.json` và cấu hình với hash của phiên được chọn trước khi gọi đó là tái lập đúng artifact. Chín ZIP evidence của ba nhóm Intel vẫn ở các đường dẫn trong [bảng từng phiên](../04-experiments/10-run-results.md); ZIP ghi `manifest/run-manifest.json`, `environment/bundle-manifest.json`, checksum và hash binary toolchain để kiểm nguồn.

Để dựng lại JAR và gói đo, lấy **đúng commit ứng dụng** trong bảng, dùng đúng phiên bản harness được ghi trong bundle/ZIP và truyền `-ExpectedApplicationSha` cùng `-OutputDir` mới. Trên Windows, checkout có thể đổi LF thành CRLF ở file văn bản: kiểm SHA-256 từng input với manifest, hoặc lấy byte Git blob/bundle đã lưu; không thay khóa cấu hình để ép một bundle sai thành hợp lệ. Bộ đóng gói yêu cầu thư mục đầu ra mới.

## Lấy và kiểm tra tệp ngoài Git

1. Chọn cấu hình trong bảng trên và mở một ZIP tương ứng từ [bảng từng phiên](../04-experiments/10-run-results.md). Trong ZIP, dùng `environment/bundle-manifest.json` để xác định gói ứng dụng và `manifest/run-manifest.json` để xác định bộ công cụ của phiên.
2. Nếu có quyền truy cập notebook đã chạy trên Kaggle, mở phiên bản tương ứng, xem các bộ dữ liệu đã gắn làm đầu vào rồi tải đúng phiên bản của gói ứng dụng và bộ công cụ. Nếu thiếu quyền hoặc phiên bản cũ đã bị gỡ, đề nghị nhóm bàn giao bản sao gốc của cả hai. Với hai phiên bản cải tiến, dùng trường `bundle_path` trong hồ sơ tương ứng ở bảng trên để nhóm xác định thư mục cần chuyển. Repository chưa cung cấp liên kết tải công khai đã xác minh cho các gói này.
3. Tại gốc gói đã tải hoặc giải nén, chạy `Get-FileHash -Algorithm SHA256 -LiteralPath application.jar,bundle-manifest.json` trên PowerShell hoặc `sha256sum application.jar bundle-manifest.json` trên Linux. So mã JAR với bảng trên, mã manifest với hồ sơ gói, rồi tính SHA-256 của **từng tệp** theo đường dẫn trong `files` của manifest. Kiểm cả mã băm của Java, MySQL, k6 và libaio theo cấu hình khóa và manifest của phiên. Với ZIP kết quả, đối chiếu mã ZIP với hồ sơ tổng hợp và mã của từng tệp bên trong với `SHA256SUMS.txt`.
4. Nếu một tệp thiếu hoặc sai mã, tìm lại đúng phiên bản từ bản lưu hoặc Kaggle. Khi chỉ lấy được gói dựng lại hoặc bộ công cụ khác mã băm, hãy ghi kết quả là một phép đo mới.

## Chuẩn bị phiên Kaggle

Chọn CPU trên Kaggle, gắn gói ứng dụng và bộ công cụ vừa xác minh vào notebook tương ứng. Bộ công cụ dùng Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và libaio. Nếu lấy công cụ từ nguồn phát hành, đối chiếu mã băm với phiên tham chiếu trước khi sử dụng. Mỗi lần chạy dùng phiên Kaggle mới và cơ sở dữ liệu riêng. Notebook smoke dùng để kiểm nhanh môi trường. [Tài liệu kỹ thuật của bộ chạy](../../../benchmarks/phase2/kaggle/README.md) mô tả cấu trúc gói.

## Thực thi và phân loại

Profile `standard` có 5.000 món, 500 đơn đọc và 20 actor ghi. Workload đọc có warm-up 60 giây, đo 180 giây, cooldown 30 giây, tốc độ 10/5/5 request/giây; ghi dùng 10 virtual users; mỗi kịch bản tranh chấp có 15 vòng. Runner thu HTTP/k6, CPU/RSS, MySQL, JVM, trạng thái DB cuối, reset/cleanup và tạo ZIP chứa manifest cùng checksum. Tải cả ZIP lỗi để giữ dấu vết attempt; lỗi startup không thành phiên đo hợp lệ.

Trước khi tổng hợp, xác minh CRC/checksum ZIP, `official_benchmark`, profile `standard`, source/JAR, dataset, workload/config và toolchain. Dùng [comparator](../../../benchmarks/phase2/kaggle/compare_manifests.py) đối chiếu CPU model, quota/cpuset, bộ nhớ, OS/runtime, binary hash và các khóa khác. [Script tổng hợp](../../../benchmarks/phase2/tools/aggregate_runs.py) nhận các evidence ZIP của **một nhóm** và yêu cầu `--output-json`, `--output-markdown`; chạy riêng từng cấu hình, không trộn ba source/JAR. Một ZIP nguyên vẹn nhưng chạy trên AMD vẫn là evidence có giá trị, song không vào nhóm Intel. Tối thiểu ba phiên hợp lệ trong mỗi cấu hình; percentile tính trong từng phiên rồi mới lấy trung vị và min–max giữa phiên. [Phương pháp](../04-experiments/02-methodology.md) và [hồ sơ tổng hợp](../evidence/G6-CA/AGGREGATION_EVALUATION.json) ghi quy tắc chi tiết.

Khi đối chiếu một số liệu, dùng ZIP, hồ sơ xác minh và bản tổng hợp của phiên tương ứng. Báo cáo riêng smoke test, phép chẩn đoán, phiên khác CPU và các nhóm có mã nguồn hoặc JAR khác nhau.
