"""Compile the generated BD-04 word/row proofs and the membership theorem.

Run inside the prepared Linux job after generating the complete proof sources
and building FrozenBD04Inputs.olean and BinaryDeletionFormalization.FrozenCoverage.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shlex
import subprocess
import time


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("generated", type=Path)
    p.add_argument("log_dir", type=Path)
    p.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = p.parse_args()
    out = args.generated.resolve()
    logs = args.log_dir.resolve()
    logs.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join((str(out), env["LEAN_PATH"]))
    source_names = ["FrozenBD04Routes"]
    leaves = ([f"FrozenBD04Word{i:05d}" for i in range(0, 16384, 64)]
              + [f"FrozenBD04Row{i:05d}" for i in range(0, 9438, 64)])
    source_names.extend(leaves)
    source_names.append("FrozenBD04Coverage")
    if not (out / "FrozenBD04Inputs.olean").is_file():
        raise ValueError("missing hosted frozen-input binding")
    for name in source_names:
        if not (out / f"{name}.lean").is_file() or (out / f"{name}.olean").exists():
            raise ValueError(f"expected complete generated sources and empty proof output: {name}")

    def compile_module(name):
        cmd = ["lean", "--threads=1", "-o", f"{name}.olean", f"{name}.lean"]
        started = time.monotonic()
        result = subprocess.run(cmd, env=env, cwd=out, capture_output=True)
        record = {"module": name, "command": shlex.join(cmd), "exit": result.returncode,
                  "elapsed_s": round(time.monotonic() - started, 3)}
        path = logs / f"{name}.log"
        path.write_bytes((json.dumps(record) + "\n").encode() + result.stdout + result.stderr)
        print(json.dumps(record), flush=True)
        result.check_returncode()
        return name

    compile_module("FrozenBD04Routes")
    # Bound queued work as well as processes, so a recurring elaboration error
    # returns after the first failing batch.
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for i in range(0, len(leaves), args.workers):
            list(pool.map(compile_module, leaves[i:i+args.workers]))
    compile_module("FrozenBD04Coverage")
    audit = out / "FrozenBD04CoverageAudit.lean"
    thm = "BinaryDeletion.Frozen.BD04.frozen_membership"
    audit.write_text(f"import FrozenBD04Coverage\n#check {thm}\n#print axioms {thm}\n",
                     encoding="utf-8", newline="\n")
    cmd = ["lean", "--threads=1", audit.name]
    checked = subprocess.run(cmd, cwd=out, env=env, capture_output=True)
    (logs / "axioms.log").write_bytes(checked.stdout + checked.stderr)
    print(f"$ {shlex.join(cmd)}\nexit={checked.returncode}", flush=True)
    checked.check_returncode()
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    prefix = f"'{thm}' depends on axioms: ["
    rows = [line for line in checked.stdout.decode().splitlines() if line.startswith(prefix)]
    if len(rows) != 1 or not rows[0].endswith("]") or set(rows[0][len(prefix):-1].split(", ")) - allowed:
        raise ValueError("missing or unexpected frozen membership axiom report")
    print(rows[0], flush=True)


if __name__ == "__main__":
    main()
