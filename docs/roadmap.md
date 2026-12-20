# Current work

[Project home](../README.md) · [Documentation](README.md) · [Published release](releases.md) · [History](history.md)

## Orientation

Current published release: **v1.8.7**. It improves local no-op indexing, accent-insensitive search, visual authorization and versioned footer presentation while preserving the provider-neutral core and existing v1 formats. It does not complete the remaining product roadmap.

This page is the current development overview. Historical task lists are records, not active instructions. It does not authorize changes to private project files or installed runtimes.

## Delivered product

The regular v1.8.7 package and immutable artifacts are published. The release adds scoped search and adapter improvements, optional Codex presentation guidance and Dutch v2 footer labels. The core remains local-first and provider-neutral. See [release status](releases.md) and the [v1.8.7 scope and qualification](release-1.8.7.md) for artifact identity and evidence boundaries.

## Current open items

**Next:** make missing mandatory context visible so readiness cannot look
complete when required sources are absent. **Deferred:** verify the rendered
experience with an owner and measure performance on a representative,
owner-approved corpus. These checks need real host review or private project
data and should not block small, evidence-backed changes. **Completed:** the
public-docs QMD comparison below; it does not justify replacing the core search.

## Evidence and acceptance

| Priority | Outcome | Required evidence |
|---|---|---|
| 1 | Report missing mandatory context instead of false readiness. | Multi-source, long-task and insufficient-budget cases. |
| 2 | Verify human-facing visual output in the intended desktop and notes-app workflows. | Fresh owner-reviewed desktop session and human inspection of the rendered Obsidian page. |
| 3 | Measure performance on representative real projects after the synthetic v1.8.7 comparison. | Fresh owner-approved corpus, bounded measurements and no source-content disclosure. |

## Keep, rework, and defer

- **Keep:** local context selection, preview, packaging, freshness checks, and
  safe adoption with explicit provenance. They provide a useful inspectable
  workflow without requiring a model, remote service, or new host runtime.
- **Rework:** keep Codex skills on demand. Treat the `UserPromptSubmit` footer
  hook as opt-in because it changes ordinary response shape and adds context
  on eligible prompts.
- **Keep:** local FTS5 as the default. The QMD comparison below found a useful
  semantic-search gain on a small fixture, but QMD's full pipeline adds model
  downloads and CPU cost, and its indexed content stayed searchable after a
  source edit until refreshed. Keep QMD as an optional external tool for users
  who need semantic discovery; do not add an adapter or duplicate index until
  a real workflow justifies the maintenance.
- **Defer:** broad host adapters, universal live-host qualification, agent
  orchestration, semantic search models, and another index/service layer until
  a concrete workflow shows value that `rg`, QMD, or existing host tools do not
  provide. OpenCtx is archived upstream, so it is not a suitable integration
  foundation ([repository status](https://github.com/sourcegraph/openctx)).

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
ran; OPENCNTX's strict status reported the source as stale and withheld the
snippet until rebuild. QMD returns compact document, line, and snippet results;
OPENCNTX also reports digest-bound freshness state and output-budget metadata.
QMD documents BM25, vector, hybrid and reranked search as separate modes in its
[project README](https://github.com/tobi/qmd).

## Integration boundary

The Codex adapter is optional and Codex-specific. It does not change the provider-neutral core, call a model API, guarantee model compliance or establish equivalent behavior in other hosts. Automatic native hooks and universal live-host qualification remain outside the published scope.

## Historical planning

[History and maintenance](history.md) contains earlier release roadmaps and the historical reliability plan. Their original checks and measurements remain unchanged. New publication is not permission to mark old work retrospectively complete.
