# Quy tắc đánh giá bổ sung C4 trước official AFTER

**Quyết định của Huy trong phiên làm việc ngày 08/12/2026:** chấp nhận diễn giải C4 theo cặp HTTP outcome và trạng thái DB. Đây là quy tắc đọc evidence bổ sung cho cả BEFORE và AFTER, không sửa harness, benchmark protocol, baseline đã khóa hoặc ngưỡng nghiệm thu ADR-001/QAS-A2 **0/45 invariant violation và 0 server-error round**. Không ghi nhận approval của Hoàng.

## Phạm vi và dữ liệu đầu vào

Áp dụng cùng một quy tắc cho từng vòng `admin_stock_vs_checkout` trong ba run Intel BEFORE đã khóa và mọi run AFTER đủ điều kiện. Fixture C4 hiện có: stock ban đầu 10, customer checkout số lượng 3, admin gán stock tuyệt đối 20. Với mỗi vòng, đọc **raw** `before`, hai `responses` (checkout là actor 1, admin là actor 2), `after`, `violations` và `server_error_rounds` từ `w3/result.json`; đối chiếu manifest, checksum ZIP, fixture và khả năng so sánh của run trước khi đưa vào mẫu chính thức. Client barrier không chứng minh transaction overlap bên trong DB; không nâng mức kết luận vượt evidence.

| Checkout / admin | Trạng thái DB hợp lệ cho fixture này | Kết luận bổ sung |
| --- | --- | --- |
| `201` / `200` | Một order commit số lượng 3, cart đã dùng rỗng; stock 17 nếu admin commit trước checkout, hoặc 20 nếu checkout commit trước admin | Hợp lệ khi toàn bộ trạng thái khớp; stock 7 là lost admin update thực sự. |
| `201` / `409 CONCURRENT_UPDATE` | Một order commit số lượng 3, cart rỗng, stock 7; admin không commit phép gán 20 | Conflict hợp lệ; stock 7 không phải `NON_SERIALIZABLE_FINAL_STOCK`. |
| `409 CONCURRENT_UPDATE` / `200` | Không có order mới, cart còn số lượng 3, stock 20 | Conflict hợp lệ; checkout không commit. |
| Cả hai thất bại, có 5xx, response không thuộc hợp đồng, hoặc DB không khớp actor đã commit | Không tự suy diễn kết quả hợp lệ | Giữ finding; phân loại lỗi server riêng; kiểm tra nguyên nhân và bằng chứng. |

Kết luận cần dựa đồng thời vào status/code, order và số lượng đã commit, cart và stock sau khi hai request hoàn tất. Nếu thiếu response, fixture, trạng thái DB hoặc tính hợp lệ của run, ghi `INCONCLUSIVE`/`INVALID` theo đúng quy tắc run hiện hành và giữ toàn bộ raw evidence; không loại vòng có vi phạm thật khỏi mẫu. Không dùng riêng phép kiểm tra stock để bỏ qua lỗi khác. HTTP 5xx vẫn tính vào ngưỡng server-error riêng. Không đổi số vòng 15/run, tối thiểu ba run Intel hợp lệ, hoặc tiêu chí 0/45.

## Đối chiếu trước khi xem official AFTER

| Evidence đã khóa | Raw C4 do harness ghi | Kết quả theo quy tắc bổ sung |
| --- | ---: | --- |
| Intel BEFORE `g25-before-20261121T103301Z` | 12/15 violation | 12/15 vi phạm thực: cả 12 là checkout `201`, admin `200`, stock 7; ba vòng còn lại stock 20 hợp lệ. |
| Intel BEFORE `g25-before-20261121T145826Z` | 12/15 violation | 12/15 vi phạm thực cùng cặp success và stock 7; ba vòng còn lại stock 20 hợp lệ. |
| Intel BEFORE `g25-before-20261121T151926Z` | 13/15 violation | 13/15 vi phạm thực cùng cặp success và stock 7; hai vòng còn lại stock 20 hợp lệ. |
| **Tổng Intel BEFORE** | **37/45 violation** | **37/45 vi phạm thực**; không thay baseline đã công bố. |
| G6-03 AFTER smoke, vòng C4-1 | 1 violation `NON_SERIALIZABLE_FINAL_STOCK` | Checkout `201`, admin `409 CONCURRENT_UPDATE`, stock 7, một order commit số lượng 3, cart rỗng: **false positive của nhãn stock**. |
| G6-03 AFTER smoke, vòng C4-2 | 0 violation | Checkout `409`, admin `200`, stock 20, không có order mới, cart còn một mục: hợp lệ. |

Đối chiếu BEFORE dùng ba ZIP trong [baseline Intel đã khóa](../g2.5/2026-11-21/before-baseline-intel.json); đối chiếu smoke dùng [ZIP G6-03](g603-after-smoke-20261208T141856Z-evidence.zip) có SHA-256 `01cd67c9eae22a4bf9e9f2f4a7fbdb6ebd9f5b21ba45ad5c625d2f83b42ddb5c`. [ADR-001/QAS-A2](../../03_ARCHITECTURE_DECISIONS.md) cho phép một request conflict rõ ràng; [G4-A plan](../../implementation/G4-A_CONCURRENCY.md) yêu cầu final stock theo thứ tự tuần tự hoặc một caller `409`; [G5 C4 fixture](../../../huyhoang/G5/02_CONCURRENCY_VERIFICATION_PLAN.md) ghi cụ thể hai tổ hợp conflict và trạng thái cuối.

## Cách công bố kết quả official

Giữ nguyên ZIP, `w3/result.json`, `w3/validation.json`, `violation_rounds`, `SHA256SUMS.txt` và baseline aggregate. Trong báo cáo official, trình bày **hai cột riêng**: số violation theo harness gốc và số vi phạm bất biến sau đối chiếu outcome/DB theo quy tắc này; chỉ ra từng run/round có phân định khác, cặp response, trạng thái DB và lý do. Áp dụng quy tắc cho BEFORE và AFTER bằng cùng tiêu chuẩn, không sửa raw count hoặc diễn giải lại threshold. Một smoke run hai vòng không đóng tiêu chí official 0/45. Quy tắc cần được review cùng G6-01/02/03 trước khi quan sát các run official AFTER để tránh phân loại hậu nghiệm.
