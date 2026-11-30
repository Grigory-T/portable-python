import hashlib
import os
import shutil
import subprocess
import tomllib
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

stage = Path("bundle.tmp")
bundle = Path("bundle")
if stage.exists() or bundle.exists():
    raise FileExistsError("bundle or bundle.tmp already exists")

config = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
version = config["tool"]["preloaded"]["python"]
expected = config["tool"]["preloaded"]["sha256"]
requirements = Path("requirements.txt").resolve(strict=True)

url = f"https://www.python.org/ftp/python/{version}/python-{version}-amd64.zip"
curl = Path(os.environ["SystemRoot"]) / "System32/curl.exe"
data = subprocess.check_output([
    curl, "--disable", "--fail", "--silent", "--show-error",
    "--location", "--proto", "=https", "--ssl-revoke-best-effort", url,
])
if hashlib.sha256(data).hexdigest() != expected:
    raise ValueError("CPython SHA-256 mismatch")

stage.mkdir()
with ZipFile(BytesIO(data)) as archive:
    archive.extractall(stage / "runtime")
python = (stage / "runtime/python.exe").resolve()
subprocess.check_call(
    [
        python, "-I", "-m", "pip", "--isolated", "install",
        "--only-binary=:all:", "--require-hashes", "--ignore-installed",
        "--no-user", "--no-cache-dir", "-r", requirements,
    ],
    env={**os.environ, "PIP_CONFIG_FILE": os.devnull},
)
shutil.copy("START.bat", stage)
stage.rename(bundle)
