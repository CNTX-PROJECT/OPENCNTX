# OPENCNTX 2.0.0 — release scope

This page describes the 2.0.0 release scope. Check [release status](releases.md)
and [install and update](install-and-update.md) for the current download,
artifact hashes and exact installation route.

## Breaking changes

- Remove `opencntx knowledge index build/status/search` and
  `opencntx preview-search`.
- Remove OPENCNTX's local FTS5 and metadata search implementations, their
  derived indexes.
- Use QMD directly for keyword and optional semantic document retrieval.
  QMD, Node.js, and QMD models are not Python package or CI dependencies.

Follow the [one-off QMD migration](migrate-to-qmd.md) only if you use OPENCNTX
search. Set up an explicitly scoped QMD collection and verify retrieval before
removing old search-derived files. QMD and Node.js are not included in the
OPENCNTX package. Source files and other `.opencntx` records remain unchanged.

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

Before a managed update, inspect the existing installation and stage the exact
current wheel and its published SHA-256 as the rollback artifact. Package
rollback does not restore any separately removed project data. Use the exact
commands in the current [installation guide](install-and-update.md).

Install only the wheel attached to the [v2.0.0 GitHub Release](https://github.com/CNTX-PROJECT/OPENCNTX/releases/tag/v2.0.0)
and verify it against that release's `SHA256SUMS`. The source archive and
`BUILD-RECORD.json` are attached to the same immutable release. OPENCNTX is not
distributed through PyPI or TestPyPI.
