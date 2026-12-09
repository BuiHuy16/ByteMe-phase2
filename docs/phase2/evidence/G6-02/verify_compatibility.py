"""Read-only G6-02 static comparison; writes evidence beside this script.

This does not modify the G6-01 bundle or execute a Kaggle run.
"""

import hashlib
import json
import runpy
import subprocess
import zipfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent
BASELINE = REPO / "docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json"
FREEZE = REPO / "docs/phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json"
G601 = REPO / "docs/phase2/evidence/G6-01/BUNDLE_RECORD.json"
APPROVED_COMPARATOR = REPO / "benchmarks/phase2/kaggle/compare_manifests.py"
BASELINE_LOCK_COMMIT = "5f5e0d03e6815523e65f321c0f00d1f4b89fb042"
EXECUTABLE_PATHS = ["src", "pom.xml", "compose.yaml", "Dockerfile", ".dockerignore", ".env.example", "scripts", ".mvn", "mvnw", "mvnw.cmd"]


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def git(*args, check=True):
    result = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if check and result.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    baseline = read_json(BASELINE)
    freeze = read_json(FREEZE)
    g601 = read_json(G601)
    bundle = Path(g601["bundle_path"])
    after = read_json(bundle / "bundle-manifest.json")
    provenance = read_json(bundle / "build/build-provenance.json")
    canonical = runpy.run_path(str(APPROVED_COMPARATOR))
    run_rows = baseline["run_traceability"]
    require(baseline["baseline"]["status"] == "LOCKED" and baseline["baseline"]["comparison_group"] == "kaggle-intel-xeon", "Wrong baseline selection")
    require(len(run_rows) == baseline["baseline"]["valid_runs"] == 3, "Expected three selected Intel runs")
    run_manifests = []
    before_manifests = []
    before_bundle_hashes = []
    for row in run_rows:
        archive = REPO / row["evidence_path"]
        require(sha(archive) == row["evidence_sha256"], f"BEFORE ZIP checksum mismatch: {row['run_id']}")
        with zipfile.ZipFile(archive) as zipped:
            run_manifests.append(json.loads(zipped.read("manifest/run-manifest.json")))
            bundle_bytes = zipped.read("environment/bundle-manifest.json")
            before_manifests.append(json.loads(bundle_bytes))
            before_bundle_hashes.append(hashlib.sha256(bundle_bytes).hexdigest())
    require(len(set(before_bundle_hashes)) == 1, "Selected BEFORE runs used different bundle manifests")
    before = before_manifests[0]
    baseline_comparison = canonical["compare_documents"](run_manifests)
    require(baseline_comparison["comparable"] and not baseline_comparison["mismatches"], "Approved comparator rejects selected BEFORE runs")
    require(after["schema_version"] == before["schema_version"] == 2, "Bundle schema mismatch")
    require(after["protocol_baseline_sha"] == before["protocol_baseline_sha"], "Protocol baseline mismatch")
    require(after["protocol_baseline_sha"] == run_manifests[0]["source"]["protocol_baseline_sha"], "Run protocol baseline mismatch")
    require(sha(bundle / "bundle-manifest.json") == g601["bundle_manifest_sha256"], "AFTER manifest checksum mismatch")
    require(sha(REPO / "docs/phase2/evidence/G6-01/BUNDLE_MANIFEST.json") == g601["bundle_manifest_sha256"], "G6-01 evidence manifest mismatch")
    before_files = {entry["path"]: entry for entry in before["files"]}
    after_files = {entry["path"]: entry for entry in after["files"]}
    require(len(before_files) == len(after_files) == 21 and before_files.keys() == after_files.keys(), "Bundle inventory changed")
    for entry in after["files"]:
        path = bundle / entry["path"]
        require(path.is_file() and sha(path) == entry["sha256"] and path.stat().st_size == entry["bytes"], f"AFTER file mismatch: {entry['path']}")
    changed = sorted(path for path in before_files if before_files[path]["sha256"] != after_files[path]["sha256"] or before_files[path]["bytes"] != after_files[path]["bytes"])
    expected_changed = ["application.jar", "build/build-provenance.json", "build/maven-build.txt"]
    require(changed == expected_changed, f"Unapproved bundle drift: {changed}")
    unchanged = sorted(set(before_files) - set(changed))
    require(len(unchanged) == 18, "Protocol/schema file count changed")
    frozen_source = freeze["selected_application_source_sha"]
    frozen_jar = freeze["jar"]["sha256"]
    require(after["application_sha"] == provenance["application_sha"] == frozen_source, "Frozen source identity mismatch")
    require(after["application_jar_sha256"] == provenance["jar_sha256"] == sha(bundle / "application.jar") == sha(Path(freeze["jar"]["preserved_copy_path"])) == frozen_jar, "Frozen JAR identity mismatch")
    require(provenance["build_exit_code"] == 0 and provenance["frozen_jar_reused_without_rebuild"] is True, "Build provenance mismatch")
    require(sha(bundle / "build/maven-build.txt") == freeze["build"]["log_sha256"], "Frozen build log mismatch")
    head = git("rev-parse", "HEAD").stdout.strip()
    require(git("diff", "--quiet", frozen_source, head, "--", *EXECUTABLE_PATHS, check=False).returncode == 0, "Current executable/build tree differs from frozen source")
    for path, identity in freeze["source_identities"].items():
        require(git("rev-parse", f"{frozen_source}:{path}").stdout.strip() == identity, f"Frozen source identity mismatch: {path}")
    before_locks = run_manifests[0]["locks"]
    config_path = "benchmark-kit/benchmarks/phase2/kaggle/configuration-lock.json"
    config = read_json(bundle / config_path)
    require(config["baseline_sha"] == after["protocol_baseline_sha"], "Configuration protocol mismatch")
    require(after_files[config_path]["sha256"] == before_locks["configuration_sha256"], "Configuration lock mismatch")
    require(after_files["schema.sql"]["sha256"] == g601["schema_sha256"], "Schema checksum mismatch")
    require(sha(REPO / "src/main/resources/db/schema.sql") == after_files["schema.sql"]["sha256"], "Frozen source schema differs from bundle")
    workload_root = bundle / "benchmark-kit/benchmarks/phase2"
    workload_digest = hashlib.sha256()
    for path in sorted(workload_root.rglob("*"), key=lambda item: item.relative_to(workload_root).as_posix()):
        if path.is_file() and "__pycache__" not in path.parts:
            workload_digest.update(path.relative_to(workload_root).as_posix().encode("utf-8"))
            workload_digest.update(bytes.fromhex(sha(path)))
    require(workload_digest.hexdigest() == g601["workload_source_sha256"] == before_locks["workload_source_sha256"], "Workload aggregate mismatch")
    require(g601["dataset_sha256_expected_from_before"] == before_locks["dataset_sha256"], "Expected dataset checksum mismatch")
    for name, expected in g601["workload_files_sha256"].items():
        path = f"benchmark-kit/benchmarks/phase2/workloads/{name}"
        require(after_files[path]["sha256"] == expected, f"Workload mismatch: {name}")
    tool = run_manifests[0]["toolchain"]
    for name, fragment in (("java_version", config["expected_versions"]["java_contains"]), ("mysql_version", config["expected_versions"]["mysql_contains"]), ("k6_version", config["expected_versions"]["k6_contains"])):
        require(fragment in tool[name], f"BEFORE toolchain version outside lock: {name}")
    libaio = config["offline_dependencies"]["libaio"]
    require(tool["libaio_package_sha256"] == libaio["package_sha256"] and tool["libaio_library_sha256"] == libaio["library_sha256"], "BEFORE libaio lock mismatch")
    require(tool["libaio_package_version"] == libaio["version"] and tool["libaio_library_soname"] == libaio["elf"]["soname"] and tool["libaio_compatibility_soname"] == libaio["compatibility_soname"], "BEFORE libaio metadata mismatch")
    comparator_blob = git("rev-parse", f"{BASELINE_LOCK_COMMIT}:benchmarks/phase2/kaggle/compare_manifests.py").stdout.strip()
    require(comparator_blob == git("rev-parse", "HEAD:benchmarks/phase2/kaggle/compare_manifests.py").stdout.strip(), "Approved comparator changed since baseline lock")
    official_protocol_paths = ["kaggle/script/byteme_phase2_g25_official.ipynb", "benchmarks/phase2/kaggle/kaggle_runtime.py", "benchmarks/phase2/kaggle/compare_manifests.py", "benchmarks/phase2/kaggle/configuration-lock.json", "benchmarks/phase2/profiles.json", "benchmarks/phase2/workloads"]
    require(git("diff", "--quiet", BASELINE_LOCK_COMMIT, head, "--", *official_protocol_paths, check=False).returncode == 0, "Official notebook/runtime/protocol changed since baseline lock")
    bundled_comparator = bundle / "benchmark-kit/benchmarks/phase2/kaggle/compare_manifests.py"
    bundled = runpy.run_path(str(bundled_comparator))["compare_documents"](run_manifests)
    require(not bundled["comparable"], "Expected bundled historical comparator finding was not reproduced")
    record = {
        "task": "G6-02",
        "result": "STATIC_LOCKS_MATCH_RUNTIME_COMPARABILITY_PENDING",
        "baseline_record": str(BASELINE.relative_to(REPO)).replace("\\", "/"),
        "selected_before_runs": [row["run_id"] for row in run_rows],
        "selected_before_zip_sha256": {row["run_id"]: row["evidence_sha256"] for row in run_rows},
        "selected_before_bundle_manifest_sha256": before_bundle_hashes[0],
        "selected_before_group_comparable_with_approved_comparator": baseline_comparison["comparable"],
        "approved_comparator_path": "benchmarks/phase2/kaggle/compare_manifests.py",
        "approved_comparator_sha256": sha(APPROVED_COMPARATOR),
        "approved_comparator_blob_at_baseline_lock_and_head": comparator_blob,
        "official_notebook_runtime_and_protocol_unchanged_since_baseline_lock": True,
        "bundled_historical_comparator_sha256": sha(bundled_comparator),
        "bundled_historical_comparator_before_mismatches": bundled["mismatches"],
        "after_bundle_path": str(bundle),
        "after_bundle_manifest_sha256": g601["bundle_manifest_sha256"],
        "after_bundle_files_verified": len(after_files),
        "before_after_unchanged_file_count": len(unchanged),
        "before_after_changed_files": changed,
        "frozen_source_sha": frozen_source,
        "after_repository_sha_at_packaging": after["repository_sha"],
        "current_branch_head": head,
        "frozen_jar_sha256": frozen_jar,
        "schema_sha256": after_files["schema.sql"]["sha256"],
        "configuration_sha256": after_files[config_path]["sha256"],
        "workload_source_sha256": workload_digest.hexdigest(),
        "workload_files_sha256": g601["workload_files_sha256"],
        "before_dataset_sha256_expected_after": before_locks["dataset_sha256"],
        "locked_runtime_versions": config["expected_versions"],
        "baseline_toolchain_fingerprint": tool,
        "baseline_hardware_fingerprint": run_manifests[0]["hardware"],
        "static_comparison_fields_verified": ["locks.configuration_sha256", "locks.workload_source_sha256"],
        "runtime_comparison_fields_pending": [field for field in canonical["COMPARISON_FIELDS"] if field not in ("locks.configuration_sha256", "locks.workload_source_sha256")],
        "after_runtime_manifest_available": False,
        "after_dataset_measured": False,
        "after_toolchain_measured": False,
        "after_hardware_measured": False,
        "official_benchmark_executed": False,
    }
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / "COMPATIBILITY_EVIDENCE.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"result": record["result"], "files_verified": record["after_bundle_files_verified"], "unchanged": len(unchanged), "changed": changed, "runtime_fields_pending": len(record["runtime_comparison_fields_pending"]), "historical_comparator_mismatches": len(bundled["mismatches"])}, indent=2))


if __name__ == "__main__":
    main()
