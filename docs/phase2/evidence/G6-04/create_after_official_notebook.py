"""Create a G6-04 notebook from the unchanged G2.5 official notebook."""

import copy
import json
import textwrap
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "kaggle/script/byteme_phase2_g25_official.ipynb"
OUTPUT = ROOT / "kaggle/script/byteme_phase2_g604_after_official_run1.ipynb"


def cell(text):
    return textwrap.dedent(text).strip().splitlines(True)


def main():
    if OUTPUT.exists():
        raise RuntimeError(f"Refusing to overwrite {OUTPUT}")
    notebook = copy.deepcopy(json.loads(SOURCE.read_text(encoding="utf-8")))
    if [item["cell_type"] for item in notebook["cells"]] != ["markdown", "code", "code", "code", "code", "code", "markdown"]:
        raise RuntimeError("Unexpected G2.5 official notebook structure")
    notebook["cells"][0]["source"] = cell("""
        # ByteMe Phase 2 — G6-04 official AFTER, Run 1 trên Kaggle CPU

        Notebook này dùng **đúng một** run `standard` chính thức bằng frozen JAR G5-07
        và AFTER bundle G6-01. Tạo session Kaggle mới, Accelerator `None`, Internet
        tắt; gắn đúng một Dataset AFTER bundle và Toolchain Dataset portable đã khóa.
        Không gắn BEFORE bundle, JAR khác, database dùng chung hoặc credentials.
        Chạy **Run All đúng một lần**; không chạy riêng lẻ hoặc lặp cell workload.

        Notebook kiểm tra bytes JAR, bundle manifest và configuration trước khi
        bootstrap. G2.5 `run_official()` giữ nguyên warm-up, W1/W2/W3, profile
        `standard`, reset, telemetry, cleanup, secret scan và ZIP evidence.
        `PASS` của runner chỉ xác nhận protocol/evidence; `VALID` hay
        `INCOMPATIBLE` cần đối chiếu manifest bằng comparator repository G2.5
        đã nghiệm thu sau khi tải ZIP. Giữ raw C4 và áp dụng quy tắc bổ sung
        trong `docs/phase2/evidence/G6-03/C4_OUTCOME_EVALUATION_RULE.md`
        cho cả BEFORE và AFTER; không sửa count do harness xuất ra.
    """)
    notebook["cells"][1]["source"] = cell("""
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
        STANDARD_DATASET_SHA256 = 'ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4'

        def sha256_file(path):
            digest = hashlib.sha256()
            with path.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    digest.update(chunk)
            return digest.hexdigest()

        SOURCE_INPUT_ROOT = pathlib.Path('/kaggle/input')
        manifests = list(SOURCE_INPUT_ROOT.rglob('bundle-manifest.json'))
        if len(manifests) != 1:
            raise RuntimeError(f'Cần đúng một manifest AFTER bundle; tìm thấy {len(manifests)}: {manifests}')
        manifest_path = manifests[0]
        bundle_root = manifest_path.parent
        manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
        jar = bundle_root / 'application.jar'
        lock = bundle_root / 'benchmark-kit/benchmarks/phase2/kaggle/configuration-lock.json'
        if sha256_file(manifest_path) != AFTER_MANIFEST_SHA256:
            raise RuntimeError('Checksum manifest AFTER bundle không khớp G6-01')
        if manifest.get('application_sha') != FROZEN_SOURCE_SHA or manifest.get('protocol_baseline_sha') != PROTOCOL_SHA:
            raise RuntimeError('SHA frozen source hoặc protocol không khớp')
        if manifest.get('application_jar_sha256') != FROZEN_JAR_SHA256 or sha256_file(jar) != FROZEN_JAR_SHA256:
            raise RuntimeError('JAR được gắn không khớp artifact G5-07')
        if sha256_file(lock) != CONFIG_SHA256:
            raise RuntimeError('Configuration lock không khớp BEFORE')
        runtime_files = list(SOURCE_INPUT_ROOT.rglob('benchmarks/phase2/kaggle/kaggle_runtime.py'))
        if len(runtime_files) != 1 or bundle_root not in runtime_files[0].parents:
            raise RuntimeError(f'Cần đúng một G2 runtime trong AFTER bundle: {runtime_files}')
        sys.path.insert(0, str(runtime_files[0].parent))
        from kaggle_runtime import KaggleSession, prepare_kaggle_input
        print({'bundle_manifest_sha256': AFTER_MANIFEST_SHA256, 'application_sha': FROZEN_SOURCE_SHA,
               'jar_sha256': FROZEN_JAR_SHA256, 'runtime_module': str(runtime_files[0])})
    """)
    notebook["cells"][2]["source"] = cell("""
        BOOTSTRAP_ROOT = pathlib.Path('/kaggle/working/byteme-g604-bootstrap')
        prepared_input_root = prepare_kaggle_input(SOURCE_INPUT_ROOT, BOOTSTRAP_ROOT)
        if sha256_file(prepared_input_root / 'bundle-manifest.json') != AFTER_MANIFEST_SHA256:
            raise RuntimeError('Checksum manifest bundle sau bootstrap không khớp')
        RUN_ID = 'g604-after-run1-' + dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        session = KaggleSession(input_root=prepared_input_root,
                                working_root='/kaggle/working/byteme-g604-after', run_id=RUN_ID)
        if session.input_root != prepared_input_root.resolve():
            raise RuntimeError('KaggleSession không giữ prepared input root')
        bootstrap_manifest = json.loads((prepared_input_root / 'bootstrap-manifest.json').read_text())
        print({'run_id': RUN_ID, 'prepared_input_root': str(prepared_input_root),
               'toolchain': {key: value.get('version') for key, value in bootstrap_manifest['components'].items()}})
    """)
    notebook["cells"][3]["source"] = cell("""
        probe = session.probe()
        if pathlib.Path(probe['prepared_input_root']) != session.input_root or not probe.get('is_kaggle'):
            raise RuntimeError('Cần Kaggle runtime với prepared input root đã xác minh')
        print(json.dumps(probe, indent=2, ensure_ascii=False))
    """)
    notebook["cells"][4]["source"] = cell("""
        result = session.run_official(expected_application_sha=FROZEN_SOURCE_SHA)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    """)
    notebook["cells"][5]["source"] = cell("""
        evidence_zip = pathlib.Path(result['evidence_zip'])
        print({'evidence_zip': str(evidence_zip), 'exists': evidence_zip.is_file(),
               'status': result['status'], 'official_benchmark': result['official_benchmark']})
        if not evidence_zip.is_file():
            raise RuntimeError('Thiếu evidence ZIP; giữ lại output của session để chẩn đoán')
        print({'evidence_zip_sha256': sha256_file(evidence_zip)})
        with zipfile.ZipFile(evidence_zip) as archive:
            bad = archive.testzip()
            if bad:
                raise RuntimeError(f'ZIP có entry hỏng: {bad}')
            listed = {}
            for line in archive.read('SHA256SUMS.txt').decode('ascii').splitlines():
                expected, relative = line.split('  ', 1)
                if relative in listed or hashlib.sha256(archive.read(relative)).hexdigest() != expected:
                    raise RuntimeError(f'Checksum evidence không khớp hoặc trùng: {relative}')
                listed[relative] = expected
            if set(listed) != set(archive.namelist()) - {'SHA256SUMS.txt'}:
                raise RuntimeError('Danh sách checksum evidence chưa đầy đủ')
            run_manifest = json.loads(archive.read('manifest/run-manifest.json'))
            official_result = json.loads(archive.read('official-result.json'))
            if (run_manifest['source']['application_sha'] != FROZEN_SOURCE_SHA or
                    run_manifest['source']['application_jar_sha256'] != FROZEN_JAR_SHA256 or
                    run_manifest['source']['protocol_baseline_sha'] != PROTOCOL_SHA or
                    run_manifest['locks']['configuration_sha256'] != CONFIG_SHA256):
                raise RuntimeError('Run manifest không giữ frozen treatment hoặc configuration lock')
        print({'entries_verified': len(listed), 'run_id': run_manifest['run_id'],
               'runner_status': official_result['status'],
               'standard_dataset_match': run_manifest['locks']['dataset_sha256'] == STANDARD_DATASET_SHA256})
        print('Tải ZIP gốc kể cả khi status FAIL; phân loại VALID/INVALID/INCOMPATIBLE sau khi đối chiếu comparator G2.5 trong repository.')
    """)
    notebook["cells"][6]["source"] = cell("""
        ## Sau Run All

        Tải file `g604-after-run1-...-evidence.zip` từ `/kaggle/working/byteme-g604-after/`
        và ghi SHA-256 hiện trong cell cuối. Giữ ZIP gốc dù runner báo `FAIL`.
        Runner `PASS` **chưa phải** phân loại run `VALID`: sau khi tải ZIP phải
        kiểm tra manifest, dataset `standard`, toolchain/hardware bằng comparator
        repository đã nghiệm thu ở G2.5; không dùng comparator lịch sử trong bundle.

        Lưu raw W3 và cả `violation_rounds` gốc. Khi đánh giá C4, đọc cặp HTTP
        outcome và trạng thái DB theo quy tắc bổ sung đã chốt cho cả BEFORE và
        AFTER, báo cáo song song count raw và count được phân định. Không đổi
        acceptance threshold 0/45 hoặc bỏ bất kỳ lần chạy lỗi nào.
    """)
    OUTPUT.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    main()
