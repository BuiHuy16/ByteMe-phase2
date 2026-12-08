# G6-02 — Đối chiếu khả năng so sánh của AFTER

**Kết quả: kiểm tra tĩnh bundle và các khóa PASS; khả năng so sánh tại runtime CHƯA ĐƯỢC XÁC MINH.** Đây là báo cáo chuẩn bị, chưa phải phân loại một run AFTER. Evidence được đo từ bundle G6-01 không thay đổi; không build JAR, sửa bundle/protocol, chạy smoke hoặc official benchmark.

## Baseline tham chiếu và treatment

[Intel BEFORE baseline đã khóa](../g2.5/2026-11-21/before-baseline-intel.json) chọn ba run hợp lệ: `g25-before-20261121T103301Z`, `g25-before-20261121T145826Z` và `g25-before-20261121T151926Z`. Ba run manifest lưu trữ có cùng protocol SHA, application SHA/JAR, checksum configuration, workload và dataset. Các bundle manifest lưu trữ giống bytes (SHA-256 `3f88938bc8afa3b60736c7323e4d7c70e92636517fde77419bc73fefac9165a8`). Comparator được nghiệm thu khi khóa baseline trả `comparable=true`, không có mismatch, cho ba run này.

| Danh tính | BEFORE | Ứng viên AFTER | Diễn giải |
| --- | --- | --- | --- |
| Protocol baseline SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Giữ nguyên | Bất biến bắt buộc |
| Application source SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | `780193d86361833453c771c74174de83f9b55c0b` | Treatment G5-07 đã nghiệm thu |
| Application JAR SHA-256 | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` | Artifact G5-07 đã nghiệm thu |
| Repository SHA | `4418a8dd76192f6da3437968d9d8a31a4566e72b` | `72a8addab67774dc2eba07e44765fe7a01f2cd20` lúc đóng gói | Metadata provenance; cây executable/build vẫn khớp frozen source |

SHA-256 của G6-01 bundle manifest là `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`. Cả 21 file đã đối chiếu trực tiếp kích thước và SHA-256. JAR trong bundle và bản bảo quản G5-07 đều khớp [freeze manifest](../G5-07/CODE_FREEZE_MANIFEST.json). Các danh tính frozen source trong manifest phân giải đúng full source SHA. Nhánh hiện tại không khác source đó ở executable/build input. Build log thành công gốc và provenance khớp; JAR không được rebuild.

## Đối chiếu file và protocol

Hai bundle có cùng 21 đường dẫn. Đúng 18 file giống bytes: 17 file benchmark kit và `schema.sql`. Chỉ `application.jar`, `build/build-provenance.json` và `build/maven-build.txt` khác, tương ứng treatment ứng dụng đã nghiệm thu. Không phát hiện drift configuration, workload, schema hoặc harness.

| Khóa tĩnh | SHA-256 chung của BEFORE và AFTER | Xác minh |
| --- | --- | --- |
| Schema | `287a0b47c078386182ff1ccc691c7ab2d908e30fb0c578531d9e56f4ee7aa870` | Bundle khớp frozen source |
| Configuration | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` | Toàn bộ bytes JSON khớp |
| Hash tổng hợp workload source | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` | Tính lại từ AFTER kit |
| W1 | `50e0e4386d5561d3c405a5a0ee33f9d9a3ac9846727bbdd360a67460285c739b` | Bytes giống nhau |
| W2 | `8d491590d16176a4a506cc9c938b1a8aadfadce67807f3d054ca2ce9252a6969` | Bytes giống nhau |
| W3 | `00e1cc114bb1992b17c2d8483b5b8e05de13de92421f47bfd8f3d64bdd3a2d11` | Bytes giống nhau |
| Dataset runtime kỳ vọng | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` | Đã ghi khóa; chưa đo dataset AFTER |

Configuration JSON không đổi giữ tham số runtime BEFORE, thời lượng và tốc độ workload, phiên bản kỳ vọng Java 21.0.13 / MySQL 8.4.13 / k6 0.55.2 và checksum package/library libaio. Các khóa này khớp toolchain đã đo ở run BEFORE được chọn. JAR G5-07 được build bằng Oracle JDK 21.0.12; đây là build provenance, không phải phiên bản Java runtime Kaggle. Không thể suy ra hash binary runtime từ lần build đó.

## Chọn comparator và các khác biệt được phép

Intel baseline đã nghiệm thu dùng `benchmarks/phase2/kaggle/compare_manifests.py` trong repository. Git blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c` giống nhau ở commit khóa baseline `5f5e0d03e6815523e65f321c0f00d1f4b89fb042` và nhánh hiện tại; SHA-256 file là `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba`. Notebook official, runtime trong repository, comparator, configuration, profiles và workloads không đổi so với commit khóa baseline.

Comparator đối chiếu 30 trường: phần cứng, runtime toolchain, configuration, workload và dataset. Nó cho phép host-visible `MemTotal` lệch tối đa 1 MiB nhưng yêu cầu cgroup memory limit khớp tuyệt đối. Nó chỉ bỏ phần đường dẫn executable riêng từng run đứng trước kết quả MySQL `Ver`; nội dung phiên bản và hash binary `mysqld` vẫn phải khớp. Source/JAR SHA được báo cáo như cặp treatment, không bắt BEFORE và AFTER giống nhau. Source và JAR khác nhau là treatment đã nghiệm thu; run ID, thời điểm và repository SHA là provenance, không phải khóa comparability.

**Finding kế thừa của comparator.** Bản comparator lịch sử trong G2 bundle đã khóa bytes có SHA-256 `b43a75b5725f40cb6e5e78140f6aa9766059e6693936ba0b3595171b1cb320f4`. Khi áp dụng cho ba run BEFORE đã nghiệm thu, bản này báo sai ba mismatch: 4.096 byte `MemTotal` ở run 2 và đường dẫn MySQL riêng của run 2/3. Bản comparator mới hơn trong repository đã được dùng khi nghiệm thu BEFORE và phải dùng để phân loại AFTER sau này. AFTER bundle giữ bản lịch sử để bảo toàn khóa 18/18 file. Finding này không chặn smoke G6-03; dùng comparator lịch sử để phân loại Intel cuối cùng sẽ là blocker.

## Gate runtime và mức sẵn sàng

Hai trong 30 trường so sánh đã được xác minh tĩnh: `locks.configuration_sha256` và `locks.workload_source_sha256`. Hai mươi tám trường còn lại cần run manifest AFTER thực tế trên Kaggle: 16 trường phần cứng, 11 trường runtime toolchain và checksum dataset đã tạo. Runtime còn phải xác minh JAR/bundle manifest sau chuyển giao, bytes toolchain portable và libaio thực tế, hash dataset initial/reset, fingerprint Intel CPU/cgroup/OS/kernel/image và kết quả comparator official phù hợp. Chưa trường nào trong nhóm này được ghi PASS. [COMPATIBILITY_EVIDENCE.json](COMPATIBILITY_EVIDENCE.json) liệt kê từng trường chờ kiểm chứng và fingerprint BEFORE đã khóa.

Ứng viên bundle **sẵn sàng về kỹ thuật để chuyển giao và kiểm tra bằng smoke G6-03**: không có blocker tĩnh về khóa hoặc provenance. Dependency gate quy trình còn mở: G6-01 `IN_PROGRESS` chờ review và G6-02 `IN_PROGRESS` cho đến khi đủ acceptance/workflow. Báo cáo này chưa cho phép ghi một run AFTER là Intel-comparable hoặc bắt đầu official benchmark.
