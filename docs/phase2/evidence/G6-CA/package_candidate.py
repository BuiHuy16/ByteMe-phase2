"""Chuẩn bị bundle ứng viên G6-CA riêng; không build hoặc chạy benchmark."""
import hashlib
import json
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
OUT = REPO.parent / "ByteMe-phase2-freeze-artifacts" / "G6-CA-CANDIDATE"
BEFORE = REPO / "kaggle/dataset-g25-finalreset-20261121"
G5 = REPO / "docs/phase2/evidence/G5-CA/574910d8f1f11c6100c225fd4fa6961e831b81e2/CODE_FREEZE_CANDIDATE_MANIFEST.json"
BASE = REPO / "docs/phase2/evidence/g2.5/2026-11-21/before-baseline-intel.json"
HISTORICAL_FILES = (
    "BUNDLE_RECORD.json",
    "BUNDLE_MANIFEST.json",
    "STATIC_COMPATIBILITY.json",
    "PREPARATION_REPORT.md",
    "AFTER_V2_SMOKE_GUIDE.md",
    "SHA256SUMS.txt",
    "SMOKE_NOTEBOOK_PREFLIGHT.json",
    "SMOKE_NOTEBOOK_PREFLIGHT_AFTER_LOCALIZATION.json",
)

def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO, text=True, encoding="utf-8").strip()

def main():
    g5, base, before = read(G5), read(BASE), read(BEFORE / "bundle-manifest.json")
    source = g5["application_source_sha"]
    jar = Path(g5["candidate_jar"]["preserved_copy_path"])
    expected = g5["candidate_jar"]["sha256"]
    output = OUT / f"after-bundle-{source}"
    if output.exists():
        raise RuntimeError(f"Refusing overwrite: {output}")
    if sha(jar) != expected or jar.stat().st_size != g5["candidate_jar"]["size_bytes"]:
        raise RuntimeError("G5-CA preserved JAR mismatch")
    build_log = G5.parent / "build.log"
    if sha(build_log) != g5["candidate_jar"]["build_log_sha256"]:
        raise RuntimeError("G5-CA build log mismatch")
    if subprocess.run(["git", "diff", "--quiet", source, "HEAD", "--", "src", "pom.xml", "Dockerfile", "compose.yaml", ".mvn", "mvnw.cmd"], cwd=REPO).returncode:
        raise RuntimeError("Executable/build inputs differ from G5-CA source")
    for path, identity in g5["source_identities"].items():
        if git("rev-parse", f"{source}:{path}") != identity:
            raise RuntimeError(f"Source identity mismatch: {path}")
    ref = base["run_traceability"][0]
    archive = REPO / ref["evidence_path"]
    if sha(archive) != ref["evidence_sha256"]:
        raise RuntimeError("Canonical Intel BEFORE evidence mismatch")
    with zipfile.ZipFile(archive) as z:
        if json.loads(z.read("environment/bundle-manifest.json")) != before:
            raise RuntimeError("BEFORE bundle differs from canonical evidence")
    locked = [e for e in before["files"] if e["path"].startswith("benchmark-kit/") or e["path"] == "schema.sql"]
    if len(locked) != 18:
        raise RuntimeError("Expected 18 locked protocol/schema files")
    for entry in locked:
        p = BEFORE / entry["path"]
        if sha(p) != entry["sha256"] or p.stat().st_size != entry["bytes"]:
            raise RuntimeError(f"Locked input mismatch: {p}")
    output.mkdir(parents=True)
    for entry in locked:
        p = output / entry["path"]
        p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(BEFORE / entry["path"], p)
    shutil.copy2(jar, output / "application.jar")
    (output / "build").mkdir()
    shutil.copy2(build_log, output / "build/maven-build.txt")
    provenance = {
        "schema_version": 1, "task": "G6-CA", "treatment_status": "CANDIDATE_NOT_APPROVED",
        "protocol_baseline_sha": before["protocol_baseline_sha"],
        "repository_sha": git("rev-parse", "HEAD"), "application_sha": source,
        "jar_sha256": expected, "jar_bytes": jar.stat().st_size,
        "g5_candidate_manifest_sha256": sha(G5),
        "build_command": g5["candidate_jar"]["build_command"],
        "build_exit_code": 0, "frozen_jar_reused_without_rebuild": True,
    }
    write(output / "build/build-provenance.json", provenance)
    files = [{"path": p.relative_to(output).as_posix(), "sha256": sha(p), "bytes": p.stat().st_size}
             for p in sorted(output.rglob("*")) if p.is_file()]
    if len(files) != 21:
        raise RuntimeError("Bundle inventory mismatch")
    manifest = {
        "schema_version": 2, "protocol_baseline_sha": before["protocol_baseline_sha"],
        "repository_sha": provenance["repository_sha"], "application_sha": source,
        "application_jar_sha256": expected, "build_provenance_path": "build/build-provenance.json",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(), "files": files,
    }
    write(output / "bundle-manifest.json", manifest)
    if sha(output / "application.jar") != expected:
        raise RuntimeError("Copied JAR mismatch")
    evidence = Path(__file__).resolve().parent
    old_record = evidence / "BUNDLE_RECORD.json"
    if old_record.is_file():
        old_source = read(old_record).get("source_sha")
        if old_source and old_source != source:
            history = evidence / "history" / old_source
            history.mkdir(parents=True, exist_ok=True)
            for name in HISTORICAL_FILES:
                original = evidence / name
                archived = history / name
                if original.is_file():
                    if archived.exists() and sha(original) != sha(archived):
                        raise RuntimeError(f"Refusing to overwrite historical evidence: {archived}")
                    if not archived.exists():
                        shutil.copy2(original, archived)
    shutil.copy2(output / "bundle-manifest.json", evidence / "BUNDLE_MANIFEST.json")
    write(evidence / "BUNDLE_RECORD.json", {
        "task": "G6-CA", "status": "CANDIDATE_STATIC_PREPARATION_ONLY",
        "bundle_path": str(output), "bundle_manifest_sha256": sha(output / "bundle-manifest.json"),
        "file_count": len(files), "locked_protocol_schema_files": len(locked),
        "source_sha": source, "jar_sha256": expected,
        "before_reference_run": ref["run_id"], "before_evidence_sha256": ref["evidence_sha256"],
        "kaggle_smoke_executed": False, "official_benchmark_executed": False,
    })
    print(output)

if __name__ == "__main__":
    main()
