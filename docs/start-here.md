# Start here

> Current download: **v2.0.0**. The eight-job Python 3.11–3.14 Windows and Ubuntu matrix and the separate quality, security and package-smoke job passed. Exact v1.8.7-to-v2.0.0 and reverse managed transitions were checked in an isolated Linux/Python 3.14 environment. Native chat-host integration is outside the release scope.


[Overview](../README.md) · [Get started](start-here.md) · [How it works](how-it-works.md) · [Workspace](workspace.md) · [Commands](commands.md) · [Security](security.md) · [All guides](README.md)

This page covers installation and your first useful result in one continuous
path. Start with a small test project that contains only files you are allowed
to read and share. This `init` → `pack --preview` → `pack` → inspect → `verify`
path is the default route; the workspace, layout, and continuity routes are
optional.
Read the boundaries before continuing.

## 1. Check the requirements

You need:

- Python 3.11, 3.12, 3.13, or 3.14;
- Git;
- Windows or Ubuntu for a fully tested path.

For the shortest isolated install route, install `pipx` from its official
instructions first. `pipx` is an installation tool, not an OPENCNTX runtime
dependency.

Other operating systems may work, but the live CI matrix does not prove them.
OPENCNTX needs no account, API key, database, cloud service, or AI provider.

The instructions below target v2.0.0. Check the matching
[GitHub Release](https://github.com/CNTX-PROJECT/OPENCNTX/releases/tag/v2.0.0)
for published availability; a source checkout or PR is not a release.
Version 2.0 removes OPENCNTX's local search commands and indexes. If you use
that search, follow the [one-off QMD migration](migrate-to-qmd.md) and verify
the replacement before removing only old derived search files.

## 2. Install the current release

Install immutable `v2.0.0` only after its exact Git tag and matching
GitHub Release are published. OPENCNTX is not published on PyPI or
TestPyPI.

With `pipx` available, download the wheel to a unique temporary path and
verify its pinned SHA-256 before installing:

```powershell
$ErrorActionPreference = 'Stop'
$release = 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v2.0.0'
$asset = 'opencntx-2.0.0-py3-none-any.whl'
$expected = 'a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86'
$download = Join-Path $env:TEMP ("opencntx-2.0.0-" + [guid]::NewGuid().ToString('N') + '.whl')
try {
    Invoke-WebRequest -Uri "$release/$asset" -OutFile $download
    $actual = (Get-FileHash -LiteralPath $download -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw 'OPENCNTX wheel checksum mismatch' }
    pipx install $download
    if ($LASTEXITCODE -ne 0) { throw 'OPENCNTX installation failed' }
    opencntx --version
    if ($LASTEXITCODE -ne 0) { throw 'OPENCNTX version check failed' }
} finally {
    Remove-Item -LiteralPath $download -Force -ErrorAction SilentlyContinue
}
opencntx --help
```

On Ubuntu, the same first-install route verifies the exact wheel before `pipx` installs it:

```bash
set -eu
release='https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v2.0.0'
wheel='opencntx-2.0.0-py3-none-any.whl'
expected='a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86'
curl --fail --location "$release/$wheel" --output "$wheel"
actual="$(sha256sum "$wheel" | cut -d ' ' -f 1)"
[ "$actual" = "$expected" ] || { echo 'OPENCNTX wheel checksum mismatch' >&2; exit 1; }
pipx install "./$wheel"
opencntx --version
```

For an existing managed installation, use the [managed update guide](install-and-update.md).
The following source-checkout routes are available when `pipx` is not the intended environment.

### Windows

Open PowerShell:

```powershell
git clone --branch v2.0.0 --depth 1 https://github.com/CNTX-PROJECT/OPENCNTX.git
cd OPENCNTX
python -m pip install .
opencntx --version
opencntx --help
```

If `python` is not found, install a supported Python version and make sure its
launcher is available in PowerShell. Do not use unofficial installers.

### Ubuntu

Open a terminal:

```bash
git clone --branch v2.0.0 --depth 1 https://github.com/CNTX-PROJECT/OPENCNTX.git
cd OPENCNTX
python3 -m pip install .
opencntx --help
```

Use a virtual environment when the system Python blocks local installation:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
opencntx --help
```

## 3. Confirm the installed version

```powershell
opencntx --version
```

The published release prints exactly `opencntx 2.0.0`.

## 4. Open a small project

Leave the OPENCNTX source directory and open the project whose files you want
to package:

```powershell
cd path\to\your-project
```

## 5. Create the configuration

```powershell
opencntx init
```

This creates `opencntx.toml` and refuses to overwrite an existing one.

Set one narrow goal and review every pattern:

```toml
[task]
goal = "Explain why this small Python test fails"

[context]
include = ["README.md", "src/**/*.py", "tests/**/*.py"]
required = ["README.md"]
exclude = [".git/**", ".env*", "**/*.key", "**/*.pem"]
max_files = 25
max_bytes = 100000
```

## 6. Preview the package

```powershell
opencntx pack --preview
```

Review paths and file/byte budgets. Preview does not change `.opencntx/`.
`PACK_WOULD_SUCCEED` only means the current bytes can be packed; inspect them
for secrets, relevance, and correctness yourself.

## 7. Build the package

```powershell
opencntx pack
```

Successful output appears under `.opencntx/latest/`:

- `CONTEXT.md` contains the selected text;
- `manifest.json` records paths, sizes, and SHA-256 hashes.

## 8. Inspect every included byte

Open `.opencntx/latest/CONTEXT.md` and confirm that:

- every file helps with the stated task;
- no password, token, personal data, or private material is present;
- the package is small enough to review;
- the goal is still correct.

## 9. Verify before use

```powershell
opencntx verify
```

Exit code `0` means the package and recorded source bytes still match; it does
not establish correctness, safety, or approval. Without a path, OPENCNTX
checks `.opencntx/latest` in the current directory. Use `opencntx verify PATH`
for another explicit package.

## 10. Share only by choice

OPENCNTX never uploads the package. If you choose to use it with an AI tool,
you provide `CONTEXT.md` or selected contents yourself.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/docs/core-flow-dark.svg">
  <img src="../assets/docs/core-flow.svg" alt="Initialize, preview and pack, inspect, verify, and only then decide whether to share">
</picture>

## Stable workspace for longer projects

Longer projects can use the optional [workspace](workspace.md) features.

## Search project notes

OPENCNTX no longer builds a local search index. Use `rg` for exact code search
and QMD for keyword or semantic search across Markdown notes. QMD is installed
and configured separately; follow the [one-off migration](migrate-to-qmd.md).
For the remaining OPENCNTX knowledge commands, see the
[knowledge workflow guide](knowledge-layer.md).

## Upgrade or remove OPENCNTX

Use the [installation guide](install-and-update.md) to inspect or update an
installation. Uninstall with `python -m pip uninstall opencntx` or
`pipx uninstall opencntx`; this leaves project files untouched. See
[Release artifacts](release-artifacts.md) for contributor build checks.

## If something fails

Use [Troubleshooting](troubleshooting.md) for installation, path, budget,
digest, stale-chapter, context, and task errors. Use [Support](../SUPPORT.md)
for ordinary questions and reproducible bugs.

## Next pages

- [How it works](how-it-works.md) — understand the full mental model.
- [Core commands](core.md) — learn exact `init`, `pack`, and `verify` behavior.
- [Context packages](context-packets.md) — understand budgets and drift.
- [Security](security.md) — understand the local trust boundary.
