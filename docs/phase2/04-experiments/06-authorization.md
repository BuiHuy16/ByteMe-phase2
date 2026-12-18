# Kiểm chứng chính sách phân quyền

Bài kiểm tra tập trung vào rủi ro một đường dẫn nằm ngoài mọi quy tắc phân quyền được cho qua chỉ vì người gọi đã xác thực. [Cấu hình hiện tại](../../../src/main/java/org/example/config/SecurityConfiguration.java) giữ các quy tắc công khai và theo vai trò, sau đó từ chối mọi yêu cầu chưa khớp bằng `denyAll`. `publicAuth` chỉ bao hai đường dẫn đăng ký và lấy token. JWT không hợp lệ có thể bị trả 401 trước khi xét quyền công khai, còn API công khai vẫn cho phép yêu cầu không có token.

## Bằng chứng trước và sau cải tiến

Phép kiểm đăng ký controller cho `GET /phase2-unlisted/probe`, một đường dẫn nằm ngoài toàn bộ mẫu phân quyền hiện có. Khi chuỗi bảo vệ còn kết thúc bằng `authenticated()`, cả ba vai trò đã xác thực đi tới controller và nhận 200. Sau khi đổi thành `denyAll`, các yêu cầu này nhận 403 và controller không được gọi. Khách chưa xác thực vẫn nhận 401.

| Người gọi | HTTP trước | Số lần vào controller trước | HTTP sau | Số lần vào controller sau | Bản ghi JSON |
|---|---:|---:|---:|---:|---|
| Chưa xác thực | 401 | 0 | 401 | 0 | [Trước](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-cases/2026-12-01T08-14-58.423063495Z-17349cf5-dbb6-45ef-9612-e4bebba0bbbb/D-UNLISTED-ANONYMOUS-2f63158b-e865-4642-9d07-a2956eec35a7.json) · [Sau](../evidence/records/g5-20261206T082051Z-6df3d9/raw/2026-12-06T08-24-42.372970216Z-b57f0f84-37f8-4d92-9cf2-1a5cbbe3cc65/D-UNLISTED-ANONYMOUS-5413b2a8-fad3-42e2-a01e-1f959ec04e07.json) |
| Khách hàng | 200 | 1 | 403 | 0 | [Trước](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-cases/2026-12-01T08-14-58.423063495Z-17349cf5-dbb6-45ef-9612-e4bebba0bbbb/D-UNLISTED-CUSTOMER-c1301af9-d03f-48cd-8d70-9bf15310e196.json) · [Sau](../evidence/records/g5-20261206T082051Z-6df3d9/raw/2026-12-06T08-24-42.372970216Z-b57f0f84-37f8-4d92-9cf2-1a5cbbe3cc65/D-UNLISTED-CUSTOMER-6451e453-a534-490d-8517-46ec97eb3db3.json) |
| Nhân viên | 200 | 1 | 403 | 0 | [Trước](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-cases/2026-12-01T08-14-58.423063495Z-17349cf5-dbb6-45ef-9612-e4bebba0bbbb/D-UNLISTED-EMPLOYEE-137567d8-8319-45a9-ad25-6b2e7f82b5b7.json) · [Sau](../evidence/records/g5-20261206T082051Z-6df3d9/raw/2026-12-06T08-24-42.372970216Z-b57f0f84-37f8-4d92-9cf2-1a5cbbe3cc65/D-UNLISTED-EMPLOYEE-e92b5953-cf97-44c1-b21b-8649080b2d7e.json) |
| Quản trị viên | 200 | 1 | 403 | 0 | [Trước](https://github.com/BuiHuy16/ByteMe-phase2/blob/1c2fedc4f1a29df194f57752d4920dae5ecbfe55/docs/huyhoang/Evidence/implementation-20261201T080424Z/D01-01-targeted-cases/2026-12-01T08-14-58.423063495Z-17349cf5-dbb6-45ef-9612-e4bebba0bbbb/D-UNLISTED-ADMIN-22034c98-1723-4b5b-8801-f233fea75913.json) · [Sau](../evidence/records/g5-20261206T082051Z-6df3d9/raw/2026-12-06T08-24-42.372970216Z-b57f0f84-37f8-4d92-9cf2-1a5cbbe3cc65/D-UNLISTED-ADMIN-c8390d29-de61-4a61-8f40-7955b3a3043a.json) |

Các bản ghi trước kiểm chuỗi bảo vệ trước khi áp dụng thay đổi phân quyền, các bản ghi sau thuộc lần kiểm tích hợp. Bộ đếm controller xác nhận điểm chặn nằm ở bộ lọc bảo mật.

## Hồi quy và phạm vi kiểm chứng

| Phép kiểm | Kỳ vọng và quan sát |
|---|---|
| 18 thao tác × bốn loại người gọi: chưa xác thực, khách hàng, nhân viên, quản trị viên | [Bộ kiểm phân quyền](../../../src/test/java/org/example/FailClosedAuthorizationTest.java) kiểm 72 tổ hợp vai trò và mã phản hồi; các đường dẫn hiện có giữ nguyên chính sách. |
| Đường dẫn thử đã đăng ký và nằm ngoài các matcher | Người gọi đã xác thực nhận 403, người chưa xác thực nhận 401, bộ đếm số lần vào controller bằng 0. Việc đăng ký controller và kiểm bộ đếm giúp xác định chính xác yêu cầu bị chặn trước controller. |
| Quyền sở hữu và hợp đồng lỗi | Kiểm thử xác thực và đơn hàng tiếp tục kiểm quyền sở hữu ở tầng nghiệp vụ và controller, mã 401/403 cùng yêu cầu không lưu phản hồi vào bộ nhớ đệm. |

Phép kiểm MockMvc dùng chuỗi lọc phân quyền và controller thật, nhưng mô phỏng service, bộ giải mã JWT và bộ giới hạn đăng nhập. Ma trận kiểm quyết định cho phép hoặc từ chối, hợp đồng lỗi và việc yêu cầu có tới controller hay không. Kiểm thử hộp đen gửi HTTP tới ứng dụng đang chạy trên Compose, dùng token do ứng dụng cấp và dữ liệu thử trong MySQL. Các ca quyền sở hữu kiểm phạm vi dữ liệu qua tầng nghiệp vụ, ngoài kết quả cho phép truy cập đường dẫn. [Mã kiểm thử hộp đen](../../../scripts/test-endpoints.py).

[Hồ sơ kiểm tích hợp](../evidence/G5-07/ACCEPTANCE_REVIEW.md) ghi 82/82 phép kiểm bảo mật, gồm 72/72 trường hợp trong ma trận 18 thao tác × bốn loại người gọi. [Kiểm thử API qua HTTP](../evidence/G5-02/SUMMARY.md) đạt 72/72 trường hợp phân quyền trong tổng 272/272 phép kiểm hộp đen, với bốn yêu cầu tới đường dẫn nằm ngoài các matcher bị từ chối đúng mã 401/403. Hai tổng 82 và 272 thuộc hai bộ kiểm khác nhau.

**Phạm vi từ chối mặc định.** Cấu hình hiện tại vẫn dùng các mẫu đường dẫn rộng (`wildcard`), chẳng hạn `GET /api/foods/**` công khai, `/api/cart/**` dành cho khách hàng và `GET /api/orders/**` dành cho khách hàng hoặc nhân viên. Endpoint mới khớp các mẫu này sẽ kế thừa quyền tương ứng. Ví dụ, nếu thêm `GET /api/foods/internal/report`, yêu cầu sẽ khớp mẫu GET công khai hiện có. `denyAll` áp dụng khi yêu cầu không khớp bất kỳ quy tắc nào trước đó. Khi mở rộng API, cần xét cả phương thức HTTP, mẫu đường dẫn và quyền kế thừa, rồi kiểm thử chính sách dự kiến cho endpoint mới. Kết quả trên chỉ xác nhận phạm vi đường dẫn và dữ liệu đã kiểm.
