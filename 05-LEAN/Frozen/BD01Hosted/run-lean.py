"""Invoke the pinned Lean toolchain with the generated proof modules."""
import os
from pathlib import Path
from shutil import which
import subprocess
import sys

root = Path(__file__).resolve().parent
lean = which("lean")
if not lean:
    raise SystemExit("run under lake env")
search = [str(root), str(root / "wide-bd01"), *filter(None, os.environ.get("LEAN_PATH", "").split(os.pathsep))]
env = dict(os.environ, LEAN_PATH=os.pathsep.join(search))
raise SystemExit(subprocess.run([lean, "-j1", "-s65536", *sys.argv[1:]], cwd=root, env=env).returncode)
