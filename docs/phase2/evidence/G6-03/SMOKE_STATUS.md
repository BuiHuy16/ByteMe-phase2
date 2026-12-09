# G6-03 — Chuẩn bị AFTER smoke và trạng thái runtime

**Kết quả hiện tại: local preflight PASS; Kaggle AFTER smoke PASS về kỹ thuật.** [ZIP gốc](g603-after-smoke-20261208T141856Z-evidence.zip) có SHA-256 `01cd67c9eae22a4bf9e9f2f4a7fbdb6ebd9f5b21ba45ad5c625d2f83b42ddb5c`, khớp giá trị Kaggle. [Validator](SMOKE_RUNTIME_REVIEW.json) xác minh đủ 42 entry và các gate smoke. Xem [review runtime](RUNTIME_ACCEPTANCE_REVIEW.md) để phân biệt PASS smoke với finding C4 và điều kiện official AFTER. Formal review chung G6-01/02/03 vẫn đang chờ.

## Danh tính và xác minh local

- Workstream: `test/g6-benchmark-after`; HEAD tại thời điểm chuẩn bị: `9eb173b3d304f9642962f0616040beb862d71dad`.
- G6-01 AFTER bundle: `D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-01\after-bundle-780193d86361833453c771c74174de83f9b55c0b`. SHA-256 manifest là `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`; đã kiểm tra lại 21 file được liệt kê và tổng số 22 file vật lý.
- Frozen source SHA: `780193d86361833453c771c74174de83f9b55c0b`. SHA-256 của JAR đã bảo quản và JAR trong bundle: `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`. Hash schema, configuration và file W1/W2/W3 khớp G6-02. Không rebuild hoặc thay đổi artifact.
- Comparator G2.5 được nghiệm thu khi khóa nhóm Intel BEFORE là `benchmarks/phase2/kaggle/compare_manifests.py`. Git blob tại cả commit khóa baseline `5f5e0d03e6815523e65f321c0f00d1f4b89fb042` và nhánh hiện tại là `b46b9e38481a9f4d69e1038abe7df6a889985f1c`; SHA-256 file là `92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba`. Dùng bản này để đối chiếu fingerprint sau run. Comparator cũ trong bundle đã khóa bytes được giữ cho provenance và không dùng để phân loại Intel cuối cùng.
- [LOCAL_PREFLIGHT.json](LOCAL_PREFLIGHT.json) ghi các kiểm tra trên. [Notebook AFTER smoke](../../../../kaggle/script/byteme_phase2_g603_after_smoke.ipynb) xuất phát từ notebook smoke G2 không đổi, có năm code cell biên dịch được, gọi `session.run_smoke()` một lần và không gọi `run_official()`.

## Hướng dẫn chạy smoke trên Kaggle

1. Chuyển nguyên G6-01 AFTER bundle thành một Kaggle Dataset **private**. Giữ cấu trúc thư mục và manifest; không chạy G2 bundle builder vì script đó gọi Maven. Notebook kiểm tra manifest, frozen source, JAR và checksum configuration tại `/kaggle/input`; bước bootstrap G2 kiểm tra lại từng file trong bundle.
2. Gắn Toolchain Dataset portable đã khóa với Java 21.0.13, MySQL 8.4.13, k6 0.55.2 và `libaio1t64_0.3.113-6build1.1_amd64.deb` (SHA-256 `433212b33e26d424605c01cec1de33b63f2cc12870987b4cb7b3625baba66a19`). Chỉ gắn một AFTER bundle, không gắn BEFORE bundle. Không cần cơ sở dữ liệu dùng chung hoặc credentials.
3. Upload `kaggle/script/byteme_phase2_g603_after_smoke.ipynb`. Chọn Kaggle CPU (Accelerator `None`), tắt Internet, mở session mới và chọn **Run All**. Entry point benchmark duy nhất là `run_smoke()` với profile G2 `smoke`; đây không phải official standard run.
4. Tải ZIP gốc `g603-after-smoke-...-evidence.zip` dù smoke `FAIL`. Ghi SHA-256 của ZIP. Trước khi chấp nhận `status=PASS`, notebook kiểm tra ZIP CRC, mọi dòng trong `SHA256SUMS.txt`, frozen source/JAR và danh tính configuration.
5. Tại repository, chạy:

   ```powershell
   python docs/phase2/evidence/G6-03/validate_smoke_zip.py '<downloaded-evidence.zip>' --output docs/phase2/evidence/G6-03/SMOKE_RUNTIME_REVIEW.json
   ```

   Giữ ZIP gốc và JSON review. Validator xác minh Git blob của comparator đã nghiệm thu, chạy comparator với manifest Intel BEFORE được chọn và báo mọi mismatch. Nó xác minh check/request W1/W2, số vòng harness W3, bất biến dataset initial/post/reset, CPU/RSS và I/O sidecar, log DB/JVM, cleanup, quét secret và tính toàn vẹn ZIP.

Validator đã được kiểm tra với ZIP smoke PASS G2 lưu trữ làm tham chiếu: 41 dòng checksum, W1/W2/W3, reset, telemetry và cleanup đều được xác minh; ZIP lịch sử đó bị loại đúng khi xem là kết quả AFTER vì source/JAR và configuration khác. Xem [VALIDATOR_REFERENCE_CHECK.json](VALIDATOR_REFERENCE_CHECK.json). Kiểm tra tham chiếu này không tạo kết quả runtime AFTER.

Fixture smoke dùng profile `smoke`, còn checksum dataset official BEFORE `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` thuộc profile `standard`. Vì vậy, so manifest **smoke** với manifest official BEFORE sẽ có mismatch `locks.dataset_sha256` như dự kiến. Smoke yêu cầu hash initial và reset của chính nó khớp nhau và mọi bất biến đều PASS. Mismatch phần cứng/toolchain được ghi làm cảnh báo về điều kiện cho official Intel sau này; smoke PASS không đồng nghĩa official AFTER run có thể so sánh.

## Trạng thái nghiệm thu và blocker

| Gate G6-03 | Trạng thái |
| --- | --- |
| Frozen source/JAR, danh sách file bundle, khóa schema/config/workload | PASS tại local |
| Notebook smoke G2 và danh tính comparator đã nghiệm thu | PASS tại local |
| Thực thi W1/W2/W3 và xác minh harness | PASS trên Kaggle; W3 có finding C4 cần phân định riêng |
| Bất biến dataset initial/post/reset | PASS trên Kaggle với smoke fixture |
| Telemetry CPU/RSS, I/O sidecar, JVM và DB | PASS trên Kaggle |
| Cleanup backend/MySQL/secret và quét secret | PASS trên Kaggle |
| Checksum/CRC/danh sách file của evidence ZIP tải về | PASS, 42/42 entry và SHA-256 ZIP khớp Kaggle |
| Fingerprint phần cứng/toolchain Intel so với BEFORE | PASS cho 27 trường runtime; checksum dataset standard còn chờ official session |

Workspace local không có Kaggle input mount, Kaggle CLI hoặc credential đã cấu hình; evidence ZIP Kaggle được tải về đã thay thế blocker runtime trước đây. Task giữ `IN_PROGRESS` để chờ formal review G6-01/02/03 và Git workflow. Finding C4 cần disposition trước khi dùng kết quả W3 để đánh giá official correctness. Chưa bắt đầu G6-04.
