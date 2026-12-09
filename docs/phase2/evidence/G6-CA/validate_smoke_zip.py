"""Xác minh ZIP evidence smoke G6-CA tải từ Kaggle mà không chạy benchmark.

Cách dùng: python validate_smoke_zip.py EVIDENCE.zip --output SMOKE_RUNTIME_REVIEW.json
Dùng comparator G2.5 đã được duyệt để đối chiếu run manifest trong ZIP. Hash
của bộ dữ liệu smoke dự kiến khác hash của bộ dữ liệu BEFORE profile standard.
"""

import argparse
import csv
import hashlib
import io
import json
import runpy
import subprocess
import zipfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
BASELINE = REPO / "docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json"
G601 = REPO / "docs/phase2/evidence/G6-CA/BUNDLE_RECORD.json"
COMPARATOR = REPO / "benchmarks/phase2/kaggle/compare_manifests.py"
BASELINE_LOCK_COMMIT = "5f5e0d03e6815523e65f321c0f00d1f4b89fb042"
APPROVED_BLOB = "b46b9e38481a9f4d69e1038abe7df6a889985f1c"
APPROVED_COMPARATOR_SHA256 = "92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba"


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(*args):
    result = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8", check=True)
    return result.stdout.strip()


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def archived_json(archive, name):
    return json.loads(archive.read(name))


def inspect(zip_path):
    check(sha_file(COMPARATOR) == APPROVED_COMPARATOR_SHA256, "Comparator SHA-256 is not the G2.5 approved version")
    for revision in (BASELINE_LOCK_COMMIT, "HEAD"):
        check(git("rev-parse", f"{revision}:benchmarks/phase2/kaggle/compare_manifests.py") == APPROVED_BLOB,
              f"Comparator Git blob differs at {revision}")
    comparison = runpy.run_path(str(COMPARATOR))["compare_documents"]
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    g601 = json.loads(G601.read_text(encoding="utf-8"))
    bundle_manifest = json.loads((G601.parent / "BUNDLE_MANIFEST.json").read_text(encoding="utf-8"))
    static = json.loads((G601.parent / "STATIC_COMPATIBILITY.json").read_text(encoding="utf-8"))
    with zipfile.ZipFile(REPO / baseline["run_traceability"][0]["evidence_path"]) as before_archive:
        before_manifest = archived_json(before_archive, "manifest/run-manifest.json")
    with zipfile.ZipFile(zip_path) as archive:
        check(archive.testzip() is None, "Smoke evidence ZIP CRC failed")
        names = archive.namelist()
        check(len(names) == len(set(names)), "Duplicate ZIP member names")
        lines = archive.read("SHA256SUMS.txt").decode("ascii").splitlines()
        hashes = {}
        for line in lines:
            expected, name = line.split("  ", 1)
            check(name not in hashes and sha_bytes(archive.read(name)) == expected,
                  f"Evidence checksum mismatch: {name}")
            hashes[name] = expected
        check(set(hashes) == set(names) - {"SHA256SUMS.txt"}, "Evidence checksum inventory incomplete")
        result = archived_json(archive, "smoke-result.json")
        manifest = archived_json(archive, "manifest/run-manifest.json")
        bundled_manifest_sha = sha_bytes(archive.read("environment/bundle-manifest.json"))
        source = manifest.get("source", {})
        locks = manifest.get("locks", {})
        treatment_ok = (
            source.get("application_sha") == g601["source_sha"]
            and source.get("application_jar_sha256") == g601["jar_sha256"]
            and source.get("protocol_baseline_sha") == before_manifest["source"]["protocol_baseline_sha"]
            and source.get("repository_sha") == bundle_manifest["repository_sha"]
            and bundled_manifest_sha == g601["bundle_manifest_sha256"]
        )
        config_workload_ok = (
            locks.get("configuration_sha256") == static["configuration_sha256"]
            and locks.get("workload_source_sha256") == static["workload_source_sha256"]
        )
        initial = archived_json(archive, "dataset/initial.json")
        post = archived_json(archive, "dataset/post-workloads.json")
        reset = archived_json(archive, "dataset/after-reset.json")
        dataset_ok = (
            initial.get("validation_phase") == reset.get("validation_phase") == "initial"
            and post.get("validation_phase") == "post_workload"
            and all(item.get("all_invariants_pass") is True for item in (initial, post, reset))
            and initial.get("overall_sha256") == reset.get("overall_sha256") == result.get("initial_dataset_sha256")
            and result.get("reset_dataset_sha256") == result.get("initial_dataset_sha256") == locks.get("dataset_sha256")
            and result.get("reset_matches_initial") is True
        )
        w1 = archived_json(archive, "w1/validation.json")
        w2 = archived_json(archive, "w2/validation.json")
        w3 = archived_json(archive, "w3/validation.json")
        w3_raw = archived_json(archive, "w3/result.json")
        scenarios = w3_raw.get("scenarios", {})
        w3_shape_ok = all(
            isinstance(item.get("rounds"), list) and len(item["rounds"]) == 2
            and all(isinstance(row.get("responses"), list) and len(row["responses"]) == 2
                    and isinstance(row.get("after"), dict) and isinstance(row.get("violations"), list)
                    for row in item["rounds"])
            for item in scenarios.values()
        )
        raw_k6_ok = bool(archive.read("w1/raw.json")) and bool(archive.read("w2/raw.json"))
        workload_ok = (
            w1.get("workload") == "W1" and w1.get("checks") == w1.get("requests") == 6
            and w1.get("http_failure_rate") == 0 and w1.get("unexpected_responses") == 0
            and w2.get("workload") == "W2" and w2.get("checks") == w2.get("requests") == 8
            and w2.get("http_failure_rate") == 0 and w2.get("unexpected_responses") == 0
            and w3.get("harness_valid") is True and w3_raw.get("rounds_per_scenario") == 2
            and set(scenarios) == {"same_food_checkout", "same_cart_checkout", "admin_stock_vs_checkout"}
            and w3_shape_ok and raw_k6_ok
        )
        telemetry = {}
        for phase in ("w1", "w2", "w3"):
            rows = list(csv.DictReader(io.StringIO(archive.read(f"{phase}/resources.tsv").decode()), delimiter="\t"))
            labels = {row.get("label") for row in rows}
            try:
                cpu_rss = all(float(row["process_cpu_percent"]) >= 0 and int(row["rss_bytes"]) >= 0 for row in rows)
            except (KeyError, TypeError, ValueError):
                cpu_rss = False
            io_unavailable = any(row.get("read_bytes") == "NA" or row.get("write_bytes") == "NA" for row in rows)
            sidecar = f"{phase}/resources.unavailable.jsonl"
            telemetry[phase] = {"sample_rows": len(rows), "labels": sorted(x for x in labels if x),
                                "cpu_rss_complete": cpu_rss, "io_unavailable_with_sidecar": not io_unavailable or (sidecar in names and bool(archive.read(sidecar)))}
        telemetry_ok = all(item["sample_rows"] >= 3 and set(item["labels"]) == {"backend", "mysql", "driver"}
                           and item["cpu_rss_complete"] and item["io_unavailable_with_sidecar"] for item in telemetry.values())
        required_logs = ("logs/gc.log", "logs/backend.log", "logs/mysql-server/mysql.log",
                         "database/before-w1.txt", "database/after-w1.txt", "database/after-w2.txt", "database/after-w3.txt")
        logs_ok = all(name in names and bool(archive.read(name)) for name in required_logs)
        cleanup = result.get("cleanup", {})
        cleanup_ok = (cleanup.get("success") is True and cleanup.get("backend_stopped") is True
                      and cleanup.get("mysql_stopped") is True and cleanup.get("runtime_secret_removed") is True
                      and not cleanup.get("errors") and result.get("secret_scan_violations") == [])
        comparator_result = comparison([before_manifest, manifest])
        non_dataset_mismatches = [item for item in comparator_result["mismatches"] if item["field"] != "locks.dataset_sha256"]
        smoke_pass = (result.get("status") == "PASS" and result.get("official_benchmark") is False
                      and result.get("profile") == "smoke" and treatment_ok and config_workload_ok
                      and dataset_ok and workload_ok and telemetry_ok and logs_ok and cleanup_ok)
    return {
        "task": "G6-CA", "evidence_zip_path": str(zip_path.resolve()), "evidence_zip_sha256": sha_file(zip_path),
        "approved_comparator_blob": APPROVED_BLOB, "approved_comparator_sha256": APPROVED_COMPARATOR_SHA256,
        "run_id": manifest.get("run_id"), "smoke_status": result.get("status"), "smoke_evidence_pass": smoke_pass,
        "zip_crc_and_checksum_entries_verified": len(hashes), "frozen_treatment_match": treatment_ok,
        "configuration_workload_match": config_workload_ok, "smoke_dataset_reset_invariants_pass": dataset_ok,
        "w1_w2_w3_harness_pass": workload_ok, "telemetry": telemetry, "telemetry_pass": telemetry_ok,
        "database_jvm_logs_present": logs_ok, "cleanup_secret_scan_pass": cleanup_ok,
        "w3_violation_rounds": w3.get("violation_rounds"), "w3_server_error_rounds": w3.get("server_error_rounds"),
        "before_intel_comparator_result_on_smoke_manifest": comparator_result,
        "non_dataset_comparator_mismatches": non_dataset_mismatches,
        "note": "The smoke profile dataset is intentionally different from the official standard dataset; this comparison is a fingerprint preflight, not an official AFTER classification.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence_zip", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        record = inspect(args.evidence_zip)
    except Exception as exc:
        record = {"task": "G6-CA", "evidence_zip_path": str(args.evidence_zip.resolve()),
                  "smoke_evidence_pass": False, "validation_error": f"{type(exc).__name__}: {exc}"}
    encoded = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded)
    return 0 if record["smoke_evidence_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
