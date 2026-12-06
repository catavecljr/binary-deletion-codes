"""Capture replay commands, byte-exact stdout/stderr, numeric exits and tested SHA."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=("cores", "binary"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    rd = "07-EXTREMAL/"
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    receipt = dict(tested_sha=sha, python=sys.version, platform=platform.platform(),
                   cwd="repository root", suite=args.suite, steps=[])

    def run(name, command):
        proc = subprocess.run(command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        files = {}
        for suffix, data in (("", proc.stdout), (".stderr", proc.stderr)):
            filename = name + suffix
            (output / filename).write_bytes(data)
            files[filename] = sha256(data).hexdigest()
        receipt["steps"].append(dict(argv=command, exit=proc.returncode, sha256=files))
        (output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(f"{name} exit={proc.returncode} sha256={files[name]}", flush=True)
        if proc.returncode:
            sys.stderr.buffer.write(proc.stderr)
            raise SystemExit(proc.returncode)

    python = [sys.executable, "-B"]
    archive = root / rd / "results" / "issue10"
    if args.suite == "binary":
        run("versions.log", python + ["-m", "pip", "freeze"])
        run("binary.json", python + [rd + "verify_binary.py", "--all", "--expected", rd + "binary-receipt.json"])
        run("lcs.log", python + [rd + "verify_binary_lcs.py"])
        if (output / "binary.json").read_bytes() != (archive / "binary" / "binary.json").read_bytes():
            raise ValueError("binary replay differs from the archived witness and graph record")
        return

    run("t1.log", python + [rd + "verify_t1_boundaries.py"])
    run("small.log", python + [rd + "verify_small.py"])
    run("constructions.log", python + [rd + "verify_m2k3_threshold.py"])
    names = [f"e{e}.json" for e in range(9)]
    for e, name in enumerate(names):
        run(name, python + [rd + "enumerate_m2k3.py", "--e", str(e)])
    run("vectors.log", python + [rd + "check_m2k3_vectors.py", "--complete"]
        + [str(output / name) for name in names])
    for name in names:
        if (output / name).read_bytes() != (archive / "cores" / name).read_bytes():
            raise ValueError(f"regenerated vector table differs: {name}")
    for script in ("check_table", "check_full_anchor", "check_three_pairs"):
        run(script + ".log", python + [str(archive / (script + ".py"))])


if __name__ == "__main__":
    main()
