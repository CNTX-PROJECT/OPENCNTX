# OPENCNTX 2.0.0 — Unreleased candidate

This is the current development release note. No 2.0.0 artifact is published.
The latest published package is v1.8.7; see [release status](releases.md).

## Breaking changes

- Remove `opencntx knowledge index build/status/search` and
  `opencntx preview-search`.
- Remove OPENCNTX's local FTS5 and metadata search implementations, their
  derived indexes, and search-only regression suites.
- Use QMD directly for keyword and optional semantic document retrieval.
  QMD, Node.js, and QMD models are not Python package or CI dependencies.
- Drop CI jobs that reinstall historical OPENCNTX releases and run old writer
  compatibility matrices. Current CI checks Python 3.11 and 3.14 on Ubuntu and
  Windows, plus one Linux quality, security, and artifact-smoke job.

Follow the [one-off QMD migration](migrate-to-qmd.md). Source files and other
`.opencntx` records remain unchanged.

## Why

The small public-docs comparison found that QMD hybrid search improved target
recall on its 12-query fixture. Its full expansion/reranking mode tied hybrid
on the matched subset and was slow on CPU. Keep QMD external, start with its
BM25 mode, and add local embeddings only when a representative corpus benefits.

## Retained scope

The `init` → `pack` → `verify` path remains the product's clearest distinct
workflow: select local files, create a bounded package, then verify recorded
bytes. The remaining explicit knowledge commands are still available but do
not provide search. The roadmap tracks whether these workflows have recurring
value; if not, archiving OPENCNTX is preferable to adding more layers.
