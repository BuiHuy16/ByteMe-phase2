# G6-02 — AFTER compatibility review

**Result: static bundle and lock checks PASS; runtime comparability NOT YET VERIFIED.**
This is a preparation report, not an AFTER run classification. Evidence was
measured from the unchanged G6-01 bundle; no JAR build, bundle edit, protocol
change, smoke test or official benchmark was performed.

## Reference and treatment

The official [locked Intel BEFORE baseline](../g2.5/2026-11-21/before-baseline-intel.json)
selects three valid runs: `g25-before-20261121T103301Z`,
`g25-before-20261121T145826Z`, and `g25-before-20261121T151926Z`. All three
archived run manifests have the same protocol SHA, application SHA/JAR,
configuration, workload, and dataset checksums. Their archived bundle
manifests are byte-identical (SHA-256
`3f88938bc8afa3b60736c7323e4d7c70e92636517fde77419bc73fefac9165a8`).
The comparator accepted when that baseline was locked returns
`comparable=true`, with no mismatches, for these three runs.

| Identity | BEFORE | AFTER candidate | Interpretation |
| --- | --- | --- | --- |
| Protocol baseline SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | Same | Required invariant |
| Application source SHA | `510f6415b6af535ceec77213f0b0c7d5082123f7` | `780193d86361833453c771c74174de83f9b55c0b` | Approved G5-07 treatment |
| Application JAR SHA-256 | `f802904a9a47cc14e8745dd7c39a1fb24b6219ef8be60be3805be4cf9af8cd98` | `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436` | Approved G5-07 artifact |
| Repository SHA | `4418a8dd76192f6da3437968d9d8a31a4566e72b` | `72a8addab67774dc2eba07e44765fe7a01f2cd20` at packaging | Provenance metadata; executable/build tree still equals frozen source |

The G6-01 bundle manifest SHA-256 is
`de13a4428253bfb5b1d780be5054ce6e53682e03951643c9e9d1d4dbd88b6b11`.
All 21 listed files passed direct size and SHA-256 verification. The JAR in
the bundle and the preserved G5-07 copy both match the accepted [freeze
manifest](../G5-07/CODE_FREEZE_MANIFEST.json). The frozen source identities
in that manifest resolve at the full source SHA. The current branch has no
executable/build-input difference from that source. The original successful
build log and provenance match; the JAR was not rebuilt.

## File and protocol comparison

The two bundle inventories have the same 21 paths. Exactly 18 files are
byte-identical: 17 benchmark kit files and `schema.sql`. The only changed paths
are `application.jar`, `build/build-provenance.json`, and
`build/maven-build.txt`, all explained by the approved application treatment.
No configuration, workload, schema or harness drift was found.

| Static lock | BEFORE and AFTER SHA-256 | Verification |
| --- | --- | --- |
| Schema | `287a0b47c078386182ff1ccc691c7ab2d908e30fb0c578531d9e56f4ee7aa870` | Bundle and frozen source match |
| Configuration | `e257ab3d71b73377d40cc85612e10f5e999ce8b55b00b3adff6075489a5fa2e1` | Full JSON bytes match |
| Workload source aggregate | `c773850351f0cc5d337ba96a5fef5774a6871abf99aa1054a722ae528164397f` | Recomputed from AFTER kit |
| W1 | `50e0e4386d5561d3c405a5a0ee33f9d9a3ac9846727bbdd360a67460285c739b` | Exact bytes |
| W2 | `8d491590d16176a4a506cc9c938b1a8aadfadce67807f3d054ca2ce9252a6969` | Exact bytes |
| W3 | `00e1cc114bb1992b17c2d8483b5b8e05de13de92421f47bfd8f3d64bdd3a2d11` | Exact bytes |
| Expected runtime dataset | `ce932b243cbfb16c34935ece3deb9f9e6479da34ab6828d93b2903f9538839b4` | Lock recorded; AFTER dataset not yet measured |

The unchanged configuration JSON retains the BEFORE runtime parameters,
workload durations and rates, expected Java 21.0.13 / MySQL 8.4.13 / k6
0.55.2 versions, and the libaio package/library checksums. These lock values
agree with the selected BEFORE run's measured toolchain. The G5-07 JAR was
built on Oracle JDK 21.0.12; this is build provenance and is not the Kaggle
runtime Java version. Runtime binary hashes cannot be inferred from that build.

## Comparator selection and allowed differences

The accepted Intel baseline used
`benchmarks/phase2/kaggle/compare_manifests.py` from the repository. Its Git
blob `b46b9e38481a9f4d69e1038abe7df6a889985f1c` is identical at the
baseline-lock commit `5f5e0d03e6815523e65f321c0f00d1f4b89fb042` and
the current branch; file SHA-256 is
`92c9f7bbcd5dfb773a6f910f4d6a139a6c2fe0109dadd7abc115a54ca18d3bba`.
The official notebook, repository runtime, comparator, configuration, profiles
and workloads are unchanged from that baseline-lock commit.
It compares 30 fields: hardware, runtime toolchain, configuration, workload
and dataset. It allows at most 1 MiB of host-visible `MemTotal` difference
while requiring exact cgroup memory limits. It strips only the run-specific
executable path preceding MySQL's `Ver` output; the version content and
`mysqld` binary hash must still match. It reports source/JAR SHA values as
treatments rather than requiring BEFORE and AFTER to share them. The BEFORE
versus AFTER application source and JAR are the approved treatment; run IDs,
timestamps and repository SHA are provenance, not comparability locks.

**Inherited comparator finding.** The historical comparator embedded in the
byte-locked G2 bundle has SHA-256
`b43a75b5725f40cb6e5e78140f6aa9766059e6693936ba0b3595171b1cb320f4`.
When applied to the three accepted BEFORE runs, it reports three false
mismatches: 4,096 bytes of `MemTotal` in run 2 and the run-specific MySQL paths
in runs 2 and 3. The newer repository comparator was already used for BEFORE
acceptance and is the one to use for later AFTER manifest classification.
The AFTER bundle deliberately retains the historical file to preserve its
18/18 byte lock. This finding does not block G6-03 smoke. Using the embedded
historical comparator for final Intel classification would be a blocker.

## Runtime gates and readiness

Two of the comparator's 30 equality fields are verified statically:
`locks.configuration_sha256` and `locks.workload_source_sha256`. The remaining
28 require a real AFTER Kaggle manifest: 16 hardware fields, 11 runtime
toolchain fields, and the generated dataset checksum. The runtime must also
verify the transferred JAR/bundle manifest, actual portable toolchain and
libaio bytes, initial dataset/reset hashes, Intel CPU/cgroup/OS/kernel/image
fingerprint and the applicable official comparator result. None is claimed
as passed here. [COMPATIBILITY_EVIDENCE.json](COMPATIBILITY_EVIDENCE.json)
lists every pending comparator field and the locked BEFORE fingerprint.

The candidate bundle is **technically ready to be transferred and checked in
a G6-03 smoke session**: no static lock or provenance blocker was found. The
tracker's formal dependency gate remains open: G6-01 is `IN_PROGRESS` pending
review, and G6-02 remains `IN_PROGRESS` until its acceptance and workflow
conditions are met. Do not mark an AFTER run Intel-comparable or begin an
official benchmark from this report alone.
