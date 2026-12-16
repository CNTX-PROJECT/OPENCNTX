# OPENCNTX 1.8.7

Published on 2026-12-16 as the regular [GitHub Release](https://github.com/CNTX-PROJECT/OPENCNTX/releases/tag/v1.8.7) from immutable tag `v1.8.7`.
The tag points to source commit `9054fa37bf59d69c1548f610f536c3d64570824c` and tree `69e040f74e12505dafa36c415558bf6e430ca22c`.

## Shipped scope

- Reduce repeated path-alias checks on no-op search-index builds while keeping scanner and output-path safety checks in place.
- Return the original matching passage for accent-insensitive search terms such as `cafe` matching `café`.
- Require authorized visual intent as well as an approved review before visual integration writes. An approved review cannot override `NOT_AUTHORIZED`.
- Add Dutch labels and unavailable-value text to the versioned v2 host-footer presentation route. The existing v1 footer format and English rendering stay unchanged.
- Improve the optional Codex continuation-card adapter. It reads the newest recognized token event from the end of the supplied transcript, reduces prompt-context size, recognizes common exact-only requests in four languages, and activates visual guidance for concrete design work. It uses only `UserPromptSubmit`; it does not add a `Stop` continuation or a response-repair turn.

The Codex adapter is optional and host-specific. It does not change OPENCNTX's provider-neutral core, call a model API, or guarantee that a model follows the presentation prompt. A fresh Codex Desktop UI session and human inspection of a rendered Obsidian view were not performed as release checks.

## Compatibility and distribution

- Python source compatibility remains 3.11–3.14.
- Existing project data and closed v1 formats remain supported.
- The regular public distribution route is the GitHub Release wheel and source archive with `SHA256SUMS` and `BUILD-RECORD.json`.
- OPENCNTX is not published to PyPI or TestPyPI.

## Measured no-op index run

On one Linux/Python 3.14 host, a synthetic corpus of 1,000 Markdown files (2,648,000 source bytes) was indexed once and then measured across nine warm no-op runs. The v1.8.6 code had a 71.671 ms median and 74.192 ms maximum; v1.8.7 had a 45.630 ms median and 47.331 ms maximum. Each run read zero source files, reused all 1,000 records, and left managed output bytes and modification times unchanged. This is a single-host synthetic comparison, not a general hardware performance guarantee.

## Qualification

The [GitHub Actions run](https://github.com/CNTX-PROJECT/OPENCNTX/actions/runs/49869247165) completed successfully with 62 of 62 jobs and no failures. It ran on PR head `16e2de6101795ed6ce7b008012c5972afbd4f925`; that commit has the same source tree as the published tag. The matrix covers Windows and Ubuntu with Python 3.11–3.14, legacy compatibility, managed updates and installed-artifact checks. Managed updates from the exact published v1.8.6 wheel passed on Windows and Ubuntu with Python 3.12.

The wheel and source archive were built from the tagged source using `build==1.3.0`, `setuptools==84.1.0`, and CPython 3.14.10. Both passed install smoke checks. The build record reports byte-identical wheel builds and identical source-archive contents. Raw source-archive bytes did not reproduce. The record is unsigned and does not establish publisher identity. Exact release IDs, artifact hashes and rollback identity are in [publication.json](publication.json).

A separate Linux/Python 3.14 managed-installation simulation started from the exact v1.8.6 wheel and passed. It completed the initial v1.8.7 transition, ten same-version reapply cycles, a rollback probe that restored v1.8.6, and project-file preservation checks. The project-file and runtime checks in this simulation are local evidence. Human inspection of the Codex Desktop interface and rendered Obsidian output remains unverified.
