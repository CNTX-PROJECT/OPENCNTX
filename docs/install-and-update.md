# Install and update OPENCNTX 1.8.7

[Project home](../README.md) · [Documentation](README.md) · [Release status](releases.md) · [Troubleshooting](troubleshooting.md)

Use the exact published wheel. Inspect an existing installation before updating; do not install a second copy over an unknown owner or custom wrapper. Python 3.11–3.14 is the source compatibility range. The 62-job v1.8.7 source and packaging matrix passed on Windows and Ubuntu. Managed updates from the exact v1.8.6 release wheel passed on both systems with Python 3.12. See [platform evidence](platforms.md) and the [v1.8.7 release record](release-1.8.7.md).

## 1. Acquire and inspect

PowerShell:

```powershell
$ErrorActionPreference = 'Stop'
$release = 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.7'
$wheel = 'opencntx-1.8.7-py3-none-any.whl'
$expected = '80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43'
Invoke-WebRequest "$release/$wheel" -OutFile $wheel
Invoke-WebRequest "$release/SHA256SUMS" -OutFile SHA256SUMS
Invoke-WebRequest "$release/BUILD-RECORD.json" -OutFile BUILD-RECORD.json
$actual = (Get-FileHash $wheel -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) { throw 'OPENCNTX wheel checksum mismatch' }
pipx run --spec ".\$wheel" opencntx-install status
if ($LASTEXITCODE -ne 0) { throw 'Installation inspection failed' }
```

Ubuntu:

```bash
set -eu
release='https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.7'
wheel='opencntx-1.8.7-py3-none-any.whl'
expected='80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43'
curl --fail --location "$release/$wheel" --output "$wheel"
curl --fail --location "$release/SHA256SUMS" --output SHA256SUMS
curl --fail --location "$release/BUILD-RECORD.json" --output BUILD-RECORD.json
actual="$(sha256sum "$wheel" | cut -d ' ' -f 1)"
[ "$actual" = "$expected" ] || { echo 'OPENCNTX wheel checksum mismatch' >&2; exit 1; }
pipx run --spec "./$wheel" opencntx-install status
```

Inspect the executable, interpreter, owner and pending journals. `DIAGNOSIS_ONLY` is not permission to replace that installation. Pass repeatable `--project` arguments when checking project roots.

## 2. Update an existing managed v1.8.6 installation

Stage the exact current wheel as the offline rollback artifact before activation. Verify both hashes:

PowerShell:

```powershell
$oldWheel = 'opencntx-1.8.6-py3-none-any.whl'
$oldHash = '47c96b399373a6ac7f16f3af9bff92a2546a8749376c88cced2b0e8c86e61633'
Invoke-WebRequest 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.6/opencntx-1.8.6-py3-none-any.whl' -OutFile $oldWheel
if ((Get-FileHash $oldWheel -Algorithm SHA256).Hash.ToLowerInvariant() -ne $oldHash) {
    throw 'Rollback wheel checksum mismatch'
}
pipx run --spec ".\$wheel" opencntx-install update `
  --artifact ".\$wheel" --sha256 $expected --version 1.8.7 `
  --rollback-artifact ".\$oldWheel" --rollback-sha256 $oldHash
if ($LASTEXITCODE -ne 0) { throw 'Managed update failed; inspect recovery status' }
opencntx --version
if ($LASTEXITCODE -ne 0) { throw 'Version readback failed' }
opencntx-install status
if ($LASTEXITCODE -ne 0) { throw 'Post-update inspection failed' }
```

Ubuntu:

```bash
set -eu
old_wheel='opencntx-1.8.6-py3-none-any.whl'
old_hash='47c96b399373a6ac7f16f3af9bff92a2546a8749376c88cced2b0e8c86e61633'
curl --fail --location 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.6/opencntx-1.8.6-py3-none-any.whl' --output "$old_wheel"
actual_old="$(sha256sum "$old_wheel" | cut -d ' ' -f 1)"
[ "$actual_old" = "$old_hash" ] || { echo 'Rollback wheel checksum mismatch' >&2; exit 1; }
pipx run --spec "./$wheel" opencntx-install update \
  --artifact "./$wheel" --sha256 "$expected" --version 1.8.7 \
  --rollback-artifact "./$old_wheel" --rollback-sha256 "$old_hash"
opencntx --version
opencntx-install status
```

The expected version is `opencntx 1.8.7`. The published v1.8.6 wheel is the exact rollback input for a v1.8.6 starting installation. If the installed artifact is older, use that installation's exact published wheel and checksum as rollback. Do not select a rollback only by version text. A historical v1.8.5 preview had different bytes from the regular release.

The installer retains the previous wheel and checks activation. This does not authorize rewriting human-owned documents or migrating project structure.

## 3. Dedicated virtual environment

Select the inspected interpreter explicitly. For a virtual environment on Windows, use its `Scripts\python.exe`. On Ubuntu, use its `bin/python`.

```powershell
pipx run --spec ".\$wheel" opencntx-install `
  --python 'C:\path\to\venv\Scripts\python.exe' update `
  --artifact ".\$wheel" --sha256 $expected --version 1.8.7 `
  --rollback-artifact ".\$oldWheel" --rollback-sha256 $oldHash
```

Do not infer package ownership only from a directory name.

## 4. New installation

Only after inspection confirms there is no installation to preserve, install the verified wheel:

```powershell
pipx install ".\$wheel"
if ($LASTEXITCODE -ne 0) { throw 'Installation failed' }
opencntx --version
opencntx-install status
```

Then follow [Start here](start-here.md) or [Core commands](core.md).

## 5. Interrupted update

From a fresh shell, use the independent manager from the verified wheel:

```powershell
pipx run --spec ".\$wheel" opencntx-install resume
```

Inspect `NEW_HEALTHY`, `OLD_RESTORED` or `RECOVERY_REQUIRED`. A journal or matching hash alone does not prove healthy activation. Package rollback and project-data restoration remain separate.

## 6. Check the installed command

```text
opencntx --version
opencntx knowledge index build --root "PROJECT_PATH"
opencntx preview-search "your query" --root "PROJECT_PATH" --compact --delivery-report
```

The ordinary search command remains available. This release does not activate a chat host or complete the remaining development roadmap. OPENCNTX is distributed through GitHub Releases and is not published on PyPI or TestPyPI.
