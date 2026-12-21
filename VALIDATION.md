# Validation report

## Verified locally

- Python 3.13.5 source compilation: passed.
- Offline unit suite: 32/32 passed (13 structural checks, 12 response-verifier checks, 7 mock Lambda checks).
- Pydantic 2.13.5 used for local schema tests.
- Original license, Lambda handlers, Gateway schema, catalog and reflection are unchanged.
- All 25 historical evidence files are preserved in the separate untouched private archive and individually indexed by SHA-256 in EVIDENCE_INVENTORY.md.
- The original refund fixture emits a datetime.utcnow deprecation warning; its source is preserved as supplied.

## Not verified / publication gates

- Original authorship, third-party course-fixture redistribution rights, and historical evidence ownership.
- Full dependency resolution, imports, live AWS SDK compatibility, new cloud deployment and six end-to-end scenarios.
- GitHub-hosted Actions execution, dependency/security scanning on the actual repository, and production security.
- Runtime consent behavior and debug-trace changes require a fresh sandbox test. Offline tests execute isolated functions from main.py, not the complete cloud runtime.

This is an educational derivative, not a production-ready application. Do not claim a perfect score, independently verified sole ownership, or successful fresh AWS deployment based on this report.
