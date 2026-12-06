"""Replay from a clean checkout; capture command lines, versions, exits and raw streams."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", choices=["binary16", "binary18", "lcs18", "research"])
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    root = here.parents[2]
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    receipt = dict(sha=sha, python=sys.version, platform=platform.platform(), suite=args.suite, steps=[])

    def run(name, cmd, cwd=root):
        cmd = list(map(str, cmd))
        print(name, flush=True)
        stdout, stderr = out / (name + ".stdout"), out / (name + ".stderr")
        with stdout.open("wb") as a, stderr.open("wb") as b:
            rc = subprocess.run(cmd, cwd=cwd, stdout=a, stderr=b).returncode
        receipt["steps"].append(dict(argv=cmd, cwd=str(cwd), exit=rc,
                                     sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                             for p in (stdout, stderr)}))
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(f"exit={rc} {stdout.name}", flush=True)
        if rc:
            print(stdout.read_text(errors="replace")[-1600:], stderr.read_text(errors="replace")[-1600:])
            raise SystemExit(rc)
        return stdout.read_text()

    if args.suite == "lcs18":
        exe = Path(os.environ.get("RUNNER_TEMP", out.parent)) / "lcs18-issue12"
        run("compiler", ["g++", "--version"])
        run("compile", ["g++", "-O3", "-march=native", "-std=c++20", here / "lcs_graph.cpp",
                        "-lcrypto", "-o", exe])
        result = run("independent-graph", [exe]).splitlines()
        reference = here / "evidence/issue12-binary18-88ea4ba21268f171b3102bc681534559a1730191/roots.stdout"
        baseline = reference.read_text()
        triangles = sum(map(int,re.findall(r"triangles=(\d+)",baseline)))
        if result != [baseline.splitlines()[0], f"triangles={triangles} four_cliques=0"]:
            raise ValueError("independent graph or clique search disagrees with deletion outputs")
        return
    if args.suite.startswith("binary"):
        n = int(args.suite[6:])
        exe = Path(os.environ.get("RUNNER_TEMP", out.parent)) / f"binary{n}-issue12"
        run("compiler", ["g++", "--version"])
        run("compile", ["g++", "-O3", "-march=native", "-std=c++20", here / "binary_shards.cpp",
                        "-lcrypto", "-o", exe])
        count = {16: 35750, 18: 136136}[n]
        result = run("roots", [exe, n, 0, count])
        if n == 16:
            cases = json.loads((here.parents[1] / "binary-receipt.json").read_text())["results"]
            ref = next(c for c in cases if c["n"] == 16)
            expected = f"vertices=35750 edges={ref['forward_edges']} forward_sha256={ref['forward_rows_sha256']}"
            if result.splitlines()[0] != expected:
                raise ValueError("n=16 graph calibration differs")
        spans = [(int(a), int(b)) for a,b in re.findall(r"roots=\[(\d+),(\d+)\) triangles=\d+ four_cliques=0", result)]
        if spans != [(a, min(a+1024, count)) for a in range(0, count, 1024)]:
            raise ValueError("incomplete root coverage")
        return

    structure = here.parent / "structure"
    for name in ("verify", "frontier"):
        run("handoff-" + name, [sys.executable, "-B", structure / (name + ".py")], structure)
    run("round2-m3", [sys.executable, "-B", here.parent / "round2" / "verify_m3_progress.py"])
    def check(script, *options):
        return run(script, [sys.executable, "-B", here / (script + ".py"), *options])
    check("verify_archive")
    check("issue12-ae-check", out)
    check("issue12-j-check")
    check("j_two")
    check("quartic")
    check("upper")
    check("verify_seeds", out)
    check("issue12-m3weights", "--q9", structure / "m3-q9.json")
    check("issue12-ae-residue")
    check("tableau_binary")
    run("sat-version", [sys.executable, "-m", "pip", "show", "python-sat"])
    check("search55")
    certificates = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(out.glob("*.json")) if p.name != "receipt.json"}
    receipt["certificates_sha256"] = certificates
    (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
