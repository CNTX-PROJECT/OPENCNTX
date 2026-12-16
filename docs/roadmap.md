# Current work

[Project home](../README.md) · [Documentation](README.md) · [Published release](releases.md) · [History](history.md)

## Orientation

Current published release: **v1.8.7**. It improves local no-op indexing, accent-insensitive search, visual authorization and versioned footer presentation while preserving the provider-neutral core and existing v1 formats. It does not complete the remaining product roadmap.

This page is the current development overview. Historical task lists are records, not active instructions. It does not authorize changes to private project files or installed runtimes.

## Delivered product

The regular v1.8.7 package and immutable artifacts are published. The release adds scoped search and adapter improvements, optional Codex presentation guidance and Dutch v2 footer labels. The core remains local-first and provider-neutral. See [release status](releases.md) and the [v1.8.7 scope and qualification](release-1.8.7.md) for artifact identity and evidence boundaries.

## Remaining product work

| Priority | Outcome | Required evidence |
|---|---|---|
| 1 | Report missing mandatory context instead of false readiness. | Multi-source, long-task and insufficient-budget cases. |
| 2 | Improve visual and footer integration across hosts while preserving the universal core. | Versioned provider-neutral contracts, explicit host telemetry, rollback tests and per-host validation. |
| 3 | Verify human-facing visual output in the intended desktop and notes-app workflows. | Fresh owner-reviewed desktop session and human inspection of the rendered Obsidian page. |
| 4 | Measure performance on representative real projects after the synthetic v1.8.7 comparison. | Fresh owner-approved corpus, bounded measurements and no source-content disclosure. |

## Integration boundary

The Codex adapter is optional and Codex-specific. It does not change the provider-neutral core, call a model API, guarantee model compliance or establish equivalent behavior in other hosts. Automatic native hooks and universal live-host qualification remain outside the published scope.

## Historical planning

[History and maintenance](history.md) contains earlier release roadmaps and the historical reliability plan. Their original checks and measurements remain unchanged. New publication is not permission to mark old work retrospectively complete.
