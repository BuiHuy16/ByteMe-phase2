# G5-02 — Black-box API verification

- Ngày kiểm chứng: 04/12/2026 (UTC+07).
- Integrated source SHA: `2e1d54b1daedc2babb0fef9b64d557f4df8852cb` (`main` và nhánh kiểm chứng `test/huy-g5` cùng SHA trước khi thêm evidence).
- Môi trường: Docker Compose project riêng `byteme-g502-20261204`, backend `127.0.0.1:18082`, MySQL `127.0.0.1:13382`; image build từ source SHA trên, không chạy test Maven.
- Lệnh: `python -X utf8 scripts/test-endpoints.py` với `COMPOSE_PROJECT_NAME`, `BYTEME_BASE_URL`, `BYTEME_SOURCE_SHA` trỏ tới stack trên.
- Raw result: [black-box-results.json](black-box-results.json); console log: [black-box-run.log](black-box-run.log). Không lưu JWT hoặc mật khẩu trong evidence.

## Kết quả

| Phạm vi | Kết quả |
|---|---:|
| Harness hiện có: infrastructure, Auth, Food, Cart, Order, checkout failures, Auth rate limit | 195/195 PASS |
| G5-02 role matrix: 18 endpoint patterns × anonymous/CUSTOMER/EMPLOYEE/ADMIN | 72/72 PASS |
| Unlisted route: anonymous 401; ba role có token 403 | 4/4 PASS |
| Cleanup fixture: row counts bảy bảng và tổng stock trước/sau trùng nhau | 1/1 PASS |
| **Tổng** | **272/272 PASS; 0 fail; fatal=null** |

Các luồng success/error hiện có của cả 18 endpoint được harness kiểm tra; probe bổ sung xác nhận role policy trên 72 tổ hợp. Với mutation route được phép, probe dùng input không tạo dữ liệu và xác nhận business response sau security; các success mutation đã được harness kiểm tra riêng. Mỗi denial xác nhận HTTP 401/403, `ApiError.code`, `path`, `Cache-Control: no-store`; 401 xác nhận thêm `WWW-Authenticate: Bearer`. Public Auth vẫn cho phép caller qua security. Duplicate email và phone đều trả `409 ACCOUNT_CONFLICT`; login, inactive account, malformed JSON và rate limit giữ contract.

Route `/phase2-unlisted/probe` bị từ chối qua live HTTP cho cả bốn caller. Proof controller invocation bằng 0 cho synthetic route đã được ghi ở G4-D; black-box run chỉ khẳng định HTTP denial, không suy diễn invocation count từ response.

Cleanup của run `api_test_d8eb2a78be0c`: trước và sau đều có 0 row ở `users`, `categories`, `foods`, `carts`, `cart_items`, `orders`, `order_items`; tổng stock đều 0. Compose project riêng đã được `down -v`, và không còn container thuộc project đó. Không phát hiện lỗi kỹ thuật hoặc API/authorization drift trong phạm vi G5-02.

## Trạng thái quy trình

Acceptance kỹ thuật G5-02 đạt trên source SHA nêu trên. Theo `GIT_WORKFLOW.md`, task chỉ chuyển `DONE` sau khi deliverable được commit/push và review; yêu cầu hiện tại cấm commit/push, nên tracker giữ `IN_PROGRESS` với evidence local sẵn cho review.
