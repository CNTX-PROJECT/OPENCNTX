# Install and update OPENCNTX 2.0.0

[Project home](../README.md) · [Documentation](README.md) · [Release status](releases.md) · [Troubleshooting](troubleshooting.md)

Install the exact wheel attached to the [v2.0.0 GitHub Release](https://github.com/CNTX-PROJECT/OPENCNTX/releases/tag/v2.0.0). Inspect any existing installation before updating. Do not replace an unknown owner or custom wrapper. OPENCNTX supports Python 3.11–3.14; the release CI matrix passed on Windows and Ubuntu. The exact v1.8.7-to-v2.0.0 and reverse managed transitions were also exercised in an isolated Linux/Python 3.14 virtual environment. See [platform evidence](platforms.md).

## 1. Download and verify the current wheel

The release wheel SHA-256 is `a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86`. Verify the downloaded bytes before installation.

PowerShell:

```powershell
$ErrorActionPreference = 'Stop'
$release = 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v2.0.0'
$wheel = 'opencntx-2.0.0-py3-none-any.whl'
$expected = 'a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86'
Invoke-WebRequest "$release/$wheel" -OutFile $wheel
Invoke-WebRequest "$release/SHA256SUMS" -OutFile SHA256SUMS
$actual = (Get-FileHash $wheel -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) { throw 'OPENCNTX wheel checksum mismatch' }
```

Ubuntu:

```bash
set -eu
release='https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v2.0.0'
wheel='opencntx-2.0.0-py3-none-any.whl'
expected='a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86'
curl --fail --location "$release/$wheel" --output "$wheel"
curl --fail --location "$release/SHA256SUMS" --output SHA256SUMS
actual="$(sha256sum "$wheel" | cut -d ' ' -f 1)"
[ "$actual" = "$expected" ] || { echo 'OPENCNTX wheel checksum mismatch' >&2; exit 1; }
```

`SHA256SUMS` and the [publication record](publication.json) also pin the source archive and build record. A checksum proves byte identity, not software correctness or publisher identity.

## 2. Inspect an existing installation

Use the installer included with the verified candidate wheel to inspect the detected owner before changing anything:

```powershell
pipx run --spec ".\$wheel" opencntx-install status
```

```bash
pipx run --spec "./$wheel" opencntx-install status
```

If the result is `DIAGNOSIS_ONLY`, unreadable, or identifies an installation you do not intend to replace, stop and follow [troubleshooting](troubleshooting.md). For an explicit virtual environment, pass its exact `python.exe` or `bin/python` with `--python` to each installer-manager command.

## 3. Update v1.8.7 with an exact rollback wheel

The v1.8.7 rollback wheel SHA-256 is `80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43`. Keep that wheel available offline until the new installation is healthy.

PowerShell:

```powershell
$oldWheel = 'opencntx-1.8.7-py3-none-any.whl'
$oldHash = '80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43'
Invoke-WebRequest 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.7/opencntx-1.8.7-py3-none-any.whl' -OutFile $oldWheel
if ((Get-FileHash $oldWheel -Algorithm SHA256).Hash.ToLowerInvariant() -ne $oldHash) {
    throw 'Rollback wheel checksum mismatch'
}
pipx run --spec ".\$wheel" opencntx-install update `
  --artifact ".\$wheel" --sha256 $expected --version 2.0.0 `
  --rollback-artifact ".\$oldWheel" --rollback-sha256 $oldHash
if ($LASTEXITCODE -ne 0) { throw 'Managed update failed; inspect recovery status' }
opencntx --version
opencntx-install status
```

Ubuntu:

```bash
set -eu
old_wheel='opencntx-1.8.7-py3-none-any.whl'
old_hash='80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43'
curl --fail --location 'https://github.com/CNTX-PROJECT/OPENCNTX/releases/download/v1.8.7/opencntx-1.8.7-py3-none-any.whl' --output "$old_wheel"
actual_old="$(sha256sum "$old_wheel" | cut -d ' ' -f 1)"
[ "$actual_old" = "$old_hash" ] || { echo 'Rollback wheel checksum mismatch' >&2; exit 1; }
pipx run --spec "./$wheel" opencntx-install update \
  --artifact "./$wheel" --sha256 "$expected" --version 2.0.0 \
  --rollback-artifact "./$old_wheel" --rollback-sha256 "$old_hash"
opencntx --version
opencntx-install status
```

A successful transition reports `NEW_HEALTHY`. If activation or verification fails, the manager attempts to restore the exact supplied rollback wheel. Read the resulting status; a journal alone does not prove a healthy runtime.

## 4. Update a dedicated virtual environment

Select the exact interpreter that owns the existing installation. Use `Scripts\python.exe` on Windows or `bin/python` on Ubuntu. The same candidate wheel and exact v1.8.7 rollback wheel are used:

```powershell
$python = 'C:\path\to\venv\Scripts\python.exe'
pipx run --spec ".\$wheel" opencntx-install --python $python status
pipx run --spec ".\$wheel" opencntx-install --python $python update `
  --artifact ".\$wheel" --sha256 $expected --version 2.0.0 `
  --rollback-artifact ".\$oldWheel" --rollback-sha256 $oldHash
```

```bash
target_python='/path/to/venv/bin/python'
pipx run --spec "./$wheel" opencntx-install --python "$target_python" status
pipx run --spec "./$wheel" opencntx-install --python "$target_python" update \
  --artifact "./$wheel" --sha256 "$expected" --version 2.0.0 \
  --rollback-artifact "./$oldWheel" --rollback-sha256 "$old_hash"
```

## 5. Explicitly return to v1.8.7

After a healthy 2.0.0 install, the same manager can explicitly reinstall the exact v1.8.7 wheel. Supply the verified 2.0.0 wheel as the rollback artifact for that reverse transition.

```text
opencntx-install update --artifact ./opencntx-1.8.7-py3-none-any.whl --sha256 80b05d5a3b1d177efc5e432c4123b1e195a9e814f6537ea5849581c168d98e43 --version 1.8.7 --rollback-artifact ./opencntx-2.0.0-py3-none-any.whl --rollback-sha256 a1a8cedaf5ac1161f60846b2c4ddcf9c884912bafde380cd04edfd808575bd86
```

Use the platform's actual file paths. The tested reverse transition ran on Linux/Python 3.14. A package rollback does not restore project data or recreate search files removed separately during a QMD migration.

## 6. Install a new copy

Only after inspection confirms there is no installation to preserve, install the verified wheel:

```powershell
pipx install ".\$wheel"
if ($LASTEXITCODE -ne 0) { throw 'Installation failed' }
opencntx --version
opencntx-install status
```

The expected version is `opencntx 2.0.0`. For a dedicated virtual environment, select its exact interpreter with `opencntx-install --python <path-to-python> update` and keep package ownership inside that environment.

## 7. QMD search migration

OPENCNTX 2.0 removes `knowledge index build/status/search` and `preview-search`. If you used these commands, follow the [one-off QMD migration](migrate-to-qmd.md). OPENCNTX does not delete old derived search files during install or update. Verify a scoped QMD collection before removing only known OPENCNTX-generated search files; retain other `.opencntx` records and source documents.

QMD, Node.js and models are not part of this package. The default OPENCNTX path remains `init` → `pack --preview` → `pack` → inspect `CONTEXT.md` → `verify`.
