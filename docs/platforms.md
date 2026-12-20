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

Pull requests run a 14-job gate. It keeps all eight OS/Python packaging and
smoke checks, runs the full unit suite on Ubuntu/Python 3.11, 3.12 and 3.14
plus Windows/Python 3.12, and runs branch coverage on Ubuntu/Python 3.13. It
also checks the latest historical writer (v1.7.5) on both systems and managed
upgrades from v1.7.6 and the latest stable v1.8.7 on both systems with Python
3.12.

Pushes to `main` run the full 64-job qualification: 8 source/platform jobs,
24 managed-install jobs across Python versions and retained release baselines,
and 32 historical-writer jobs across Windows and Ubuntu. The broad compatibility
matrix therefore remains a main-branch gate before release work.

The core source matrix is:

| Operating system | Python 3.11 | Python 3.12 | Python 3.13 | Python 3.14 |
|---|:---:|:---:|:---:|:---:|
| Ubuntu | yes | yes | yes | yes |
| Windows | yes | yes | yes | yes |

Each of the eight core source jobs:

1. checks out the exact commit;
2. sets up the selected Python version;
3. installs the pinned `build==1.3.0` and `setuptools==84.1.0` build toolchain;
4. runs its assigned unit-test or coverage lane with `ResourceWarning` treated
   as an error (the full matrix runs all suites on pushes to `main`);
5. exports the exact clean Git tree twice and builds one wheel and one sdist
   from each independent source directory;
6. requires byte-identical wheels and content-identical sdists, while reporting
   raw sdist byte identity separately;
7. verifies metadata, safe archive paths, SHA-256 checksums, and the unsigned
   build record;
8. installs, exercises, and uninstalls both selected artifacts outside the
   checkout.

CI does not upload its temporary candidates or publish them to a release or
package index.

## What counts as proof

Only a completed successful live run on the exact candidate or main commit is
green CI evidence. A workflow file, local run, or empty check list is not live
CI proof.

The live `main` ruleset is a separate repository setting. Expanding its required
checks is not performed by this source change and needs its own approval after
integration. A release candidate is green only when the complete required
workflow succeeds on its exact commit.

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
