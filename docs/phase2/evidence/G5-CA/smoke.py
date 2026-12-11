"""Kiểm tra smoke Docker/API/OpenAPI trong phạm vi G5-CA; không in thông tin đăng nhập."""
import hashlib
import json
import secrets
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[4]
base = "http://127.0.0.1:18086"
checks = []


def request(method, path, body=None, bearer=None):
    headers = {"Content-Type": "application/json"}
    if bearer is not None:
        headers["Authorization"] = "Bearer " + bearer
    payload = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(base + path, data=payload, headers=headers, method=method)
    try:
        response = urllib.request.urlopen(req, timeout=15)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        data = response.read()
        return response.status, dict(response.headers), data


def record(name, passed, actual):
    checks.append({"name": name, "pass": bool(passed), "actual": actual})


for attempt in range(30):
    try:
        status, _, _ = request("GET", "/api/foods")
        if status == 200:
            break
    except (OSError, TimeoutError):
        pass
    time.sleep(2)
else:
    status = None
record("backend_readiness_public_food", status == 200, status)

for name, path, bearer, expected in [
    ("protected_cart_anonymous", "/api/cart", None, 401),
    ("protected_unlisted_anonymous", "/api/g505-unlisted", None, 401),
    ("public_food_invalid_bearer", "/api/foods", "invalid-g505-token", 401),
]:
    code, _, _ = request("GET", path, bearer=bearer)
    record(name, code == expected, code)

code, _, _ = request("GET", "/swagger-ui/index.html")
record("swagger_ui", code == 200, code)

code, _, served = request("GET", "/openapi.yaml")
local = (root / "src/main/resources/static/openapi.yaml").read_bytes()
record("openapi_served", code == 200, code)
record("openapi_matches_source", served == local, hashlib.sha256(served).hexdigest())
spec = yaml.safe_load(served)
paths = spec.get("paths", {})
operations = sum(1 for value in paths.values() for method in value if method.lower() in {"get", "post", "put", "patch", "delete"})
record("openapi_18_operations", operations == 18, operations)
register = paths["/api/auth/register"]["post"]
orders = paths["/api/orders"]["post"]
record("openapi_register_conflict_409", "409" in register["responses"], sorted(register["responses"]))
record("openapi_order_conflict_409", "409" in orders["responses"], sorted(orders["responses"]))
record("openapi_concurrent_update_semantics", "CONCURRENT_UPDATE" in orders.get("description", "") and "CONCURRENT_UPDATE" in spec["info"]["description"], True)
record("openapi_protected_order", orders.get("security") == [{"bearerAuth": []}], orders.get("security"))
record("openapi_public_register", register.get("security") == [], register.get("security"))

unique = secrets.token_hex(5)
body = {
    "fullName": "G505 disposable",
    "email": f"g505-{unique}@example.test",
    "phone": "09" + str(secrets.randbelow(100000000)).zfill(8),
    "password": "G505!" + secrets.token_urlsafe(12),
}
body["confirmPassword"] = body["password"]
code, _, _ = request("POST", "/api/auth/register", body=body)
record("register_fixture", code == 201, code)
code, headers, data = request("POST", "/api/auth/register", body=body)
try:
    error_code = json.loads(data).get("code")
except (ValueError, AttributeError):
    error_code = None
record("duplicate_account_409", code == 409 and error_code == "ACCOUNT_CONFLICT", {"status": code, "code": error_code})
record("conflict_no_store", "no-store" in headers.get("Cache-Control", "").lower(), headers.get("Cache-Control"))

result = {"source_sha": "778395f288bf47a2e5c1a0e6674346190cfc5afd", "base_url": base,
          "checks": checks, "passed": sum(x["pass"] for x in checks), "failed": sum(not x["pass"] for x in checks)}
out = Path(__file__).with_name("smoke-results.json")
out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"G5-CA smoke: {result['passed']} passed, {result['failed']} failed; {out}")
sys.exit(1 if result["failed"] else 0)
