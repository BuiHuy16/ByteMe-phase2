# G6-01 — Chuẩn bị AFTER bundle

Hoàn tất chuẩn bị kỹ thuật ngày 08/12/2026. Bundle nằm tại
`D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-01\after-bundle-780193d86361833453c771c74174de83f9b55c0b`.
JAR 66.985.480 byte được giữ ngoài Git. Trước khi đóng gói, nhánh workstream
`test/g6-benchmark-after` đã đồng bộ với `origin/main` tại
`72a8addab67774dc2eba07e44765fe7a01f2cd20`.

## Source và artifact

- Frozen source G5-07 của ứng dụng: `780193d86361833453c771c74174de83f9b55c0b`.
- SHA-256 của JAR đã bảo quản trước và sau khi sao chép: `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, khớp [Code Freeze manifest](../G5-07/CODE_FREEZE_MANIFEST.json) đã nghiệm thu.
- Các executable và build input được Git theo dõi tại HEAD giống frozen source; không có thay đổi local ở các input này. `build/build-provenance.json` ghi lệnh build G5-07 gốc, thời điểm, exit code, hash cây source, đường dẫn artifact đã bảo quản và hash build log. JAR không được rebuild.
- [BUNDLE_MANIFEST.json](BUNDLE_MANIFEST.json) liệt kê đủ 21 file AFTER cùng SHA-256 và số byte của từng file. SHA-256 của manifest: `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`.

## Các khóa protocol G2 BEFORE

Bundle G2 làm mẫu được ghi trong run Intel BEFORE hợp lệ
`g25-before-20261121T103301Z`; SHA-256 của evidence ZIP là
`7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17`.
Manifest mẫu khớp manifest lưu trong run đó. Cả 21 file mẫu đã được xác minh
trước khi sao chép. Mười bảy file benchmark kit và `schema.sql` được sao chép
nguyên bytes, rồi kiểm tra lại sau đóng gói. Chỉ `application.jar`,
`build/build-provenance.json` và `build/maven-build.txt` khác BEFORE.

| Khóa | SHA-256 |
| --- | --- |
| Commit protocol baseline | `510f6415b6af535ceec77213f0b0c7d5082123f7` |
| Schema | `287a0b47c078386182ff1ccc691c7ab2d908e30fb0c578531d9e56f4ee7aa870` |
| Configuration | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` |
| Hash tổng hợp workload source | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` |
| W1 | `50e0e4386d5561d3c405a5a0ee33f9d9a3ac9846727bbdd360a67460285c739b` |
| W2 | `8d491590d16176a4a506cc9c938b1a8aadfadce67807f3d054ca2ce9252a6969` |
| W3 | `00e1cc114bb1992b17c2d8483b5b8e05de13de92421f47bfd8f3d64bdd3a2d11` |
| Dataset runtime kỳ vọng theo BEFORE | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` |

Configuration lock được sao chép cũng giữ nguyên phiên bản toolchain, checksum
offline dependency, tham số workload, cấu hình runtime và ngưỡng validation của
BEFORE. Checksum dataset kỳ vọng lấy từ evidence BEFORE đã khóa. Bước chuẩn bị
này chưa tạo hoặc đo dataset AFTER; danh tính dataset runtime, toolchain và khả
năng so sánh với nhóm Intel cần kiểm chứng ở G6-02/G6-03. Bundle này là ứng viên
cho các gate đó, chưa phải kết quả benchmark.

## Xác minh và trạng thái quy trình

`package_after.py` đã xác minh frozen JAR và build log, ZIP/manifest BEFORE
chính thức, hash của 21 file đầu vào, cây source/build, hash tổng hợp workload,
hash của 21 file đầu ra và JAR sau sao chép. Không chạy test, build JAR, smoke
hay official benchmark. [BUNDLE_RECORD.json](BUNDLE_RECORD.json) ghi kết quả
dạng máy đọc được; `SHA256SUMS.txt` liệt kê toàn bộ hash đầu ra.

G6-01 đã chuẩn bị xong về kỹ thuật. Tracker giữ `IN_PROGRESS` cho đến khi
deliverable được commit, push và review theo `GIT_WORKFLOW.md`; tại thời điểm
lập bản ghi này, các hành động đó chưa được yêu cầu. Khi chuyển bundle ngoài
repository sang Kaggle, phải giữ nguyên bytes và đối chiếu lại manifest.
