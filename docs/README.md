# Documentation

[Project home](../README.md) · [Get started](start-here.md) · [Roadmap](roadmap.md) · [Releases](releases.md) · [Support](../SUPPORT.md)

Choose the smallest route that matches your task. You do not need to read
every guide.

The default route remains [Get started](start-here.md): initialize, preview,
pack, inspect and verify. Workspace and continuity are optional.

## Start here

| You need… | Read |
|---|---|
| Installation, a first package, updates or removal | [Install and update 2.0.0](install-and-update.md) · [Get started](start-here.md) |
| A short explanation of the product | [How it works](how-it-works.md) · [Knowledge and search](knowledge-layer.md) |
| Latest release and current work | [2.0.0 release](release-2.0.0.md) · [Current work](roadmap.md) |
| v2.0.0 release | [Release scope](release-2.0.0.md) · [Release status](releases.md) |
| Earlier development plans | [1.8.4 qualification roadmap](roadmap-1.8.4.md); [1.8.3 release roadmap](roadmap-1.8.3.md); [1.8.2 release roadmap](roadmap-1.8.2.md); [1.8.1 release roadmap](roadmap-1.8.1.md); [1.8.0 release roadmap](roadmap-1.8.0.md); [Roadmap](roadmap.md); [complete historical plan](roadmap-plan.md) |
| Published software versus future work | [Releases and current status](releases.md) |
| Help with a failure | [Troubleshooting](troubleshooting.md) · [Support](../SUPPORT.md) |

Current published package: **2.0.0**. See the [2.0.0 release scope](release-2.0.0.md)
for the search removal, QMD boundary, platform coverage and evidence. Earlier
[1.8.6](release-1.8.6.md), [1.8.5](release-1.8.5.md), [1.8.4](release-1.8.4.md)
and [1.8.1](release-1.8.1.md) release scopes retain their original compatibility
and installation evidence. See the [QMD migration](migrate-to-qmd.md) for
optional direct retrieval and the explicitly scoped removal of old derived
search files.

## Core package guides

New to the workflow? Start with the [visual tour](visual-tour.md) for local
knowledge, an optional GitHub copy, readable notes and small-to-mega task planning.

For selecting local files and preparing reviewable context.

- [Core commands](core.md) — initialize, preview, pack and verify.
- [Context packages](context-packets.md) — files, budgets, hashes and source drift.
- [Security in plain language](security.md) — privacy, exclusions and limitations.
- [Knowledge and search](knowledge-layer.md) — remaining project records and direct QMD retrieval.
- [One-off QMD migration](migrate-to-qmd.md) — replace local OPENCNTX search with direct QMD.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/docs/opencntx-overview-dark.svg">
  <img src="../assets/docs/opencntx-overview.svg" alt="Select local files, review a small context package, verify exact bytes and choose whether to share">
</picture>

## Stable workspace guides

For longer projects that need more structure than one context package.

- [Workspace](workspace.md) — project structure, source capture and recovery.
- [Chapters and catalog](chapters-and-catalog.md) — reviewed knowledge and local indexing.
- [Context navigation](context-navigation.md) — relevant context for one task.
- [Media and derived text](media.md) — register externally produced text.
- [Privacy, storage and lifecycle](privacy-storage-lifecycle.md) — compatibility, cleanup and restore.
- [Bounded workspace order](layout.md) — read-only root, ownership and duplicate audits.
- [Knowledge and search](knowledge-layer.md) — remaining project records and direct QMD retrieval.

## Workflow and resumption

These guides describe your project workflow, not OPENCNTX's development roadmap.

- [Roadmap continuity and AUTO PILOT](continuity.md) — native task state, evidence and handoff.
- [Project roadmap routing](project-roadmaps.md) — small steps, child roadmaps, return anchors, and bounded context.
- [Goal-bound workflows](goal-bound-workflows.md) — request, action and outcome binding.
- [Adaptive AI workflow](adaptive-ai-workflow.md) — existing host contracts, storage and presentation boundaries. The [optional Codex presentation adapter](codex-presentation-adapter.md) is host-specific and does not change the provider-neutral core.
- [Playbooks and roles](playbooks-and-roles.md) — methods and permitted actions.
- [OWNER flow](owner-flow.md) — proposal, authority, review and closure.

The routing rules are implemented as a provider-neutral Python API. They do not
imply that every host has connected that API to its own chat interface.

## Reference and maintenance

- [Commands](commands.md) — exact CLI syntax.
- [One-off QMD migration](migrate-to-qmd.md) — scoped QMD setup and obsolete index cleanup.
- [FAQ](faq.md) · [Glossary](glossary.md) — short answers and terminology.
- [Contracts and compatibility](contracts-and-compatibility.md) — public surface and durable formats.
- [Platforms and CI](platforms.md) — supported environments and evidence limits.
- [Release artifacts](release-artifacts.md) — builds, checksums and provenance.
- [Visual system](visual-system.md) · [Brand guide](brand.md) — accessible presentation and assets.
- [1.8.4 release scope](release-1.8.4.md) · [1.8.4 qualification roadmap](roadmap-1.8.4.md) — audit fixes and mandatory release evidence.
- [1.8.3 release scope](release-1.8.3.md) · [1.8.3 roadmap](roadmap-1.8.3.md) · [1.8.2 release scope](release-1.8.2.md) · [1.8.2 roadmap](roadmap-1.8.2.md) · [1.8.1 release scope](release-1.8.1.md) · [1.8.1 roadmap](roadmap-1.8.1.md) · [1.8.0 release scope](release-1.8.0.md) — delivered behavior and release gates.
- [Contributing](../CONTRIBUTING.md) · [Changelog](../CHANGELOG.md) — development and history.

## Product boundary

[Legacy recovery without a Codex reset](legacy-recovery.md) describes the
retained legacy staging route and its deliberate safety boundaries.

OPENCNTX creates local, explicit, verifiable files. It does not call an AI,
choose a provider, upload context or execute supplied content. Reviewed output
can be used with tools that accept text or files.

Use [Security Policy](../SECURITY.md) for the exact safety boundary and private
vulnerability reporting. Use [Support](../SUPPORT.md) for ordinary questions.

[Back to project home](../README.md)
