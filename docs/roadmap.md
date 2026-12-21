# Current work

[Project home](../README.md) · [Documentation](README.md) · [Published release](releases.md) · [History](history.md)

## Orientation

Current published release: **v2.0.0**. This major release removes OPENCNTX's local search engine and uses QMD as an external retrieval tool.

This page is the current development overview. Historical task lists are records, not active instructions. It does not authorize changes to private project files or installed runtimes.

## Delivered product

The immutable v2.0.0 package and artifacts are published. Its exact source passed the Ubuntu and Windows Python 3.11–3.14 matrix and the quality, security and package-smoke job. An isolated Linux/Python 3.14 managed install moved from the exact v1.8.7 wheel to 2.0.0 and back to 1.8.7 with each checksum verified. Current source retains the selected-file `init` → `pack` → `verify` path. QMD handles optional note retrieval outside this package. See [release status](releases.md), the [2.0.0 scope](release-2.0.0.md), and the [installation evidence](install-and-update.md).

## Current open items

**Next:** use the one-off migration to set up direct QMD retrieval for actual
project work and check whether the `rg` / QMD split is useful. **Then:** establish
whether the `init` → `pack` → `verify` workflow solves a recurring problem. If
it does not, archive OPENCNTX instead of rebuilding search or orchestration.
**Deferred:** add no adapter, MCP server, embedding model, or orchestration
layer without a specific task and evidence of value.

## Evidence and acceptance

| Priority | Outcome | Required evidence |
|---|---|---|
| 1 | Confirm a direct QMD setup helps the owner's real retrieval tasks. | Scoped collection, representative queries, source freshness and measured model/storage cost. |
| 2 | Confirm OPENCNTX's package/verify path solves a recurring problem. | A real task where bounded selection or digest verification adds value beyond files, Git, and host context. |
| 3 | Decide whether to retain or archive the project. | Keep only if item 2 is demonstrated; otherwise stop product work. |

## Keep, remove, and defer

- **Keep:** the small, inspectable file-selection, packaging, and verification
  path while it demonstrates a recurring use case. It can bound and verify a
  package independently of any search engine or model.
- **Removed in v2.0.0:** OPENCNTX's local FTS index, metadata search, and
  compact preview search. QMD provides external retrieval without another
  OPENCNTX index, freshness, CLI, schema, test, or support surface.
- **Use directly:** QMD for Markdown retrieval. Start with BM25 `qmd search`;
  add embeddings or reranking only for a demonstrated relevance need. Keep
  QMD outside this Python package and CI.
- **Keep agent instructions on demand:** use the official QMD skill or CLI
  when searching. Add its MCP server only to hosts that need direct tool
  access. Avoid an OPENCNTX wrapper, agent hook, always-on MCP, or another
  index-maintenance job.
- **Defer:** broad host adapters, automatic synchronization, and generic
  orchestration. If the remaining package workflow has no recurring user,
  archive this project instead of expanding its scope.

## QMD comparison (2026-12-20)

Same 70 public Markdown files (397 KB), 12 manually labelled queries, and
top-five target-hit scoring. The QMD run used v2.9.0 on Node 22.24.0. Each
query has one expected document, so these numbers measure whether that target
was found, not full relevance. Results are
exploratory; validate on a representative, owner-approved corpus before
changing defaults.

| Search mode | Target hit@5 | MRR | Scope |
|---|---:|---:|---|
| OPENCNTX FTS5 | 7/12 (58.3%) | 0.486 | 12-query baseline |
| QMD BM25 | 7/12 (58.3%) | 0.479 | 12 queries |
| QMD vector | 9/12 (75.0%) | 0.650 | 12 queries |
| QMD hybrid (BM25 + vector) | 11/12 (91.7%) | 0.597 | 12 queries |
| QMD full (query expansion + reranking) | 4/4 (100%) | 0.688 | Same four-query subset as hybrid; tied hybrid |

Semantic search improved target recall on this fixture. Hybrid found two more
targets in the top five than vector search, while vector search ranked targets
slightly higher on average. Full mode did not improve on hybrid in the matched
four-query reranking check. A separate 12-query full-mode run was stopped after
more than six minutes on CPU without finishing, so full-mode throughput remains
unproven. Warm CLI medians were 119 ms for QMD BM25 and 275 ms for OPENCNTX
FTS5 (84 measured calls each, including process startup); these are small-fixture
observations, not a general performance claim.

The isolated QMD install occupied 934 MB before model files; downloaded model
files totalled about 2.13 GB. CPU embedding used about 3 GB resident memory.
On an edited-source check, QMD returned its cached old snippet until `qmd update`
ran; the removed OPENCNTX engine reported stale state and withheld snippets
until rebuild. QMD returns compact document, line, and snippet results. A small
isolated status/vector-search smoke passed on Node 26.15.0. Current Node.js
guidance lists the 26.x line as LTS; the benchmark itself was not rerun under
that line. QMD remains external, so the Python package and its CI do not
install Node. See QMD's [project README](https://github.com/tobi/qmd).

## Integration boundary

The Codex adapter is optional and Codex-specific. It does not change the provider-neutral core, call a model API, guarantee model compliance or establish equivalent behavior in other hosts. Automatic native hooks and universal live-host qualification remain outside the published scope.

## Historical planning

[History and maintenance](history.md) contains earlier release roadmaps and the historical reliability plan. Their original checks and measurements remain unchanged. New publication is not permission to mark old work retrospectively complete.
