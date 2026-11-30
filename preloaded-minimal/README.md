# Portable Python — Preloaded Minimal

Prepare on an online Windows x64 machine. Run on an offline Windows x64 machine.

## Online machine

Start with `prepare.py`, `pyproject.toml`, `requirements.txt`, and
`START.bat` together in a local folder. Both `bundle/` and `bundle.tmp/`
must be absent.

In PowerShell, change to that folder and run with Python 3.11 or newer.

```powershell
Set-Location 'C:\path\to\preloaded-minimal'
python prepare.py
```

Preparation downloads CPython using the Windows system `curl.exe` and
Windows certificate validation. Revocation checks are best effort if
revocation information is unavailable. It verifies the ZIP against the SHA-256 in
`pyproject.toml` and creates `bundle/runtime/` automatically. Bundled pip
installs the wheels pinned in `requirements.txt` and checks their SHA-256 hashes.
When changing dependencies, update the versions and reviewed Windows wheel
hashes for both direct and transitive packages.

Add `application/__init__.py` and `application/__main__.py` to `bundle/`.
Add any required `input/`, `workings/`, and `output/` directories. Test with
`bundle\START.bat`. ZIP the **contents** of `bundle/` as `Transfer.zip`, with
`START.bat` at the archive root. Transfer the ZIP and send its SHA-256 through
a separate trusted channel.

```cmd
certutil -hashfile Transfer.zip SHA256
```

If preparation fails, remove the leftover `bundle.tmp/` before retrying.
Move an existing `bundle/` aside before preparing again.

## Offline machine

Run the same `certutil` command and compare the SHA-256 before extracting.
Extract into a fresh local folder and run `START.bat`. Every launch runs
the app with the bundled Python. After the app exits, the launcher waits for
a keypress so you can review its output. Installation happens during online
preparation.

For a standalone script, run `runtime\python.exe -E -s -B path\to\script.py`
from the extracted folder.
