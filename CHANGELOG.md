# Changelog

## Unreleased

## 2.0.0 - 2026-12-21

Published as the regular GitHub Release from immutable tag `v2.0.0` at source
commit `a27b837361b49ced700a9f451349edacd51c1939`. Removes OPENCNTX's local
FTS5 and metadata search implementations, their derived indexes, and the
`knowledge index` / `preview-search` commands. Use QMD directly for optional
document retrieval; QMD, Node.js and models remain outside the package and CI.
The selected-file `init` → `pack` → `verify` path remains. The release runs the
Ubuntu and Windows Python 3.11–3.14 matrix plus the quality, security and
artifact-smoke job. See the [2.0.0 release scope](docs/release-2.0.0.md) and
[install guide](docs/install-and-update.md).

- Start the 2.0 line: remove OPENCNTX's local index/search and compact search
  command. Use QMD directly for retrieval; OPENCNTX has no QMD or Node runtime
  dependency. See the [one-off migration](docs/migrate-to-qmd.md).
- Replace historical upgrade qualification with eight Python 3.11–3.14 test
  jobs on Ubuntu and Windows plus one quality, security, and artifact-smoke job.
- Adoption audits ignore generated `.opencntx/latest/` package files while
  continuing to report unresolved links in project-authored sources.

## 1.8.7 - 2026-12-16

Published as the regular GitHub Release from immutable tag `v1.8.7`. Fixes
visual integration authority handling and accent-insensitive result snippets,
reduces no-op index work, adds Dutch v2 footer rendering, and improves the
optional Codex adapter's telemetry lookup, context size, exact-output
recognition, and visual-task routing. Existing v1 contracts and the
provider-neutral core remain in place. See the [1.8.7 release scope](docs/release-1.8.7.md).

## 1.8.6 - 2026-09-18

Published as the regular GitHub Release from the immutable `v1.8.6` tag. Fail
closed when a source or managed-storage scan cannot read a directory. Protect
existing project files and managed outputs from index-output collisions.
Existing v1 formats and package contracts are retained. See the [1.8.6 scope](docs/release-1.8.6.md).

## 1.8.5 - 2026-09-17

Regular release: optional compact JSON output through `preview-search --compact`, retaining the existing engine and managed installer. [Release scope](docs/release-1.8.5.md) and [current status](docs/releases.md) describe the original artifact's limited qualification. The live source workflow is `CI_ACTIVE`; source checks do not retroactively change an immutable build record.

Publication maintenance aligns current guides, separates historical navigation, retains local compatibility inputs and checks links and runtime identity. The README now routes installations through the hash-verified start guide; that guide pins the published wheel checksum. The audit labels 1.8.5 as a regular limited-scope release, corrects Stable wording in the FAQ/continuity guide, and distinguishes the retained preview tag from a current GitHub Release entry. It does not replace published artifacts or implement all proposed product optimizations.


All notable OPENCNTX changes are recorded here.

## 1.8.4 - 2026-09-17

Audit hardening: contained and bounded knowledge I/O, conditional
technique updates, current evidence recall, generation-safe search publication,
FTS integrity, bounded JSON extraction, Unicode offsets, exact-first retrieval,
shared index snapshots and complete output envelopes. Adds opt-in portable
presentation and reversible reviewed visual text integration while preserving
closed v1 consumers. See [release notes](docs/release-1.8.4.md) and the
[qualification roadmap](docs/roadmap-1.8.4.md). Automatic native chat-host integration is explicitly outside this release scope;
native trust and live host qualification remain open follow-up work.

## 1.8.3 - 2026-09-16

Published GitHub release. This release adds a capability-detected local SQLite
FTS5 projection for full-text Markdown and JSON search, exact identifiers and
JSON paths, generated-output scope exclusion, UTF-16/BOM compatibility, raw
JSON fallback, incremental refresh and explicit freshness status. Search now
returns digest-checked heading-aware snippets with separate byte and estimated
token limits. Existing-project adoption discovers the full supported-text scope
and requires `AUDIT_THEN_BIND` with a reviewed preview digest for contextless
trees. The compatible v1 metadata index, managed installation, rollback,
English public surface and real-project `VISUAL_ARTIST` owner gate remain intact.

## 1.8.2 - 2026-09-16

Published GitHub release. This release makes the OPENCNTX-owned public surface
English across active source, CLI output, documentation, examples, tests,
fixtures and guidance. It adds a fail-closed public-language gate to local
quality checks and CI, preserves machine identifiers and durable-format
compatibility, and normalizes retained R9 fixture prose with rebound digest
evidence. Historical language codes remain accepted as compatibility input but
no longer produce a second OPENCNTX product language.

The 1.8.1 managed-installation, host-footer, adoption-audit and rollback
hardening remains intact. This release does not translate human-owned project
files, import Obsidian backups, enable host synchronization or close the real
project `VISUAL_ARTIST` takeover gate.

## 1.8.1 - 2026-09-15

Published GitHub release. This release aligns the
rendered footer telemetry separators with the owner-facing contract and
revalidates the managed installation/update route against the v1.7.6 offline
rollback artifact. Host-supplied telemetry remains explicit: missing values
must render as `not measured` or `unknown` instead of being invented. The
read-only installation inventory now recognizes the active
`.opencntx/latest/manifest.json` projection instead of reporting a packed
project as absent. The release also adds a closed, session-bound
`ocx-footer-host-envelope-v1` input route for complete host telemetry, rejects
partial or stale evidence, and handles a changed same-version wheel as a real
managed transition with exact rollback retention.
The release now serializes managed transitions with an OS-level operation lock,
validates wheel `METADATA`, `WHEEL` and `RECORD` contents before activation, and
adds a fail-closed adoption audit for case collisions, duplicate ordinals,
unresolved links, cycles and links/junctions. Adoption writes can be bound to a
reviewed preview digest and remain confined to the product-owned `.opencntx`
store.

## 1.8.0 - 2026-09-14

- Add a local hierarchical source index for Markdown, JSON, TOML, YAML and
  UTF-8 text, with stable IDs, parent/child depth, privacy, freshness and
  SHA-256 digests.
- Add typed link manifests and deterministic exact-first search with explicit
  score components, reason codes, byte budgets and loaded/referenced/skipped
  states.
- Add digest-bound technique cards, preview-first existing-project adoption
  manifests and a provider-neutral footer contract with exact JSON output.
- Keep the 1.7.6 core, workspace, continuity, layout and installer routes
  compatible; no external index, embedding, OpenSpec or Zvec runtime is added.
- Refresh public README, website, command reference, release scope, roadmap,
  installation and safety documentation to distinguish delivered behavior from
  future host integrations.

See the [1.8.0 release scope](docs/release-1.8.0.md) and the
[knowledge layer guide](docs/knowledge-layer.md).

## 1.7.6 - 2026-09-12

- Preserve owner decisions in bounded context plans and require explicit
  availability before referring to unchanged supporting context.
- Reject incomplete side-topic return anchors, prevent gapped child identifiers
  from reusing a reserved ordinal, and distinguish information and bootstrap recipes.
- Add standalone installation identity and runtime health probes covering actual
  import, version, help, checkpoint creation and fresh-process continuation.
- Stream component and legacy-recovery hashes instead of reading entire files.
- Require immutable historical writer regressions in Windows and Ubuntu CI,
  including the pre-1.6 writer protocol; mandatory cases cannot silently skip.

- Add the independent `opencntx-install` status/install/update/resume/repair
  entry point with semantic health, offline rollback and owned cleanup.
- Preserve exact task and step return anchors through three or more nested host
  inputs with idempotent acknowledgements.
- Test the exact 35,000,000-byte rollover policy and measure bounded context
  planning at 0, 100, 1,000 and 10,000 checkpoints.

See the [1.7.6 release scope](docs/release-1.7.6.md) and the
[installation and update guide](docs/install-and-update.md).

## 1.7.5 - 2026-09-12

Released engine and visual roadmaps. This release adds
deterministic task-size recipes, availability-aware context planning, explicit
safe-action gating, durable rollback resumption, isolated legacy recovery for
portable v1 stores, and the responsive English visual guide. It also fixes the
1.6.x downgrade/reset path: a valid retained v1 snapshot in a v2 envelope is
restored only in an isolated copy, leaving the source unchanged. The actual
1.6.0 through 1.6.3 writer matrix passed on the staged route.

## 1.7.4 - 2026-09-11

- Add deterministic project-aware task routing: short related work becomes a
  step immediately, related larger work extends the current child roadmap, and
  each distinct large outcome receives a new child roadmap under one master.
- Preserve exact roadmap and step return anchors when a side topic or rollover
  interrupts current work.
- Prefer continued safe execution while work remains; stop only for missing
  authority, a material owner choice, exhausted recovery, or bounded handoff.
- Add a byte-budgeted context load plan that always retains current anchors,
  references unchanged sources by SHA-256, and reports measured byte savings.
- Keep the routing layer host-supplied and provider-neutral: it neither guesses
  human intent nor starts an AI, host hook, or external action.
- Publish matching English guides, verified release assets, and immutable
  installation instructions for the exact `v1.7.4` tag.

## 1.7.3 - 2026-09-10

- Replace stale marker-file exclusion with a stable OS-backed writer lock that
  survives hard process termination without permitting simultaneous writers.
- Preserve a committed flow result across optional sync or diagnostic failure,
  so an identical retry cannot advance the next assignment.
- Keep stale answer-only verification read-only, restore a governed route after
  valid authority returns, and permit multiple concrete local targets.
- Detect parent, child, pattern and case-equivalent sidecar overlap and reject
  duplicate or overlapping transactional-update component paths.
- Retain up to 1,000 canonical Combo decisions while rendering a compact view;
  make exact adaptive-storage IDs reachable independently of scan order.
- Refuse sync materialization when source bytes differ from the reviewed digest,
  and reject duplicate capsule manifest paths.
- Keep connected resumption below its byte bound by linking full acceptance
  detail instead of copying every criterion into the current view.
- Add a managed generation reader that shares the update lock, plus hard-exit,
  retry, overlap, sync-drift, retention and compact-view regression evidence.
- Publish the matching English documentation, source tag, wheel, sdist,
  checksums and build record. Installation and host activation remain separate.

## Unreleased

- Continue the roadmap items explicitly not claimed by the 1.7.4 release scope.

## 1.7.2 - Unreleased roadmap candidate

Historical planning entry: revision 3 is superseded by the 1.7.3 plan above.
The source candidate version remains 1.7.2; this entry is not a software release.

- Publish planning revision 3 for the 1.7.2 update, based on the deeper review
  of 1.7.0 and 1.7.1. Retain N01–N24 and map all ten additional findings.
- Prioritize precise authority, idempotent progress, isolated optional failures,
  durable decisions, complete search coverage and generation-based updates.
- Align the public overview, English plan and landing-page references. Omit
  private notes and local evidence paths.
- Reserve source version 1.7.2 under the post-release version rule. All roadmap
  tasks remain planned; runtime behavior and published release 1.7.1 are unchanged.
  No software release, installation or host activation is performed.

## 1.7.1 - 2026-09-09

- Publish the detailed roadmap with six phases, 24 tasks, dependencies,
  acceptance criteria and explicit separation of release, installation and adoption.
- Replace the public roadmap overview and update current README, documentation
  and website references. Private paths and personal recovery notes are omitted.
- Publish this documentation version as a GitHub Release with wheel, sdist,
  checksums and a build record bound to the final release commit.
- Retain 1.7.0 runtime behavior. No roadmap feature, local installation or
  host activation is delivered by this release.

## 1.7.0 - 2026-09-09

- Align package/runtime version, current public documentation, installation
  examples, release links and artifact names on v1.7.0.
- Publish a clear release-scope and known-limitations statement.
- Retain v1.6.3 runtime behavior and existing data formats; no new automatic
  updater, host integration or token-saving algorithm is implemented here.
- The owner requested immediate publication before the new 32-task improvement
  roadmap and field pilot. Neither is claimed complete. See
  [release scope](docs/release-1.7.0.md).

Historical clarification: v1.6.3 was subsequently published on GitHub. Its
original candidate wording below describes its preparation state, not today's
latest release. Earlier tags and artifacts are not rewritten.

## 1.6.3 - 2026-09-09

Local candidate only; not published or installed. Stable distribution remains
v1.6.1 until a separately approved GitHub Release is created.

- Continue directly to the next bound roadmap assignment when AUTO PILOT is
  still valid, instead of requesting an unnecessary new OWNER prompt.
- Keep true roadmap completion, OWNER gates, blockers and recovery limits as
  explicit stop boundaries.

## 1.6.2 - 2026-09-09

Local candidate only; not published or installed. Stable distribution remains
v1.6.1 until a separately approved GitHub Release is created.

- Resume the original roadmap only after an exact temporary repair is delivered
  and its ready sibling retains the original outcome obligations.
- Reject ambiguous, unfinished, blocked or changed recovery instead of claiming
  that the parent roadmap has completed.
- Reserve a new version for every GitHub-reviewable change; an existing stable
  version is never reused.

## 1.6.1 - 2026-09-07

Stable release target. Published availability is established by the matching GitHub Release and verified artifacts.

- Connect current roadmap views, Combo and footer to native source revisions.
- Preserve original outcomes across repair and return, with semantic completion proof.
- Detect stale views, concurrent writers, missing bindings and pending exports.
- Add project/profile preflight to the existing transactional updater.
- Demonstrate the closed Windows reference host only; general host enforcement is unproven.

## 1.6.0 - 2026-09-06

### Added

- Added proportional `ANSWER_ONLY`, `LIGHT_TASK`, and `GOVERNED_FLOW`
  assessment with invariant hard guards and automatic fail-closed promotion.
- Added a four-stage recovery route with two bounded standard attempts followed
  by two whole-chain analyses that must use materially different approaches.
- Added a bounded, deterministic Combo Roadmap with atomic generations,
  stable identifiers, source-linked queries, pre-start comparison, history
  compaction, long-horizon sharding, and rollback receipts.

### Changed

- Continuity state v2 now preserves recovery evidence and distinguishes blocked
  chain work from independently skippable standalone work.
- Release quality now checks declared current-version surfaces, schema purpose,
  source-language portability, and a warning-only start-here threshold.

### Boundaries

- Distribution uses the exact immutable Git tag and four verified GitHub
  Release assets. Installation, adoption, and a real pilot remain separate
  OWNER decisions with their own evidence gates.

## 1.5.0 - 2026-09-06

### Added

- Added versioned goal bindings that retain original request provenance,
  revisions, exact action targets and outcome references against native state.
- Added proportional short/large/mega assessment, linked parent/child progress,
  source-derived coverage and synthesis that keeps incomplete outcomes visible.
- Added goal-bound followup, bounded recovery history and restart-safe handoff
  using the existing writer, checkpoint, evidence-object and acknowledgement routes.
- Added a closed Windows reference fixture host with exact-target physical
  checks; this is not general Codex tool interception or an automatically enabled hook.
- Added explicit v2 storage fencing and actual legacy reader/writer compatibility
  tests while preserving existing v1 schemas and historical fixture bytes.

### Fixed

- Preserve later user work and recovery sources during transactional rollback.
- Recover a completed Windows rename even when an error precedes internal
  bookkeeping, using held file positions and original-byte readback.
- Keep source absence, partial outcomes, stale revisions and unchanged failed
  action facts from being promoted to successful whole-goal completion.

### Boundaries

- Existing CLI routes and v1 durable reads remain supported; no runtime
  dependencies, mandatory storage migration or automatic host activation added.
- Physical fixture execution remains Windows-only. Free AI tools are advisory
  unless explicitly connected; no universal semantic or power-loss guarantee.
- Distribution remains exact Git tags and four GitHub Release assets, not PyPI.

## 1.4.0 - 2026-09-04

### Added

- Added the provider-neutral `VISUAL_ARTIST` role and closed visual-intent and
  joint-review contracts, paired with `BOUNDED_PERFECTION` and explicit human
  visual acceptance.
- Added one canonical token system, accessible component/state reference,
  task-first content map, product-wide surface inventory, and professional
  dependency-free local website source.
- Added deterministic visual quality, contrast, link, asset, performance and
  regression checks with mandatory human review for every baseline change.

### Changed

- Applied one restrained visual language and semantic text fallback across all
  OPENCNTX-owned human-facing surfaces while keeping third-party host chrome
  outside product ownership.
- Preserved the complete v1.3.0 command, durable-format, local-first, zero
  runtime-dependency and no-package-index boundaries.

## 1.3.0 - 2026-09-04

### Added

- Added locally proven provider-neutral contracts for durable execution state,
  restart and rollover continuity, plain-language presentation, transactional
  updates, adaptive storage, 4,000+ scale planning and risk-based assurance.
- Added an equivalent two-scope start choice for interactive and text-only
  hosts while preserving the direct `AUTO PILOT` expert route.
- Added opt-in contracts for specification companions and project-isolated
  continuity destinations; neither becomes a runtime dependency or grants
  publication authority.

### Changed

- Published the reviewed R11 result as immutable v1.3.0 Git tag and GitHub
  Release while preserving every earlier release and keeping PyPI/TestPyPI
  unpublished.

## 1.2.1 - 2026-09-01

### Changed

- Optimized dependency scheduling, bounded continuity reads and writes,
  deterministic security scanning, and large-layout auditing without changing
  a public command, schema, format major, runtime dependency, or distribution
  route.
- Reduced the accepted 1,000-assignment Windows stress profile from 493.199 to
  289.977 seconds, approximately 41.2 percent, while preserving complete and
  healthy roadmap state.
- Clarified the existing continuity, layout, security, and start routes with
  copy-and-paste examples and explicit PASS, FAIL, recovery, and local trust
  boundaries.

### Fixed

- Strengthened deterministic behavior across filtered dependency graphs,
  concurrent writers, restarts, nested credential-bearing URLs, high-volume
  event ledgers, and 20,000-file layout scans.
- Expanded regression evidence to 477 passing tests, 72 of 72 R9 checks, the
  complete R10 stress profile, and a feature-freeze audit with zero new public
  surfaces.

## 1.2.0 - 2026-09-01

### Added

- Added BOUNDED PERFECTION with a versioned, read-only order contract for
  deterministic naming, hierarchy, placement, protected paths, and findings.
- Added restart-safe handoff records, content-addressed evidence, atomic
  current pointers, independent capsule restoration, and a provider-neutral
  host status/claim/resume protocol.
- Added explicit `EVERY_CHECKPOINT` optional sync for PASS, FAIL, and BLOCKED
  outcomes, with legacy migration and local-first failure latching.
- Added deterministic layout-plan preview and changed-base verification with
  source-tree, ACL, link, lock, Git, collision, disk, path-length, and rollback
  bindings. The product still has no general layout apply command.
- Added long validation covering 100 assignments, 200 process restarts, eight
  concurrent writers, bounded recovery, capsule and sync failure, and 120
  synthetic layout-chaos scenarios without changing real project maps.

### Changed

- Broadened the provider-neutral secret policy for database URLs, environment
  assignments, quoted values, and continuity export/verification boundaries.
- Made every active product template, generated message, example, guide, and
  test fixture English and project-neutral while retaining hash-bound legacy
  compatibility inputs as read-only history.
- Preserved every v1.0 and v1.1 CLI and durable-format boundary; this release
  is additive, local-first, and has zero runtime dependencies.

## 1.1.1 - 2026-09-01

### Added

- Added a CI release-version gate that compares the package version with the
  latest canonical stable Git tag and fails when an untagged source change
  reuses an already released version.

### Fixed

- Bound the stored continuity roadmap, every generated assignment detail and
  the active context to their original hash-chained flow evidence, so local
  byte drift stops status, advance, health, capsule export and sync.
- Counted the three bounded recovery rounds per active assignment instead of
  cumulatively across unrelated roadmap assignments.
- Latched automatic Git replica failures after the first recorded error until
  an explicit successful apply or reconfiguration re-enables automatic sync.
- Made generated continuity assignment details use an English-only template
  and added a direct generated-output language regression.
- Detected quoted JSON passwords, `DB_PASSWORD` assignments and
  credential-bearing PostgreSQL URLs before optional continuity sync.

## 1.1.0 - 2026-09-01

### Added

- Added the universal local-first `flow` route: one portable roadmap, one
  `AUTO PILOT` approval, a short existing-code check before every detail,
  restart-safe next-assignment triggers and a three-round deadloop boundary.
- Added automatic canonical local storage for roadmaps, details, information,
  documentation, compact context, receipts, history and optional sync state.
- Added deterministic portable capsule export, independent verification and
  restore into a new store.
- Added bounded read-only file, Git, Markdown and JSON adapters.
- Added optional filtered private Git/GitHub replication with a read-only
  preview, secret filter, remote-head conflict binding, non-force push and
  remote readback. Local storage remains the canonical offline truth.

### Changed

- Productized the already integrated R9 runtime foundations behind one small
  CLI route and moved the historical runtime scenario simulator out of the
  distribution into test-only conformance.
- Preserved the immutable v1.0.0 release and existing core/workspace behavior;
  v1.1.0 is an additive release with zero runtime dependencies.

- Aligned the complete documented CLI with the `1.0.0` Production/Stable
  contract by replacing the remaining current `Advanced / Alpha` workspace
  labels with one Stable, optional workspace description.
- Reworked the public landing page and every documentation guide around a
  consistent task-first navigation, simpler opening explanations, clear
  product boundaries, and the already published immutable Stable release.
- Corrected the contributor build command to the active `build==1.3.0` and
  `setuptools==83.0.0` toolchain and added regression coverage for that public
  instruction.

## 1.0.0 - 2026-08-27

### Changed

- Advanced the package and release metadata from the accepted RC1 to final
  `1.0.0` with `Development Status :: 5 - Production/Stable`, without changing
  product behavior, runtime dependencies, supported platforms, or the frozen
  public contract.
- Synchronized the public Stable, installation, release-artifact, and roadmap
  text and added a bounded maintenance contract for future `1.0.x` fixes and
  backward-compatible `1.x` additions.

## 1.0.0rc1 - 2026-08-26

### Changed

- Registered the existing top-level manifest `security` object as optional in
  the durable-format contract, so current packages remain lifecycle-compatible
  while every other unknown top-level field still fails closed.
- Advanced the prerelease package and release surfaces to RC1 while retaining
  the `Development Status :: 4 - Beta` classifier and existing product scope.

## 1.0.0b1 - 2026-08-25

### Added

- Added a machine-readable contract catalog for all 1,575 accepted public
  surfaces and explicit field, type, relationship, and major-version contracts
  for all 36 durable formats.
- Added immutable synthetic v0.3.0 compatibility fixtures and fail-closed tests
  for unknown format majors without changing the recorded input bytes.
- Expanded the Windows and Ubuntu candidate CI matrix to Python 3.11 through
  3.14, for eight exact jobs in total.
- Added a closed eight-family writer register, 25 deterministic contention
  rounds per family and operating system, and phase-indexed crash/recovery
  evidence in both Python 3.14 platform jobs.
- Added a pinned development-only static security and dependency audit,
  complete Ruff finding dispositions, and full-package type checking.
- Added a hash-bound v0.3.0 wheel upgrade, verification, smoke, and uninstall
  proof that preserves existing local user data without publishing artifacts.

### Changed

- Reclassified the package from Alpha to Beta without changing product
  behavior, runtime dependencies, or the local provider-neutral boundary.
- Replaced the broad operating-system-independent package claim with the two
  operating-system families actually covered by live CI: Windows and Linux.
- Reduced the candidate Ruff ratchet to zero findings while preserving narrow,
  machine-registered technical exceptions for fixed trusted local tooling.

## 0.3.0 - 2026-08-20

### Added

- Added `opencntx --version` from the existing single package-version source.
- Added the safe `.opencntx/latest` default for `opencntx verify`, while
  preserving explicit package paths and existing exit-code meanings.
- Added Windows `cp1252` and UTF-8 terminal tests, Unicode-path coverage, and
  exact read-only compatibility checks for known Dutch v0.2.0 artifacts.
- Added `opencntx pack --preview` as a read-only view of included, required,
  excluded, and ignored paths, file and byte budgets, and safe secret-policy
  findings.
- Added a dependency-free local secret-signal policy that blocks narrow
  high-confidence credential structures before publication and warns on
  broader credential-like text.
- Added exact source-bound `--allow-secret` overrides with safe additive
  evidence in version-1 manifests, while retaining support for existing
  manifests without security metadata.
- Added a dependency-free release-candidate verifier for safe wheel/sdist
  metadata, SHA-256 checksums, an unsigned build record, and honest independent
  rebuild comparisons.
- Added isolated wheel and sdist install, core smoke, and uninstall proof to all
  six existing Windows/Ubuntu and Python 3.11/3.12/3.13 CI jobs.
- Added one exact-tag `pipx` install route and bounded release-artifact guidance
  without claiming PyPI publication or new release assets.
- Added local workspace and task writer locks, exact compare-and-swap checks,
  durable transaction journals, and real spawn-process conflict tests.
- Added read-only `workspace doctor` diagnosis and exact intent-bound,
  backup-first `workspace recover` preview/apply handling for interrupted work.
- Added shared symlink, Windows reparse/junction, containment, file-flush, and
  parent-directory-flush primitives without claiming hardware power-loss proof.
- Added objective failed-attempt evidence bound to the exact executor package,
  context manifest, allowed action, relevant input digests, and local result
  evidence.
- Added deterministic semantic fingerprints, digest-backed new-basis proof,
  and fixed task-wide attempt, action, and duration limits without adding an
  automatic retry controller.
- Added read-only lifecycle status for observed local permissions, privacy-safe
  source aliases, storage categories, and packaged format compatibility.
- Added owner-private creation defaults and physical disk-space preflights for
  bounded workspace, package, media, migration, cleanup, and restore writes.
- Added unchanged version-1 lifecycle registration plus explicit allowlisted
  cleanup with digest-bound plans, verified external checkpoints, exact
  restore, concurrency checks, and rollback on injected failure.

### Changed

- Split the stable CLI facade into six internal command families, decomposed
  the four functions that exceeded 180 lines, and centralized only
  byte-equivalent time, JSON, SHA-256, and write primitives without changing
  public commands, outputs, formats, error codes, or runtime dependencies.
- Added exact CLI goldens, deterministic path/pattern/manifest properties, a
  pinned development-only Ruff/Mypy/coverage/Hypothesis toolchain, and bounded
  quality ratchets inside the existing six CI jobs. These are lightweight
  static and package-hygiene checks, not a security audit or penetration test.
- Replaced new free-text attempt signatures and new-basis claims with a closed,
  controller-derived evidence contract while keeping historical text-attempt
  records read-only verifiable.

- Made fixed CLI help, errors, warnings, results, templates, and generated
  headings consistently English and ASCII-safe while preserving UTF-8 user
  content and paths.
- Put the complete `init → preview → pack → inspect → verify` route first and
  labeled the optional workspace consistently as `Advanced / Alpha`.
- Combined installation and first use into one ordered `Start here` guide.
- Put the six most-used documentation routes in one fixed order on every
  guide and simplified the README into a calm landing page.
- Replaced hand-built wordmark letters with centered standard sans-serif text
  and one symmetric context-frame avatar symbol.
- Added matching light- and dark-screen variants for all seven documentation
  diagrams, with equal cards, margins, spacing, baselines, and arrow anchors.
- Clarified the exact, dependency-free boundary between deterministic
  shape-only PNGs and the hash-pinned standard-font social preview export.
- Corrected six public command examples so the real parser accepts every
  published PowerShell and Bash `opencntx` invocation.
- Made the command reference follow all 38 executable parser routes and added
  automated parser checks for the reference and shell examples.
- Aligned the public `v0.2.0` wording with the package's Alpha classifier and
  removed the duplicated literal release version from the CI smoke test.
- Expanded pre-read defaults for known local credential, SSH identity, package
  registry, Docker, AWS, and application-default credential paths.
- Routed official workspace writers through the shared local integrity layer
  while preserving existing domain formats, OWNER gates, and read-only legacy
  verification.

### Fixed

- Kept POSIX integrity directories owner-private while allowing new Windows
  integrity directories to inherit the usable parent ACL, avoiding a protected
  `0o700` DACL that can lock out a later local launch context.
- Converted inaccessible transaction-state paths into one stable fail-closed
  CLI error without a Python traceback, and made byte-budget failures report
  the exact required and allowed byte counts.

The package remains Alpha with no runtime dependency or product network-boundary
change. Distribution is limited to an exact Git tag and GitHub Release with the
verified release assets; there is no PyPI or TestPyPI publication. CI uses pinned
build- and quality-only toolchains and compares artifact and installed metadata
with the single package version instead of duplicating that version in the
workflow.

## 0.2.0 - 2026-08-18

### Added

- A local workspace storage foundation that records supplied files byte-for-
  byte with privacy label, origin, SHA-256, and receipt.
- Immutable chapter revisions and a fully rebuildable local catalog for
  sources, dependencies, freshness, and `CURRENT` state.
- Append-only task records with separate exact OWNER approval for proposal and
  result, closure only after acceptance, and a bounded anti-deadloop stop.
- A deterministic task-bound context navigator that follows only explicitly
  pinned control, task, chapter, playbook, role, and source relationships.
- An automatic compact control snapshot from one exactly marked current
  roadmap block while retaining the full roadmap digest.
- Safe registration, review, promotion, and removal of already supplied
  derived UTF-8 text without performing OCR, transcription, or AI processing.
- Proposed and exactly approved playbooks and roles, with at most one local
  executor package that does not start a person, process, tool, AI, or agent.
- Public documentation, community files, deterministic brand assets, and a
  bounded six-job CI matrix.

### Validated

- The release candidate passed exactly 159 tests on Windows and Ubuntu with
  `ResourceWarning` treated as an error.
- Six live CI matrix jobs are evidence only on the exact candidate or merge
  commit.
- A private practical test confirmed that task context remained small,
  findable, traceable, and useful, and that one deliberate failure stopped
  without retry or partial execution.

### Known limitations

- OPENCNTX performs no AI call, automatic summary, OCR, transcription,
  embedding, vector search, knowledge graph, agent start, or process execution.
- The control snapshot does not synchronize Obsidian, GitHub, or another
  external store and does not interpret the official roadmap.
- There is no cloud service, external database, watcher, GUI, MCP server, or
  PyPI publication.
- Live task context is verified while the task is `IN_EXECUTION`; after
  closure, the append-only chain, digests, result, evidence, and executor state
  form the historical completion proof.
- CI is `CI_ACTIVE` and bounded to Windows and Ubuntu with Python 3.11, 3.12,
  and 3.13. Only the live run on the exact commit counts as proof.

## 0.1.0 - 2026-08-16

The first public release of the local, provider-neutral OPENCNTX core.

### Added

- `opencntx init` for a small readable configuration template without
  overwriting an existing file.
- `opencntx pack` for deterministic selection and atomic publication of
  `CONTEXT.md` and `manifest.json`.
- `opencntx verify` for separate reporting of unchanged, changed, missing, and
  unexpected sources.
- Explicit include, required, and exclude patterns plus file and byte budgets.
- Relative source paths, byte sizes, and SHA-256 hashes in the manifest.
- Default exclusion of Git metadata, generated packages, environment paths,
  and common key files.
- Rejection of binary or unreadable input, path traversal, and symlink escape
  outside the project root.
- Local Windows and Ubuntu tests for the complete core flow.

### Known limitations

- Only local UTF-8 text files are supported.
- No PDF, Office, image, audio, or binary extraction.
- No automatic selection, summary, embedding, or ranking.
- No AI provider, agent, MCP server, GUI, cloud service, database, or hosting.
- The user must inspect the generated context package before sharing it.
