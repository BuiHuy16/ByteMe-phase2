# G6-01 — AFTER bundle preparation

Technical preparation completed on 2026-12-08. The bundle is at
`D:\projects\main projects\ByteMe-phase2-freeze-artifacts\G6-01\after-bundle-780193d86361833453c771c74174de83f9b55c0b`.
The 66,985,480-byte JAR stays outside Git. The workstream branch
`test/g6-benchmark-after` was synchronized to `origin/main` at
`72a8addab67774dc2eba07e44765fe7a01f2cd20` before packaging.

## Source and artifact

- G5-07 frozen application source: `780193d86361833453c771c74174de83f9b55c0b`.
- SHA-256 of the preserved JAR before and after copying: `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`, matching the accepted [Code Freeze manifest](../G5-07/CODE_FREEZE_MANIFEST.json).
- Current HEAD has the same tracked executable and build inputs as the frozen source; no local executable or build input change was present. `build/build-provenance.json` records the original G5-07 build command, timestamps, exit code, source tree hash, preserved artifact path and build log hash. The JAR was not rebuilt.
- The complete 21-file AFTER inventory and each file's SHA-256 and byte count are in [BUNDLE_MANIFEST.json](BUNDLE_MANIFEST.json). Manifest SHA-256: `de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`.

## G2 BEFORE protocol locks

The template is the G2 bundle recorded in valid Intel BEFORE run
`g25-before-20261121T103301Z`; its evidence ZIP SHA-256 is
`7a2eec7738c972f4fba2706be5daa4c49781a59d04e6670362d2558e455f6a17`.
The template manifest matched the one archived in that run. All 21 template files
were verified before copying. The 17 benchmark kit files and `schema.sql` were
copied byte for byte and rechecked after packaging. Only `application.jar`,
`build/build-provenance.json`, and `build/maven-build.txt` differ from BEFORE.

| Lock | SHA-256 |
| --- | --- |
| Protocol baseline commit | `510f6415b6af535ceec77213f0b0c7d5082123f7` |
| Schema | `287a0b47c078386182ff1ccc691c7ab2d908e30fb0c578531d9e56f4ee7aa870` |
| Configuration | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` |
| Workload source aggregate | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` |
| W1 | `50e0e4386d5561d3c405a5a0ee33f9d9a3ac9846727bbdd360a67460285c739b` |
| W2 | `8d491590d16176a4a506cc9c938b1a8aadfadce67807f3d054ca2ce9252a6969` |
| W3 | `00e1cc114bb1992b17c2d8483b5b8e05de13de92421f47bfd8f3d64bdd3a2d11` |
| Expected runtime dataset from BEFORE | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` |

The copied configuration lock also retains the BEFORE toolchain versions,
offline dependency checksum, workload parameters, runtime settings, and validation
thresholds. The expected dataset checksum is recorded from the locked BEFORE
evidence. No AFTER dataset was generated or measured in this preparation step;
runtime dataset identity, toolchain and Intel comparability require the later
G6-02/G6-03 gates. This bundle is a candidate for those gates, not a benchmark
result.

## Verification and process status

`package_after.py` verified the frozen JAR and log, canonical BEFORE ZIP and
manifest, all 21 input hashes, source/build tree, workload aggregate, all 21
output hashes and the post-copy JAR hash. No test, JAR build, smoke run or official
benchmark was performed. [BUNDLE_RECORD.json](BUNDLE_RECORD.json) contains the
machine-readable result. `SHA256SUMS.txt` lists the complete output hashes.

G6-01 is technically prepared. The tracker remains `IN_PROGRESS` until the
deliverable is committed, pushed and reviewed under `GIT_WORKFLOW.md`; none of
those actions was requested. The external bundle must be transferred intact and
verified against its manifest before use in Kaggle.
