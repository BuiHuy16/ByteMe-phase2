# G5-05 Docker and contract verification

**08/12/2026 (Asia/Saigon): technical PASS; formal status IN_PROGRESS.** Owner Bùi Công Huy; reviewer Nguyễn Văn Huy Hoàng. Tested integrated commit `4571318cfcd17a217cae60bbd326750b0a5e0930` (PR #13 merge). Production/test trees are `2f000eb414c4c45ebfb005a3cccbec3402535811` / `167368709a9d6fe477ff49284044a46ac8fc46b6`, unchanged from the prior G5 run. No G5-01…04 tests were rerun.

## Execution and results

- Isolated Compose project `byteme-g505-20261208`, backend `127.0.0.1:18085`, MySQL `127.0.0.1:13385`; `docker compose up --build -d` exit 0. MySQL health check passed and backend started as nonroot user `10001:10001`. [Build/start log](compose-up.log), [container state](compose-ps.json), [backend log tail](backend-tail.log).
- Focused [smoke procedure](smoke.py) returned **16/16 PASS**: public Food/readiness 200, Swagger 200, protected Cart and unlisted API anonymous 401, invalid Bearer on public Food 401. The served OpenAPI YAML matched the source byte for byte, parsed as 18 operations, documented 409 for register/order and `CONCURRENT_UPDATE` for order contention, with public register and protected order security entries. A disposable registration returned 201; duplicate returned `409 ACCOUNT_CONFLICT` and `Cache-Control: no-store`. [Raw assertions](smoke-results.json). This is a focused deployment smoke, not another G5-02 272-check run or a live induced no-wait contention campaign; the latter was verified in G5-03.
- `docker compose -p byteme-g505-20261208 down -v --remove-orphans` exit 0. No project containers, volumes or networks remained; fixture database was destroyed with the dedicated volume. [Teardown log](compose-down.log), [cleanup record](cleanup.json). No unrelated container was stopped.
- [Provenance](provenance.json) records Docker 29.9.1, backend/MySQL image IDs, built application JAR SHA-256 `4d561c09bc9ddd11358d858a175302cbbe608dae74a2a41c9f5e965b3ce70dbd`, source/tree IDs and tracked config hashes. Config hashes matched after execution; no production/test/config file changed. JWT keys were generated in ignored `.local/`, copied only to the read-only container mount, and no key bytes or credential values were archived. Evidence scan found no PEM header, default DB password, or Bearer JWT marker.

The first key-generation command created the key files but exited nonzero while printing Vietnamese text under the host's legacy console encoding. Repeating with `PYTHONIOENCODING=utf-8` confirmed the existing pair and copied it for Compose. This was an environment output-encoding incident before Docker execution, not an application failure or a discarded verification run.

## Acceptance disposition

Docker build/start, readiness, focused API/security smoke, served OpenAPI conflict contract, cleanup and no tracked config/secret drift **PASS** on the stated source. G5-05 remains `IN_PROGRESS` until this evidence and tracker update pass commit/push/PR review per `GIT_WORKFLOW.md`. This run does not perform G5-06 fix/retest or G5-07 Code Freeze.
