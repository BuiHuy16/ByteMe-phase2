# Thiết kế default-deny

> **Actual D implementation:** D branch terminal denyAll and79cases PASS; existing32 regressionPASS. Full D standalone has1 known Auth-scope fixture failure among169tests; no security weakening to hide it. [D05-owned patch](../Evidence/deferred-20261201T103453Z/D05-owned-auth-blocks.patch) grants authentication only to the two JSON/global-error fixture routes in a test-only chain; separate FailClosedAuthorizationTest still uses production chains and denies all roles on registered unlisted route. [Detached C+D full](../Evidence/deferred-20261201T103453Z/D06-CD-full-regression.json):187PASS; includes actual C architecture/Auth source. Shared patch awaits correct C integration base,not copied into D feature prematurely. [Ledger](../IMPLEMENTATION_EXECUTION_LOG.md) separates local proof,review deferred and official integration.

> **Hardening01/12/2026:** source SHA main không đổi; [readiness hiện hành](../05_IMPLEMENTATION_READINESS_GATE.md), [runtime/preflight mới](../Evidence/PREFLIGHT_EXECUTION_REPORT.md). Metadata30/11 và nhận định “khảo sát30/11” là lịch sử; không dùng chúng thay kết quả hardening hoặc official tracker.

> 30/11/2026 · main `b10fbe6c7706f525ee5ef47a4c79fe71b0cbc72c` · Hoàng owner / Huy reviewer.
> Task: G4-D-02, G4-D-04. OBSERVED source; PLANNED tests/design; runtime AFTER PENDING.
> Chuẩn: [ADR-004](../../phase2/03_ARCHITECTURE_DECISIONS.md), [approved plan D](../../phase2/implementation/G4-D_FAIL_CLOSED_AUTHORIZATION.md).

## Thay đổi production duy nhất — PLANNED

Trong `SecurityConfiguration.protectedApi`, đổi terminal `.anyRequest().authenticated()` thành `.anyRequest().denyAll()`. Giữ matcher order, public Auth chain/path semantics, Food GET nuances, exact role assignments, JWT converter/decoder, entryPoint/deniedHandler và response schema.

```mermaid
flowchart TD
    Req["Request"] --> Auth{"Existing Auth path?"}
    Auth -->|"yes"| Permit["publicAuth permitAll + existing filters"]
    Auth -->|"no"| Match{"Existing explicit public/role matcher?"}
    Match -->|"yes"| Eval["Evaluate original policy"]
    Match -->|"no"| Deny["denyAll before controller"]
    Eval --> Allow{"Allowed?"}
    Allow -->|"yes"| Ctrl["Controller/service"]
    Allow -->|"no"| Error["401 anonymous / 403 valid wrong role"]
    Deny --> Error
```

## Security boundary cần chứng minh

Unlisted controller chỉ ở test source, có invocation counter; endpoint registered trong test application context thật, không chỉ request tới nonexistent route404. Anonymous401 UNAUTHENTICATED; valid CUSTOMER/EMPLOYEE/ADMIN403 FORBIDDEN; invocation0 cho mọi caller. Nếu counter>0 hoặc route không registered thì proof không đạt. Không thêm production allow-list/matcher cho synthetic route.

## Phân biệt allow qua security và business success

18×4 role matrix dùng valid input và mock service trả DTO hợp lệ để expected caller đi qua security và đến boundary đã mock. 400 do JSON sai không chứng minh request allowed. Wrong-role/anonymous assert no interactions. Existing business ownership/transition/validation vẫn giữ ở tests hiện có, không mở D sang service refactor.

## Risks/open issues

DenyAll làm scope-check test cũ mất mục đích JSON/error nếu chỉ đổi expected200→403; cần test-only security setup riêng cho test cũ, tách context khỏi fail-closed proof. Invalid bearer trên public Food vẫn có thể401 qua protected chain; Auth chain behavior khác vì không resource-server filter — giữ nuance baseline, không chuẩn hóa trong D.

## Checklist sử dụng

- [ ] Kiểm tra đủ dependencies và không sửa C-owned persistence blocks.
- [ ] Attach matrix/boundary/header evidence cùng application SHA.
- [ ] Reviewer xác nhận current policy giữ nguyên; không đánh DONE từ docs.

## Hardening 01/12 — security contract và stop conditions

Production change vẫn chỉ terminal fallback, không signature mới. D-02 transaction/database side effects N/A; allowed requests giữ DTO/status/error contracts và service ownership checks. Failure handling: nếu explicit row mất quyền/public route bị401/403 mới, NO-GO, preserve case/source/log, kiểm matcher/context; không thêm broad permitAll hoặc synthetic production matcher để xanh.

401=authentication thiếu/hỏng ở protected chain, có Bearer challenge và no-store;403=valid authentication bị policy từ chối, no-store, existing custom handler không tự hứa WWW-Authenticate challenge cho403. Assert exact existing response behavior từ source/current regression, không “chuẩn hóa” invalid bearer trên publicAuth/Food theo cùng một rule. PublicAuth có chain riêng không resource-server converter; public Food thuộc protected chain vẫn đi JWT filter nếu có bearer hỏng.

Test-only chain cho scope-check JSON purpose phải confined to Auth regression context. Synthetic probe/boundary suite dùng actual production chains và assert không có permissive test chain import. Any security setup làm authenticated fallback proof pass nhờ bypass filters là HARNESS_FAILURE, không security PASS.

## Residual boundary limit cần nêu khi review/demo

`denyAll` terminal chỉ áp dụng request không match **bất kỳ** explicit matcher nào. Route mới nằm dưới wildcard hiện hữu như GET `/api/foods/**` hoặc `/api/cart/**` vẫn kế thừa policy wildcard đó, không tự bị chặn chỉ vì thiếu matcher exact path. Vì approved D giữ nguyên wildcard, không thu hẹp chúng trong implementation này và không claim mọi endpoint mới quên exact matcher đều403. Synthetic probe ngoài toàn bộ wildcard chứng minh đúng terminal fallback; broader route-registration governance là residual limitation, không mở scope production change.
