"""Fetch and verify pinned files, run the upstream converter, compare labeled edges."""

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def python(*args):
    environment = os.environ.copy()
    local_packages = HERE / "_deps"
    if local_packages.is_dir():
        environment["PYTHONPATH"] = os.pathsep.join(filter(None, [
            str(local_packages), environment.get("PYTHONPATH")]))
    cmd = [sys.executable, *args]
    print(f"$ {shlex.join(['python', *args])}", flush=True)
    run = subprocess.run(cmd, cwd=HERE, env=environment)
    print(f"exit={run.returncode}", flush=True)
    run.check_returncode()


if __name__ == "__main__":
    python("fetch.py")
    python("source/analysis/baselines/kamis/convert_lmdb_to_metis.py",
           "--n-values", "8", "--s", "2", "--q", "2", "--graph-type", "deletions",
           "--graph-dir", "source/src/graphs", "--output-dir", ".", "--force")
    shutil.copyfile(HERE / "graph_d_s2_n8_q2.metis", HERE / "verified.graph")
    python("compare_graphs.py")
