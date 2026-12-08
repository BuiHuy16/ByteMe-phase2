"""Derive the G6-03 AFTER notebook from the unchanged G2 smoke notebook.

The benchmark bundle, workloads, dataset generator and Kaggle runtime are not
modified. This adds only frozen-artifact guards and evidence instructions.
"""

import copy
import json
import textwrap
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
SOURCE = REPO / "kaggle/script/byteme_phase2_g24k.ipynb"
OUTPUT = REPO / "kaggle/script/byteme_phase2_g603_after_smoke.ipynb"


def source(text):
    return textwrap.dedent(text).strip().splitlines(True)


def main():
    if OUTPUT.exists():
        raise RuntimeError(f"Refusing to overwrite notebook: {OUTPUT}")
    original = json.loads(SOURCE.read_text(encoding="utf-8"))
    if [cell["cell_type"] for cell in original["cells"]] != ["markdown", "code", "code", "code", "code", "code", "markdown"]:
        raise RuntimeError("Unexpected G2 smoke notebook structure")
    notebook = copy.deepcopy(original)
    notebook["cells"][0]["source"] = source("""
        # ByteMe Phase 2 — G6-03 AFTER smoke on Kaggle CPU

        This is a **smoke** session using the frozen G5-07 application and the
        unchanged G2 Kaggle smoke runner. It does not run an official benchmark.
        Select Accelerator `None`, Internet off, attach exactly one private
        G6-01 AFTER bundle Dataset and the locked portable Toolchain Dataset,
        then Run All once in a fresh Kaggle session. Do not attach a BEFORE
        bundle, another application JAR, credentials, or a shared database.

        The notebook checks the transferred bundle manifest, frozen source and
        JAR before bootstrap. The runner checks every bundle file and executes
        W1/W2/W3, smoke fixture/reset, telemetry, cleanup and secret scan.
        Download the evidence ZIP before the session expires. A green notebook
        alone is not acceptance evidence.
    """)
    notebook["cells"][1]["source"] = source("""
        import datetime as dt
        import hashlib
        import json
        import pathlib
        import sys
        import zipfile

        FROZEN_SOURCE_SHA = '780193d86361833453c771c74174de83f9b55c0b'
        FROZEN_JAR_SHA256 = '75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436'
        AFTER_MANIFEST_SHA256 = 'de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11'
        PROTOCOL_SHA = '510f6415b6af535ceec77213f0b0c7d5082123f7'
        CONFIG_SHA256 = 'e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1'

        def sha256_file(path):
            digest = hashlib.sha256()
            with path.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    digest.update(chunk)
            return digest.hexdigest()

        SOURCE_INPUT_ROOT = pathlib.Path('/kaggle/input')
        manifests = list(SOURCE_INPUT_ROOT.rglob('bundle-manifest.json'))
        if len(manifests) != 1:
            raise RuntimeError(f'Expected one AFTER bundle manifest, found {len(manifests)}: {manifests}')
        manifest_path = manifests[0]
        bundle_root = manifest_path.parent
        manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
        jar = bundle_root / 'application.jar'
        lock = bundle_root / 'benchmark-kit/benchmarks/phase2/kaggle/configuration-lock.json'
        if sha256_file(manifest_path) != AFTER_MANIFEST_SHA256:
            raise RuntimeError('Transferred AFTER bundle manifest differs from G6-01')
        if manifest.get('application_sha') != FROZEN_SOURCE_SHA or manifest.get('protocol_baseline_sha') != PROTOCOL_SHA:
            raise RuntimeError('AFTER source/protocol SHA mismatch')
        if manifest.get('application_jar_sha256') != FROZEN_JAR_SHA256 or sha256_file(jar) != FROZEN_JAR_SHA256:
            raise RuntimeError('Transferred JAR differs from accepted G5-07 artifact')
        if sha256_file(lock) != CONFIG_SHA256:
            raise RuntimeError('Configuration lock differs from BEFORE')
        runtime_files = list(SOURCE_INPUT_ROOT.rglob('benchmarks/phase2/kaggle/kaggle_runtime.py'))
        if len(runtime_files) != 1 or bundle_root not in runtime_files[0].parents:
            raise RuntimeError(f'Expected one bundled G2 runtime, found {runtime_files}')
        sys.path.insert(0, str(runtime_files[0].parent))
        from kaggle_runtime import KaggleSession, prepare_kaggle_input
        print({'bundle_manifest_sha256': AFTER_MANIFEST_SHA256, 'application_sha': FROZEN_SOURCE_SHA,
               'jar_sha256': FROZEN_JAR_SHA256, 'runtime_module': str(runtime_files[0])})
    """)
    notebook["cells"][2]["source"] = source("""
        BOOTSTRAP_ROOT = pathlib.Path('/kaggle/working/byteme-g603-bootstrap')
        prepared_input_root = prepare_kaggle_input(SOURCE_INPUT_ROOT, BOOTSTRAP_ROOT)
        if sha256_file(prepared_input_root / 'bundle-manifest.json') != AFTER_MANIFEST_SHA256:
            raise RuntimeError('Prepared bundle manifest checksum mismatch')
        RUN_ID = 'g603-after-smoke-' + dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        session = KaggleSession(input_root=prepared_input_root,
                                working_root='/kaggle/working/byteme-g603-after', run_id=RUN_ID)
        if session.input_root != prepared_input_root.resolve():
            raise RuntimeError('KaggleSession lost prepared input root')
        bootstrap_manifest = json.loads((prepared_input_root / 'bootstrap-manifest.json').read_text())
        print({'run_id': RUN_ID, 'prepared_input_root': str(prepared_input_root),
               'toolchain': {key: value.get('version') for key, value in bootstrap_manifest['components'].items()}})
    """)
    notebook["cells"][3]["source"] = source("""
        probe = session.probe()
        if pathlib.Path(probe['prepared_input_root']) != session.input_root or not probe.get('is_kaggle'):
            raise RuntimeError('Expected a Kaggle runtime using the prepared input root')
        print(json.dumps(probe, indent=2, ensure_ascii=False))
    """)
    notebook["cells"][4]["source"] = source("""
        result = session.run_smoke()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    """)
    notebook["cells"][5]["source"] = source("""
        evidence_zip = pathlib.Path(result['evidence_zip'])
        print({'evidence_zip': str(evidence_zip), 'exists': evidence_zip.is_file(),
               'status': result['status'], 'official_benchmark': result['official_benchmark']})
        if not evidence_zip.is_file():
            raise RuntimeError('Smoke evidence ZIP is missing')
        print({'evidence_zip_sha256': sha256_file(evidence_zip)})
        with zipfile.ZipFile(evidence_zip) as archive:
            bad = archive.testzip()
            if bad:
                raise RuntimeError(f'Corrupt evidence ZIP member: {bad}')
            checksums = archive.read('SHA256SUMS.txt').decode('ascii').splitlines()
            listed = {}
            for line in checksums:
                expected, relative = line.split('  ', 1)
                if relative in listed or hashlib.sha256(archive.read(relative)).hexdigest() != expected:
                    raise RuntimeError(f'Evidence checksum mismatch or duplicate: {relative}')
                listed[relative] = expected
            if set(listed) != set(archive.namelist()) - {'SHA256SUMS.txt'}:
                raise RuntimeError('Evidence checksum inventory is incomplete')
            run_manifest = json.loads(archive.read('manifest/run-manifest.json'))
            archived_result = json.loads(archive.read('smoke-result.json'))
            if archived_result.get('status') != result['status']:
                raise RuntimeError('Archived smoke result differs from notebook result')
            if (run_manifest['source']['application_sha'] != FROZEN_SOURCE_SHA or
                    run_manifest['source']['application_jar_sha256'] != FROZEN_JAR_SHA256 or
                    run_manifest['locks']['configuration_sha256'] != CONFIG_SHA256):
                raise RuntimeError('Smoke run manifest lost frozen treatment or configuration lock')
        print({'evidence_entries_verified': len(listed), 'run_id': run_manifest['run_id']})
        if (result['status'] != 'PASS' or result['official_benchmark'] is not False or
                not result['reset_matches_initial'] or not result['cleanup'].get('success') or
                result['secret_scan_violations']):
            raise RuntimeError('AFTER smoke did not pass; retain the ZIP and inspect the failure')
    """)
    notebook["cells"][6]["source"] = source("""
        ## After Run All

        Download the original evidence ZIP and record its SHA-256. Keep FAIL
        evidence as well as PASS evidence. From the repository, run the G6-03
        `validate_smoke_zip.py` script against this ZIP. It verifies the G2.5
        approved comparator Git blob and reports hardware/toolchain differences
        against the locked Intel BEFORE group. A smoke dataset uses the `smoke`
        profile, so its checksum must match its own reset; it is **not** the
        `standard` profile checksum from official BEFORE. Do not classify a
        smoke session as an official AFTER benchmark.
    """)
    OUTPUT.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    main()
