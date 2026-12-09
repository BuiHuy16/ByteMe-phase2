"""Package the G5-07 frozen JAR with the locked G2 BEFORE benchmark kit.

This performs no build, test, smoke run, or benchmark. It refuses to overwrite an
existing bundle and verifies all input and output hashes.
"""

import hashlib
import json
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent
BEFORE = REPO / "kaggle/dataset-g25-finalreset-20261121"
BASELINE_RECORD = REPO / "docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json"
FREEZE_MANIFEST = REPO / "docs/phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json"
FROZEN_BUILD_LOG = FREEZE_MANIFEST.parent / "build-success.log"
EXECUTABLE_PATHS = ["src", "pom.xml", "compose.yaml", "Dockerfile", ".dockerignore", ".env.example", "scripts"]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(*args, check=True):
    result = subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if check and result.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    frozen = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8-sig"))
    before_manifest = json.loads((BEFORE / "bundle-manifest.json").read_text(encoding="utf-8-sig"))
    baseline = json.loads(BASELINE_RECORD.read_text(encoding="utf-8-sig"))
    reference = baseline["run_traceability"][0]
    locks = reference["locks"]
    source_sha = frozen["selected_application_source_sha"]
    expected_jar = frozen["jar"]["sha256"]
    preserved_jar = Path(frozen["jar"]["preserved_copy_path"])
    output = REPO.parent / "ByteMe-phase2-freeze-artifacts" / "G6-01" / f"after-bundle-{source_sha}"
    if output.exists():
        raise RuntimeError(f"Refusing to overwrite existing bundle: {output}")
    if git("status", "--porcelain", "--", *EXECUTABLE_PATHS, ".mvn", "mvnw", "mvnw.cmd").stdout.strip():
        raise RuntimeError("Expected clean executable/build inputs before G6-01 packaging")
    head = git("rev-parse", "HEAD").stdout.strip()
    if head != git("rev-parse", "origin/main").stdout.strip():
        raise RuntimeError("Workstream branch is not synchronized with origin/main")
    if git("diff", "--quiet", source_sha, head, "--", *EXECUTABLE_PATHS, ".mvn", "mvnw", "mvnw.cmd", check=False).returncode:
        raise RuntimeError("Current executable/build tree differs from frozen source")
    if sha256(preserved_jar) != expected_jar or preserved_jar.stat().st_size != frozen["jar"]["size_bytes"]:
        raise RuntimeError("Preserved G5-07 JAR does not match freeze manifest")
    if sha256(FROZEN_BUILD_LOG) != frozen["build"]["log_sha256"]:
        raise RuntimeError("Frozen build log does not match freeze manifest")
    if sha256(REPO / reference["evidence_path"]) != reference["evidence_sha256"]:
        raise RuntimeError("Canonical BEFORE evidence ZIP checksum mismatch")
    with zipfile.ZipFile(REPO / reference["evidence_path"]) as archive:
        archived = json.loads(archive.read("environment/bundle-manifest.json"))
    if archived != before_manifest:
        raise RuntimeError("BEFORE template does not match canonical valid Intel run")
    if before_manifest["protocol_baseline_sha"] != reference["source_fingerprint"]["protocol_baseline_sha"]:
        raise RuntimeError("BEFORE protocol baseline mismatch")
    for entry in before_manifest["files"]:
        path = BEFORE / entry["path"]
        if not path.is_file() or sha256(path) != entry["sha256"] or path.stat().st_size != entry["bytes"]:
            raise RuntimeError(f"BEFORE file mismatch: {entry['path']}")
    unchanged = [entry for entry in before_manifest["files"] if entry["path"].startswith("benchmark-kit/") or entry["path"] == "schema.sql"]
    if len(unchanged) != 18:
        raise RuntimeError(f"Expected 18 locked protocol/schema files, found {len(unchanged)}")
    lock_file = next(entry for entry in unchanged if entry["path"].endswith("configuration-lock.json"))
    if lock_file["sha256"] != locks["configuration_sha256"]:
        raise RuntimeError("Configuration lock differs from BEFORE")
    workload_files = [BEFORE / entry["path"] for entry in unchanged if entry["path"].startswith("benchmark-kit/benchmarks/phase2/")]
    workload_files.sort(key=lambda p: p.relative_to(BEFORE / "benchmark-kit/benchmarks/phase2").as_posix())
    digest = hashlib.sha256()
    for path in workload_files:
        digest.update(path.relative_to(BEFORE / "benchmark-kit/benchmarks/phase2").as_posix().encode("utf-8"))
        digest.update(bytes.fromhex(sha256(path)))
    if digest.hexdigest() != locks["workload_source_sha256"]:
        raise RuntimeError("Workload source hash differs from BEFORE")
    tree_listing = git("ls-tree", "-r", source_sha, "--", *EXECUTABLE_PATHS).stdout.rstrip("\n").replace("\r\n", "\n")
    tree_hash = hashlib.sha256(tree_listing.encode("utf-8")).hexdigest()
    build = frozen["build"]
    provenance = {
        "schema_version": 1,
        "protocol_baseline_sha": before_manifest["protocol_baseline_sha"],
        "repository_sha": head,
        "application_sha": source_sha,
        "executable_tree_listing_sha256": tree_hash,
        "executable_paths": EXECUTABLE_PATHS,
        "staged_executable_changes": False,
        "unstaged_executable_changes": False,
        "untracked_executable_changes": [],
        "build_command": build["command_powershell"],
        "build_started_utc": build["started_utc"],
        "build_finished_utc": build["ended_utc"],
        "build_exit_code": build["exit_code"],
        "java_version": build["java"],
        "maven_version": build["maven"],
        "jar_source_path": frozen["jar"]["path_at_measurement"],
        "jar_sha256": expected_jar,
        "jar_bytes": frozen["jar"]["size_bytes"],
        "frozen_jar_reused_without_rebuild": True,
        "freeze_manifest_sha256": sha256(FREEZE_MANIFEST),
        "freeze_manifest_path": "docs/phase2/evidence/G5-07/CODE_FREEZE_MANIFEST.json",
        "frozen_build_log_sha256": build["log_sha256"],
        "preserved_jar_source_path": str(preserved_jar),
    }
    output.mkdir(parents=True)
    for entry in unchanged:
        destination = output / entry["path"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(BEFORE / entry["path"], destination)
    shutil.copy2(preserved_jar, output / "application.jar")
    build_dir = output / "build"
    build_dir.mkdir()
    shutil.copy2(FROZEN_BUILD_LOG, build_dir / "maven-build.txt")
    write_json(build_dir / "build-provenance.json", provenance)
    files = []
    for path in sorted(output.rglob("*"), key=lambda p: p.relative_to(output).as_posix()):
        if path.is_file():
            files.append({"path": path.relative_to(output).as_posix(), "sha256": sha256(path), "bytes": path.stat().st_size})
    if len(files) != len(before_manifest["files"]):
        raise RuntimeError("AFTER bundle file count differs from BEFORE")
    manifest = {
        "schema_version": 2,
        "protocol_baseline_sha": before_manifest["protocol_baseline_sha"],
        "repository_sha": head,
        "application_sha": source_sha,
        "application_jar_sha256": expected_jar,
        "build_provenance_path": "build/build-provenance.json",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "files": files,
    }
    write_json(output / "bundle-manifest.json", manifest)
    if sha256(output / "application.jar") != expected_jar:
        raise RuntimeError("Packaged JAR checksum differs from frozen JAR")
    for entry in files:
        path = output / entry["path"]
        if sha256(path) != entry["sha256"] or path.stat().st_size != entry["bytes"]:
            raise RuntimeError(f"AFTER bundle file mismatch: {entry['path']}")
    for entry in unchanged:
        if sha256(output / entry["path"]) != entry["sha256"]:
            raise RuntimeError(f"Locked file drift: {entry['path']}")
    record = {
        "task": "G6-01",
        "technical_result": "AFTER_BUNDLE_PREPARED_AND_HASH_VERIFIED",
        "process_status": "AWAITING_COMMIT_PUSH_REVIEW",
        "bundle_path": str(output),
        "bundle_manifest_sha256": sha256(output / "bundle-manifest.json"),
        "bundle_file_count": len(files),
        "unchanged_before_protocol_schema_file_count": len(unchanged),
        "reference_before_run_id": reference["run_id"],
        "reference_before_zip_sha256": reference["evidence_sha256"],
        "reference_before_bundle_manifest_sha256": sha256(BEFORE / "bundle-manifest.json"),
        "frozen_source_sha": source_sha,
        "repository_sha_at_packaging": head,
        "frozen_jar_sha256": expected_jar,
        "jar_sha256_before_copy": sha256(preserved_jar),
        "jar_sha256_after_copy": sha256(output / "application.jar"),
        "schema_sha256": next(entry["sha256"] for entry in unchanged if entry["path"] == "schema.sql"),
        "configuration_sha256": lock_file["sha256"],
        "workload_source_sha256": digest.hexdigest(),
        "workload_files_sha256": {Path(entry["path"]).name: entry["sha256"] for entry in unchanged if "/workloads/" in entry["path"]},
        "dataset_sha256_expected_from_before": locks["dataset_sha256"],
        "dataset_runtime_reverification": "PENDING_G6_02_G6_03",
        "build_inputs_equal_frozen_source": True,
        "build_reexecuted": False,
        "official_benchmark_executed": False,
    }
    write_json(EVIDENCE / "BUNDLE_RECORD.json", record)
    shutil.copy2(output / "bundle-manifest.json", EVIDENCE / "BUNDLE_MANIFEST.json")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
