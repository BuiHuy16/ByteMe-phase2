"""Record local G6-03 identity checks without attempting a Kaggle smoke run."""

import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent
G601 = REPO / "docs/phase2/evidence/G6-01/BUNDLE_RECORD.json"
G602 = REPO / "docs/phase2/evidence/G6-02/COMPATIBILITY_EVIDENCE.json"
FREEZE = REPO / "docs/phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json"
NOTEBOOK = REPO / "kaggle/script/byteme_phase2_g603_after_smoke.ipynb"
G2_NOTEBOOK = REPO / "kaggle/script/byteme_phase2_g24k.ipynb"
COMPARATOR = REPO / "benchmarks/phase2/kaggle/compare_manifests.py"
BASELINE_LOCK_COMMIT = "5f5e0d03e6815523e65f321c0f00d1f4b89fb042"
EXPECTED_BLOB = "b46b9e38481a9f4d69e1038abe7df6a889985f1c"


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(*args, check=True):
    result = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if check and result.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    g601 = json.loads(G601.read_text(encoding="utf-8"))
    g602 = json.loads(G602.read_text(encoding="utf-8"))
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    bundle = Path(g601["bundle_path"])
    manifest = json.loads((bundle / "bundle-manifest.json").read_text(encoding="utf-8-sig"))
    entries = {item["path"]: item for item in manifest["files"]}
    require(len(entries) == 21, "AFTER bundle inventory changed")
    require(sha(bundle / "bundle-manifest.json") == g601["bundle_manifest_sha256"], "Bundle manifest drift")
    for name, item in entries.items():
        path = bundle / name
        require(path.is_file() and path.stat().st_size == item["bytes"] and sha(path) == item["sha256"], f"Bundle file drift: {name}")
    physical_files = [item for item in bundle.rglob("*") if item.is_file()]
    require(len(physical_files) == 22, "Unlisted file added to bundle")
    frozen_source = freeze["selected_application_source_sha"]
    jar_sha = freeze["jar"]["sha256"]
    require(manifest["application_sha"] == g601["frozen_source_sha"] == frozen_source, "Frozen source SHA drift")
    require(manifest["application_jar_sha256"] == sha(bundle / "application.jar") == sha(Path(freeze["jar"]["preserved_copy_path"])) == jar_sha, "Frozen JAR drift")
    require(g602["configuration_sha256"] == entries["benchmark-kit/benchmarks/phase2/kaggle/configuration-lock.json"]["sha256"], "Configuration drift")
    require(g602["schema_sha256"] == entries["schema.sql"]["sha256"], "Schema drift")
    for name, expected in g602["workload_files_sha256"].items():
        require(entries[f"benchmark-kit/benchmarks/phase2/workloads/{name}"]["sha256"] == expected, f"Workload drift: {name}")
    current_blob = git("rev-parse", "HEAD:benchmarks/phase2/kaggle/compare_manifests.py").stdout.strip()
    baseline_blob = git("rev-parse", f"{BASELINE_LOCK_COMMIT}:benchmarks/phase2/kaggle/compare_manifests.py").stdout.strip()
    require(current_blob == baseline_blob == g602["approved_comparator_blob_at_baseline_lock_and_head"] == EXPECTED_BLOB, "G2.5 comparator Git blob drift")
    require(sha(COMPARATOR) == g602["approved_comparator_sha256"], "G2.5 comparator file drift")
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    codes = ["".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code"]
    for index, code in enumerate(codes, 1):
        compile(code, f"G6-03 notebook code cell {index}", "exec")
    joined = "\n".join(codes)
    require(joined.count("session.run_smoke()") == 1 and "run_official(" not in joined, "Notebook entrypoint differs from G2 smoke")
    require(frozen_source in joined and jar_sha in joined and g601["bundle_manifest_sha256"] in joined, "Notebook frozen guards incomplete")
    input_available = Path("/kaggle/input").is_dir()
    credentials_available = bool(os.environ.get("KAGGLE_USERNAME") and os.environ.get("KAGGLE_KEY")) or (Path.home() / ".kaggle/kaggle.json").is_file()
    record = {
        "task": "G6-03",
        "result": "LOCAL_PREFLIGHT_PASS_KAGGLE_SMOKE_PENDING",
        "branch": git("branch", "--show-current").stdout.strip(),
        "head": git("rev-parse", "HEAD").stdout.strip(),
        "transition_authority": "User explicitly allowed G6-03 technical continuation before joint formal review of G6-01/02/03",
        "bundle_path": str(bundle),
        "bundle_manifest_sha256": g601["bundle_manifest_sha256"],
        "bundle_files_verified": len(entries),
        "frozen_source_sha": frozen_source,
        "frozen_jar_sha256": jar_sha,
        "approved_g25_comparator_blob_at_baseline_lock_and_head": current_blob,
        "approved_g25_comparator_sha256": sha(COMPARATOR),
        "g2_smoke_notebook_sha256": sha(G2_NOTEBOOK),
        "after_smoke_notebook_sha256": sha(NOTEBOOK),
        "after_smoke_notebook_code_cells_compiled": len(codes),
        "notebook_uses_run_smoke_only": True,
        "kaggle_input_available_locally": input_available,
        "kaggle_cli_available_locally": shutil.which("kaggle") is not None,
        "kaggle_credentials_available_locally": credentials_available,
        "local_smoke_executed": False,
        "kaggle_smoke_executed": False,
        "official_benchmark_executed": False,
        "runtime_pending": ["W1 smoke", "W2 smoke", "W3 smoke", "initial/post/reset dataset invariants", "CPU/RSS and I/O sidecar telemetry", "database/JVM evidence", "cleanup", "secret scan", "evidence ZIP integrity", "Kaggle hardware/toolchain fingerprint"],
    }
    require(record["branch"] == "test/g6-benchmark-after", "Unexpected workstream branch")
    (EVIDENCE / "LOCAL_PREFLIGHT.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: record[key] for key in ("result", "bundle_files_verified", "approved_g25_comparator_blob_at_baseline_lock_and_head", "after_smoke_notebook_code_cells_compiled", "kaggle_input_available_locally", "kaggle_cli_available_locally", "kaggle_credentials_available_locally")}, indent=2))


if __name__ == "__main__":
    main()
