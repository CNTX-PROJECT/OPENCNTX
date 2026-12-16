# OPENCNTX 1.8.7

> Release candidate. Until the immutable v1.8.7 tag and GitHub Release assets
> are published, v1.8.6 remains the current installable release.

This candidate contains bounded fixes and presentation improvements while
preserving the provider-neutral, local-first runtime and existing v1 contracts.

## Candidate scope

- Reduce repeated path-alias checks on no-op search-index builds while keeping
  scanner and output-path safety checks in place.
- Return the original matching passage for accent-insensitive search terms such
  as `cafe` matching `café`.
- Require authorized visual intent as well as an approved review before visual
  integration writes. An approved review cannot override `NOT_AUTHORIZED`.
- Add Dutch labels and unavailable-value text to the versioned v2 host-footer
  presentation route. The existing v1 footer format and English rendering stay
  unchanged.
- Improve the optional Codex continuation-card adapter. It reads the newest
  recognized token event from the end of the supplied transcript, reduces
  prompt-context size, recognizes common exact-only requests in four languages,
  and activates visual guidance for concrete design work. It uses only
  `UserPromptSubmit`; it does not add a `Stop` continuation or a response-repair
  turn.

The Codex adapter is optional and host-specific. It does not change OPENCNTX's
provider-neutral core, call a model API, or guarantee that a model follows the
presentation prompt. A fresh Codex Desktop UI session and human inspection of a
rendered Obsidian view are not claimed as automated release evidence.

## Compatibility and distribution

- Python source compatibility remains 3.11–3.14.
- Existing project data and closed v1 formats remain supported.
- The regular public distribution route is the GitHub Release wheel and source
  archive with `SHA256SUMS` and `BUILD-RECORD.json`.
- OPENCNTX is not published to PyPI or TestPyPI.

## Measured no-op index run

On one Linux/Python 3.14 host, a synthetic corpus of 1,000 Markdown files
(2,648,000 source bytes) was indexed once and then measured across nine warm
no-op runs. The v1.8.6 code had a 71.671 ms median and 74.192 ms maximum; the
candidate had a 45.630 ms median and 47.331 ms maximum. Each run read zero
source files, reused all 1,000 records, and left managed output bytes and
modification times unchanged. This is a single-host synthetic comparison, not
a general hardware performance guarantee.

## Qualification

Release qualification is tied to the exact tagged commit and the four uploaded
assets. It must include the complete Windows and Ubuntu CI matrix, installed
artifact smoke checks, managed-update acceptance from v1.8.6 on both systems
with Python 3.12, and exact artifact checksums. The release page and
[publication record](publication.json) will identify the actual tag, commit,
asset hashes, and qualification results after publication.
