"""Kiểm tra tĩnh khả năng so sánh của ứng viên G6-CA; không chạy bundle."""
import hashlib
import json
import runpy
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def main():
    record = read(EVIDENCE / "BUNDLE_RECORD.json")
    bundle = Path(record["bundle_path"])
    after = read(bundle / "bundle-manifest.json")
    baseline = read(REPO / "docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json")
    comparator_path = REPO / "benchmarks/phase2/kaggle/compare_manifests.py"
    comparator = runpy.run_path(str(comparator_path))
    before_runs, before_bundles = [], []
    for row in baseline["run_traceability"]:
        archive = REPO / row["evidence_path"]
        require(sha(archive) == row["evidence_sha256"], "BEFORE ZIP checksum drift")
        with zipfile.ZipFile(archive) as z:
            before_runs.append(json.loads(z.read("manifest/run-manifest.json")))
            before_bundles.append(json.loads(z.read("environment/bundle-manifest.json")))
    require(len(before_runs) == 3 and all(x == before_bundles[0] for x in before_bundles), "Intel BEFORE group drift")
    comparison = comparator["compare_documents"](before_runs)
    require(comparison["comparable"] and not comparison["mismatches"], "Approved comparator rejects Intel BEFORE")
    before = before_bundles[0]
    require(sha(bundle / "bundle-manifest.json") == record["bundle_manifest_sha256"], "Bundle manifest drift")
    require(sha(EVIDENCE / "BUNDLE_MANIFEST.json") == record["bundle_manifest_sha256"], "Evidence manifest drift")
    require(after["schema_version"] == before["schema_version"] == 2, "Bundle schema drift")
    require(after["protocol_baseline_sha"] == before["protocol_baseline_sha"], "Protocol baseline drift")
    bfiles = {e["path"]: e for e in before["files"]}
    afiles = {e["path"]: e for e in after["files"]}
    require(len(bfiles) == len(afiles) == 21 and bfiles.keys() == afiles.keys(), "Bundle inventory drift")
    for entry in after["files"]:
        p = bundle / entry["path"]
        require(p.is_file() and sha(p) == entry["sha256"] and p.stat().st_size == entry["bytes"], f"Bundle file drift: {p}")
    changed = sorted(p for p in bfiles if (bfiles[p]["sha256"], bfiles[p]["bytes"]) != (afiles[p]["sha256"], afiles[p]["bytes"]))
    require(changed == ["application.jar", "build/build-provenance.json", "build/maven-build.txt"], f"Unapproved change: {changed}")
    config = "benchmark-kit/benchmarks/phase2/kaggle/configuration-lock.json"
    locks = before_runs[0]["locks"]
    require(afiles[config]["sha256"] == locks["configuration_sha256"], "Configuration lock drift")
    require(sha(REPO / "src/main/resources/db/schema.sql") == afiles["schema.sql"]["sha256"], "Source schema drift")
    root = bundle / "benchmark-kit/benchmarks/phase2"
    h = hashlib.sha256()
    for p in sorted(root.rglob("*"), key=lambda x: x.relative_to(root).as_posix()):
        if p.is_file():
            h.update(p.relative_to(root).as_posix().encode())
            h.update(bytes.fromhex(sha(p)))
    require(h.hexdigest() == locks["workload_source_sha256"], "Workload lock drift")
    g5 = read(REPO / "docs/phase2/evidence/G5-CA/574910d8f1f11c6100c225fd4fa6961e831b81e2/CODE_FREEZE_CANDIDATE_MANIFEST.json")
    require(after["application_sha"] == g5["application_source_sha"], "Application SHA drift")
    require(after["application_jar_sha256"] == sha(bundle / "application.jar") == g5["candidate_jar"]["sha256"], "JAR drift")
    result = {
        "task": "G6-CA", "result": "STATIC_COMPATIBILITY_PASS_RUNTIME_PENDING",
        "candidate_source_sha": after["application_sha"], "candidate_jar_sha256": after["application_jar_sha256"],
        "bundle_manifest_sha256": record["bundle_manifest_sha256"],
        "approved_comparator_sha256": sha(comparator_path),
        "intel_before_runs": [r["run_id"] for r in baseline["run_traceability"]],
        "intel_before_comparable": True, "bundle_files_verified": 21,
        "unchanged_protocol_schema_files": 18, "changed_files": changed,
        "configuration_sha256": locks["configuration_sha256"],
        "workload_source_sha256": locks["workload_source_sha256"],
        "dataset_sha256_expected": locks["dataset_sha256"],
        "static_comparison_fields_verified": ["locks.configuration_sha256", "locks.workload_source_sha256"],
        "runtime_comparison_fields_pending": [x for x in comparator["COMPARISON_FIELDS"] if x not in ("locks.configuration_sha256", "locks.workload_source_sha256")],
        "after_runtime_manifest_available": False, "kaggle_smoke_executed": False,
        "official_benchmark_executed": False,
    }
    (EVIDENCE / "STATIC_COMPATIBILITY.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": result["result"], "verified": 21, "unchanged": 18, "runtime_pending": len(result["runtime_comparison_fields_pending"])}))

if __name__ == "__main__":
    main()
