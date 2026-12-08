## G5-07 Code Freeze candidate

This PR publishes the G5-01 through G5-06 acceptance review, the candidate source-to-JAR binding, and the G5-05/G5-06 tracker closure. It does **not** mark G5-07 or M4 DONE, record Hoang's approval, or start G6.

- Full application source SHA: `780193d86361833453c771c74174de83f9b55c0b` (PR #15 merge; unchanged executable/build input identities from the accepted G5 source).
- Directly measured JAR SHA-256: `75cb655a9fb708252adbf19ca344f8feb374648565e0088d779c1ddf36956436`; size 66,985,480 bytes.
- Build: Maven wrapper 3.9.11, Oracle JDK 21.0.12, `clean package` with tests skipped; exit 0. No G5 test was rerun. An initial command-argument failure before compilation is retained in the evidence log.
- Preserved JAR: read-only local copy outside the repository and `target/`, recorded in `ARTIFACT_COPY.json`; JAR bytes are not in Git. Every transfer or AFTER bundle must check the same SHA-256.
- Review: G5-01 275/275 (including architecture/Auth), G5-02 272/272, G5-03 C1 45/45 plus C2/C4/NOWAIT/integrity, G5-04 8/8 with three SELECTs, G5-05 16/16 Docker/API/OpenAPI/cleanup, G5-06 NO_FIX_NEEDED with zero unresolved mandatory/P0/P1 defect.
- Nonblocking limits remain documented: CRLF versus Git LF, cached Docker build, earlier owner-reported JAR checksum, and source/runtime scope of historical evidence.

Evidence: `docs/phase2/evidence/G5-07/ACCEPTANCE_REVIEW.md`, `CODE_FREEZE_MANIFEST.json`, `MEASUREMENT.json`, `ARTIFACT_COPY.json`, build logs and `SHA256SUMS`.

**Reviewer request:** Hoang should review the exact source/JAR binding and G5 acceptance record, then record an actual G5-07/M4 decision. Until approval, this is a candidate only and AFTER benchmark use is not authorized.
