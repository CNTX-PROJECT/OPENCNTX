# Platforms and CI

[Overview](../README.md) · [Get started](start-here.md) · [How it works](how-it-works.md) · [Workspace](workspace.md) · [Commands](commands.md) · [Security](security.md) · [All guides](README.md)

OPENCNTX requires Python 3.11 or newer and has no runtime dependencies.

Fixed CLI text is ASCII-safe English. User content and paths remain UTF-8.
Windows `cp1252` and UTF-8 console routes are tested so an unsupported display
character is escaped safely instead of raising `UnicodeEncodeError`; stored
source and artifact bytes are never changed by that display fallback.

## Supported Python versions

- Python 3.11
- Python 3.12
- Python 3.13
- Python 3.14

## Fully tested operating systems

- Windows
- Ubuntu Linux

The code may work elsewhere, but the project does not claim live CI proof for
an operating system outside this matrix.

New integrity directories use owner-private mode `0700` on POSIX. On Windows,
they inherit the parent directory's ACL so the same local project remains
usable across normal launch contexts. That inheritance is not an owner-only
guarantee: inspect and protect the parent directory with operating-system
controls appropriate to the data.

## Active CI matrix

The R15 physical reference writer is Windows-only and refuses unsupported
platforms before opening its fixture files. Portable goal/state/source/handoff
APIs are exercised on both Windows and Ubuntu. Installing the package does not
enable general Codex tool interception. Windows symlink privileges and directory
flush support can differ; skips must be reported, not counted as successful tests.

For WSL Linux-native permission and contention tests, use a native Linux test
filesystem. A Windows drive mounted without Linux metadata does not provide the
same 0600/0700 semantics or performance. Never relax those tests to claim it does.

Status label: `CI_ACTIVE`

Pull requests and pushes to `main` run eight test jobs across Ubuntu and
Windows on Python 3.11–3.14. Ubuntu/Python 3.14 also checks branch coverage.
One quality, security, and package job runs the pinned lint/type/language
gates, audits the development toolchain, builds one wheel and one source
archive, and smoke-tests both. The eight test contexts match the active main
ruleset. There are no historical writer or previous-version upgrade jobs.
The build pins are `build==1.3.0` and `setuptools==84.1.0` in
`requirements-quality.txt`.

| Operating system | Python 3.11 | Python 3.12 | Python 3.13 | Python 3.14 |
|---|:---:|:---:|:---:|:---:|
| Ubuntu | full suite | full suite | full suite | full suite + branch coverage |
| Windows | full suite | full suite | full suite | full suite |

Candidate artifacts stay in the CI workspace; CI does not publish to a release
or package index. QMD is external and does not add Node.js setup or model
downloads to this workflow.

## v2.0.0 release evidence

The post-merge [CI run 50858513324](https://github.com/CNTX-PROJECT/OPENCNTX/actions/runs/50858513324) passed on source commit `a27b837361b49ced700a9f451349edacd51c1939`: eight test jobs and the quality, security, and package job passed across Windows/Ubuntu. The package job also smoke-tested both artifacts. The wheel and source archive passed clean local build verification and install/core-flow/uninstall smokes from that exact tree.

An isolated Linux/Python 3.14 `PIP_VENV` transition installed the exact v1.8.7 release wheel, updated to the 2.0.0 release wheel with verified hashes, and completed runtime health checks. A reverse managed update restored the exact v1.8.7 wheel. This is a one-environment transition and rollback result; it is not a Windows managed-update run or a real project-data migration test.

## What counts as proof

Only a completed successful live run on the exact candidate or main commit is
green CI evidence. A workflow file, local run, or empty check list is not live
CI proof.

The live `main` ruleset is a separate repository setting. Its eight required
test contexts must pass before merge; the quality job is additional. A release
candidate is green only when the complete required workflow succeeds on its
exact commit.

Workspace transactions flush file bytes and then request a parent-directory
flush. Ubuntu uses a directory file descriptor and `fsync`; Windows uses a
directory handle and `FlushFileBuffers`. The transaction evidence records
`SYNCED`, `UNSUPPORTED`, or `FAILED`. This supports tested process-crash
recovery; it is not a promise against power loss, kernel, controller, hardware,
network-share, or distributed-filesystem failure.

## Run tests locally

```powershell
$env:PYTHONDONTWRITEBYTECODE="1"
python -W error::ResourceWarning -m unittest discover -s tests
python tools/render_brand.py --check
```

Ubuntu:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests
PYTHONDONTWRITEBYTECODE=1 python3 tools/render_brand.py --check
```

## Related pages

- [Start here](start-here.md)
- [Troubleshooting](troubleshooting.md)
- [Release artifacts](release-artifacts.md)
- [Contracts and compatibility](contracts-and-compatibility.md)
- [Public roadmap](roadmap.md)
- [Contribution guide](../CONTRIBUTING.md)

[Documentation home](README.md)

## Original 1.8.5 artifact versus maintenance source

The original 1.8.5 artifacts were checked on Ubuntu/Python 3.12 within the [limited release scope](releases.md). The live `CI_ACTIVE` matrix evaluates the exact maintenance source commit on each listed platform. Source results do not change the original build record or establish native chat integration.
