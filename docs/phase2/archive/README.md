# Chỉ mục tài liệu và artifact lịch sử

## Nguồn hồ sơ yêu cầu, quyết định và nghiệm thu

- [Khảo sát yêu cầu ban đầu](https://github.com/BuiHuy16/ByteMe-phase2/blob/174310518405a426555cc99d34724da5f235cbbb/docs/phase2/00_REQUIREMENTS_AND_BASELINE.md) ghi căn cứ trích xuất yêu cầu và giới hạn của phép đo Phase 1.
- [Quyết định kiến trúc gốc](https://github.com/BuiHuy16/ByteMe-phase2/blob/174310518405a426555cc99d34724da5f235cbbb/docs/phase2/03_ARCHITECTURE_DECISIONS.md) giữ nguyên bốn ADR, ngưỡng đánh giá, phụ lục khóa giỏ và các chi tiết triển khai đã ghi tại thời điểm quyết định. Commit này còn giữ đường dẫn cũ được hai báo cáo bằng chứng tham chiếu.
- [Trạng thái nghiệm thu ngày 13/12/2026](../evidence/acceptance-status.md) dẫn các hồ sơ quyết định theo thời điểm. Bảng ghi việc xem xét còn mở, riêng kết quả kỹ thuật được trình bày trong [báo cáo thực nghiệm](../04-experiments/README.md).

## Bản nháp kiến trúc và vấn đáp đã rời cây hiện hành

Năm bản nháp Phase 2 dưới đây đã có nội dung chính được tiếp nhận vào [kiến trúc](../03-architecture/05-improved-architecture.md), [thực nghiệm](../04-experiments/README.md) và kịch bản vấn đáp local trong `chore/defense/` (được Git ignore). Các đường dẫn cũ được truy xuất tại commit `c75371012edc51282ef03512fb2184808457b497`; SHA-256 là của **Git blob** ở commit này, không phải bản checkout có thể đổi dòng LF/CRLF. Ma trận truy vết và các hồ sơ nghiệm thu cũ nằm trong archive ngoài repository, có thể khôi phục theo đường dẫn gốc để xem toàn văn.

| Đường dẫn gốc | Byte | SHA-256 Git blob | Nội dung tiếp nhận |
|---|---:|---|---|
| `docs/huyhoang/G7/01_ARCHITECTURE_IMPROVEMENT_REPORT.md` | 38.451 | `52b891d89203ba66cee6cb5254dbea8b8aca228a2a5afab85a9c42c05b0f4098` | [Thiết kế cải tiến](../03-architecture/05-improved-architecture.md) và [đánh giá](../04-experiments/11-before-after-evaluation.md). |
| `docs/huyhoang/G7/02_ARCHITECTURE_DIAGRAMS.md` | 12.182 | `3bc80510a45fd0fdaa072db3542dddc1c345ba44aa86603fdbc7ad72ccf6282a` | [Sơ đồ](../03-architecture/06-diagrams.md). |
| `docs/huyhoang/G7/04_QUALITY_ATTRIBUTE_ASSESSMENT.md` | 11.766 | `4a27103c052ef10df3131f588daa370837442226bc41acd8b999ed03ffdccd85` | [Truy vết yêu cầu](../03-architecture/07-traceability.md), [đánh giá trước/sau](../04-experiments/11-before-after-evaluation.md). |
| `docs/huyhoang/G7/05_DEMO_SCRIPT.md` | 23.523 | `09ddd3d6f539c82de7a2cf89c5b46685222cd826407415557d72ef3fffe2b990` | `chore/defense/demo.md` chỉ lưu local. |
| `docs/huyhoang/G7/06_DEFENSE_QA.md` | 22.036 | `f5e88122352248e67b88c11da9322621bb77f590fa597917d7b139494c9c048a` | `chore/defense/questions-and-answers.md` chỉ lưu local. |

Hướng dẫn giao việc cũ `docs/huyhoang/07_CODING_EXECUTION_PLAYBOOK.md` cũng đã rời cây hiện hành: bản tại commit `e4035b5907e5b1585b10183b5a399d8fafc899a1`, 40.864 byte, SHA-256 Git blob `a99bc7d56c33d1edc334a7d807bdf6927beff157d6201fb607888723cc19a670`. Nhật ký triển khai và prompt cũ thuộc gói hồ sơ nội bộ đã lưu; validator lịch sử muốn chạy lại phải khôi phục nguyên cấu trúc từ archive, không sửa manifest hoặc checksum cũ.

## Archive hồ sơ nội bộ Phase 2

Bản lưu ngoài repository nằm trong thư mục `ByteMe-phase2-internal-archive/` ở cạnh checkout tại máy tạo gói; thư mục này có thể được chuyển đến vị trí khác. Nó gồm `docs-huyhoang-working-tree.zip` (1.692 file, 18.229.230 byte trước nén) và `phase2-internal-working-tree.zip` (21 file, 540.814 byte trước nén). Hai ZIP giữ **đường dẫn gốc**; các manifest cùng thư mục ghi `path`, `bytes`, `sha256` từng file. Sau khi chuyển archive sang máy khác, giải nén tại root của một checkout tạm, rồi kiểm từng file bằng manifest; không cần đường dẫn tuyệt đối của máy tạo gói. Không giải nén đè lên cây bàn giao nếu không cần chạy validator lịch sử. Với file đã xóa trước khi tạo archive, dùng commit cố định nêu ở bảng trên hoặc các hàng cũ bên dưới. Các hồ sơ nghiệm thu cần cho báo cáo đã được giữ nguyên byte trong [evidence công bố](../evidence/records/).

| File archive ngoài repository | SHA-256 |
|---|---|
| `docs-huyhoang-working-tree.zip` | `7ecdfe347c01ecaba00cd5709d0b594cbfcaf45232e31bc8e7c02b256d1d8324` |
| `docs-huyhoang-manifest.json` | `00e9c0a8e66bc9bd93e265a45983d992f051712bfae718d28fad74dbe87bcdb1` |
| `phase2-internal-working-tree.zip` | `da59eb91579d3bbc1b297ee30f4d9cb61aeb6dacead23652e8041caab5714b06` |
| `phase2-internal-manifest.json` | `0a7c05640c097fafc66a68942518af5bfb5474e31f5b8a93dbe86d027e899505` |

Các file đã bỏ khỏi cây hiện hành vẫn khôi phục được từ commit `1c2fedc4f1a29df194f57752d4920dae5ecbfe55`. Dùng `git show <commit>:<đường-dẫn-gốc>` rồi đối chiếu SHA-256 **blob Git** ở bảng dưới; không cần sao chép toàn văn vào thư mục này. File đã checkout trên Windows từng dùng CRLF nên có kích thước và SHA khác blob LF; bảng ghi byte của blob để lệnh khôi phục kiểm được chính xác. Việc bỏ khỏi cây làm việc không xóa blob khỏi lịch sử Git. Các liên kết còn dùng trong tài liệu cũ đã trỏ tới blob cố định ở commit trên.

| Đường dẫn gốc đã loại | Byte | SHA-256 | Lý do |
|---|---:|---|---|
| `G4D_IMPLEMENTATION_CONTEXT_REPORT.md` | 159.138 | `16cd32b9b273d564cd922d7cfd6ff448fa72fcffbfa1d0c4bd12595e27b89981` | Snapshot triển khai cũ đặt ở root; kiến trúc, phân quyền và hồ sơ kiểm mới đã thay phần trình bày. |
| `docs/huyhoang/FINAL_DOCUMENTATION_COMPLETION_REPORT.md` | 56.388 | `d9308cc8cdffce897c1f6ce09176ba737a0db6b12ab8304cfc6f09c3460ac22f` | Báo cáo tiến độ và trạng thái tại thời điểm cũ, không còn là nguồn nghiệm thu hiện tại. |
| `docs/huyhoang/REMAINING_WORK_AND_EXECUTION_PROMPTS.md` | 37.620 | `2863b137d8e859cb0bc95722c04c5e6f40f8989b9f167ea7bfc14ed42c609a9c` | Danh sách việc và prompt theo kế hoạch đã được tracker/hồ sơ quản lý hiện tại thay thế. |
| `docs/huyhoang/02_CURRENT_STATE_AND_GAP_ANALYSIS.md` | 93.528 | `bb0c4ad41e36916cd827c635a8bb51094061ea6076330ec9864c86cdb7e91c4d` | Ảnh chụp hiện trạng cũ; nội dung kỹ thuật đã được hợp nhất vào khảo sát hệ thống mới. |
| `docs/huyhoang/03_TASK_DEPENDENCY_AND_CRITICAL_PATH.md` | 18.760 | `9ad5d7a8f4980e9ee2e69b4819a6f896be781c69f931082c0fb26dd4a447bc3a` | Lịch phụ thuộc cũ; tracker giữ phụ thuộc và trạng thái hiện hành. |
| `docs/huyhoang/04_RISK_AND_BLOCKER_REGISTER.md` | 35.199 | `0d44bb8779226f11872250cbbff103d816a7a4c1a2cf010e6740f4337ab9cac3` | Sổ rủi ro tại checkpoint cũ; vấn đề còn mở được ghi trong hồ sơ quản lý mới. |
| `package-lock.json` | 85 | `c7b809fe58caa87b1c4c708d3028779b94fe2d4129a880aa289da4d0d86f78a2` | Lockfile npm rỗng; không có `package.json`, npm workflow hoặc consumer được tìm thấy. |

Khôi phục bằng công cụ Git ở chế độ byte rồi tính SHA-256 trên nội dung blob; tránh dùng chuyển hướng văn bản của PowerShell vì có thể đổi encoding. Các tài liệu quản lý/review khác đã chuyển vào archive ngoài repository; những liên kết tới chúng trong báo cáo hiện hành dùng bản evidence công bố hoặc permalink commit.

## Bundle Kaggle đã chuyển ra archive ngoài repository

[Chỉ mục checksum có thể chuyển máy](g24k-files.json) ghi 134 đường dẫn tương đối, kích thước, SHA-256 từng file và commit nguồn. Khi chuyển archive sang máy khác, đối chiếu các file trong thư mục `kaggle/` với chỉ mục này; không cần dùng đường dẫn tuyệt đối ghi trong metadata của bản archive gốc.

Bảy cây Dataset và năm ZIP dưới đây đã rời cây hiện hành. Tại máy tạo archive, bản sao kiểm chứng nằm ở `D:\projects\main projects\ByteMe-phase2-G24K-archive\kaggle\`; bản gốc di chuyển nguyên vẹn nằm ở `...\originals\kaggle\`. File `archive-manifest.json` tại **gốc thư mục archive** có SHA-256 `a16815ee2962c6d184ab7ec3e2783898674da5d6638c58ff5402051d96b5ac8d`. Các giá trị `files[].path` trong manifest là đường dẫn **tương đối với gốc archive**, nên có thể chuyển cả thư mục sang máy khác và kiểm lại 134 file, 770.445.061 byte mà không dùng `source_root`/`archive_root` tuyệt đối trong metadata. Cột SHA bên dưới cho cây Dataset là hash của `bundle-manifest.json`, không phải hash cả thư mục.

| Đường dẫn cây Dataset | File | Byte | SHA-256 manifest |
|---|---:|---:|---|
| `kaggle/dataset-g24k` | 18 | 67.189.402 | `ffe76ee59d3ba4c343acc23bf50375e8f5b60d11278b9c1e3b9e61ac22e0e0af` |
| `kaggle/dataset-g24k-final` | 18 | 67.190.321 | `42e5570b35a7eb988d87a494746750d9cd79b45ed8af15833a2f47498a35e492` |
| `kaggle/dataset-g24k-nonroot-20261121-c` | 18 | 67.197.470 | `c33b0a6da7d69d4c6dc337a6319a0e312c0ca49f8c7dd618cc2d1c16effda54c` |
| `kaggle/dataset-g24k-nonroot-acceptance-20261121` | 18 | 67.200.045 | `166eab9cae95fd8f3d9b58e6bd2b6dd847f084a0d51b7e4c4a44d46fbe280c22` |
| `kaggle/dataset-g24k-pathfix-20261121` | 18 | 67.201.913 | `7a0a5997d965c84083a8060c6922b1f2ab8a7e18f873449d23884215579d3565` |
| `kaggle/dataset-g24k-proc-io-20261121` | 20 | 67.224.066 | `58bbeb3805f6fdbe2adf75908186e69cd4b002c4d491ed7bbf12c8b324d7f0b5` |
| `kaggle/dataset-g24k-sampler-lifecycle-20261121` | 19 | 67.213.573 | `72df4b7fa6672a6b3ef9e341986f6f284200af6d63bc43d6a3478c55b31e3a23` |

| Đường dẫn ZIP | Byte | SHA-256 |
|---|---:|---|
| `kaggle/byteme-g24k-nonroot-20261121.zip` | 60.003.357 | `c214301c8a04cc2cd9f92969e7041baf2315cb9e2edbcd03f1ebf82704aba9e3` |
| `kaggle/byteme-g24k-nonroot-acceptance-20261121.zip` | 60.003.699 | `bd47c1670f6162911e23165a95668f772e93ccfbcb12fdc6d886421b0b5857ab` |
| `kaggle/byteme-g24k-pathfix-20261121.zip` | 60.003.942 | `cd8aa01004e919b3daf3f69b8b4e326df8ddb7aefff8ba4528413ad184e924b4` |
| `kaggle/byteme-g24k-proc-io-20261121.zip` | 60.010.420 | `3b737c8d1d16ad79b4f60d2d69414d2b7cf34f61727b6700dc66d83bc15c2831` |
| `kaggle/byteme-g24k-sampler-lifecycle-20261121.zip` | 60.006.853 | `faa85ba1af9f78994f8a97f9670e5d68b661914e67a7fdb4406d9b9135f50d9c` |

Khi cần tái lập smoke lịch sử, lấy đúng bundle theo manifest từ archive, kiểm checksum rồi gắn làm Kaggle Dataset; không sửa notebook hay JSON evidence để đổi đường dẫn cũ. Nếu không có archive ngoài repository, các path gốc có thể khôi phục từ commit `1c2fedc4f1a29df194f57752d4920dae5ecbfe55` bằng Git. JAR và ZIP nhị phân khớp byte với blob Git; file văn bản có thể đổi byte do chuyển LF/CRLF khi checkout, nên **không** dùng SHA của bản archive để xác nhận từng file văn bản vừa khôi phục từ Git. Muốn có đúng byte của toàn bộ bundle đã dùng, cần chuyển nguyên thư mục archive và kiểm `files[].sha256` trong manifest. `prepare_bundle.ps1` chỉ dùng `dataset-g24k` làm **output mặc định** và từ chối ghi đè output đã tồn tại, nên việc chuyển bản lịch sử không làm thiếu input của script. Các JSON artifact verification lưu đường dẫn ZIP Windows cũ như một mốc lịch sử; dùng manifest archive để tìm ZIP tương ứng. [Bộ xác minh lịch sử](../evidence/records/g5-20261206T082051Z-6df3d9/analysis/tools/g5-validate-package.py) đọc `docs/huyhoang/G5/08_EXECUTION_PROMPTS.md` theo đường dẫn gốc, còn [hash giao thức](../evidence/records/g5-20261206T082051Z-6df3d9/source/g5-protocol-hashes.json) giữ nội dung byte cũ. Muốn chạy lại validator ấy phải khôi phục đúng cấu trúc từ archive trước. [Evidence smoke Kaggle](../evidence/g2.4-k/2026-11-21/ACCEPTANCE.md) và [hướng dẫn tái lập hiện hành](../06-guides/04-benchmark-reproduction.md) giữ ranh giới giữa lịch sử và benchmark chính thức.
