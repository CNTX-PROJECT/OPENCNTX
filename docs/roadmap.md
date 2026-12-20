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
data and should not block small, evidence-backed changes.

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
- **Evaluate before replacing:** compare the current local FTS5 search with
  [QMD](https://github.com/tobi/qmd) on a small fixed public-docs fixture.
  Compare result relevance, freshness, output shape, setup cost, and latency.
  QMD can be used lexically without its model pipeline, but it still brings a
  Node-based toolchain. Do not add it to the core; if it wins and preserves
  source-integrity behavior, prefer a documented external integration and
  retire redundant search code after evidence.
- **Defer:** broad host adapters, universal live-host qualification, agent
  orchestration, semantic search models, and another index/service layer until
  a concrete workflow shows value that `rg`, QMD, or existing host tools do not
  provide. OpenCtx is archived upstream, so it is not a suitable integration
  foundation ([repository status](https://github.com/sourcegraph/openctx)).

## Integration boundary

The Codex adapter is optional and Codex-specific. It does not change the provider-neutral core, call a model API, guarantee model compliance or establish equivalent behavior in other hosts. Automatic native hooks and universal live-host qualification remain outside the published scope.

## Historical planning

[History and maintenance](history.md) contains earlier release roadmaps and the historical reliability plan. Their original checks and measurements remain unchanged. New publication is not permission to mark old work retrospectively complete.
