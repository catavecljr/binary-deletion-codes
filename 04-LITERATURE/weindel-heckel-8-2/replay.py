"""Reproduce the binary (8,2) review. Fresh outputs are written under run/."""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "run"
UPSTREAM = "graph/source/analysis/baselines"
EDGE_HASH = "5b2a17b5bacb9f0fb3552a33e24cbaab8261515bc2e9463e5a8294442844b850"

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run_step(receipt, name, *arguments):
    command = [sys.executable, "-X", "utf8", "-u", *arguments]
    # The converter also starts Python child processes.
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    result = subprocess.run(command, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, encoding="utf-8")
    body = result.stdout
    # Preserve source-relative tracebacks while removing installation locations.
    for prefix, label in [(ROOT, "."), (Path(sys.prefix), "<python-env>"),
                          (Path(sys.base_prefix), "<python-base>")]:
        for spelling in [str(prefix), prefix.as_posix()]:
            body = body.replace(spelling, label)
    log = OUT / (name + ".log")
    log.write_bytes(body.encode("utf-8"))
    row = {"argv": ["python", *command[1:]], "exit": result.returncode,
           "log": log.name, "sha256": digest(log)}
    receipt["steps"].append(row)
    print(f"{name}: exit={result.returncode} ({log.name})", flush=True)
    result.check_returncode()
    return body

def last_json(body):
    return json.loads(body[body.rfind("\n{") + 1:])

def require(test, message):
    if not test:
        raise ValueError(message)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gurobi", action="store_true", help="also attempt the upstream Gurobi CLI")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    packages = ["lmdb", "numpy", "ortools", "scipy"] + (["gurobipy"] if args.gurobi else [])
    receipt = {"start_beijing": datetime.now(timezone(timedelta(hours=8))).isoformat(),
               "python": sys.version.split()[0], "versions": {}, "steps": [], "verified": False}
    try:
        receipt["versions"] = {p: version(p) for p in packages}
        exact = last_json(run_step(receipt, "01-exact", "exact/verify.py"))
        require(exact["criteria_disagreements"] == 0 and exact["maximum"] == 7 and
                exact["independent_sets_by_size_0_through_8"][7:] == [1404, 0] and
                exact["edges_sha256"] == EDGE_HASH, "enumeration mismatch")
        run_step(receipt, "02-graph", "graph/replay.py")
        cpsat = last_json(run_step(receipt, "03-cpsat", "solver/crosscheck_cpsat.py"))
        require(cpsat["status"] == "OPTIMAL" and cpsat["max_primal"] == cpsat["max_dual"] == 7,
                "edge model did not close at 7")
        highs = last_json(run_step(receipt, "04-highs", "solver/crosscheck_highs.py"))
        require(highs["gap"] == 0 and abs(highs["max_primal"] - 7) < 1e-7,
                "packing model did not close at 7")
        lp = last_json(run_step(receipt, "05-lp", UPSTREAM + "/upper_bounds/upper_bound_LP.py",
                                "--n", "8", "--s", "2", "--q", "2", "--solver", "scipy", "--json"))
        require(lp["lp_bound_floor"] == 8, "LP upper-bound mismatch")
        receipt["sha256_inputs"] = {p: digest(ROOT / p) for p in [
            "graph/source/src/graphs/deletion/binary/s2/graph_d_s2_n8_q2.lmdb/data.mdb",
            "graph/graph_d_s2_n8_q2.mapping", "graph/verified.graph", "exact/edges.tsv"]}
        if args.gurobi:
            path = OUT / "gurobi_results/gurobi_results.json"
            if path.exists():
                path.unlink()  # A previous result cannot stand in for this attempt.
            run_step(receipt, "06-gurobi", UPSTREAM + "/lower_bounds/gurobi_mis.py",
                     "--metis-file", "graph/verified.graph", "--threads", "1", "--timeout", "30",
                     "--mip-gap", "0", "--output", "run/gurobi_results", "--log-dir", "run/gurobi_logs")
            entry = json.loads(path.read_bytes())["runs"][0]
            receipt["gurobi_run"] = entry
            if "error" in entry:
                require("size-limited license" in entry["error"], entry["error"])
                receipt["gurobi_outcome"] = "license_limit_no_bounds"
            else:
                status = entry["status"]
                require(status in {"OPTIMAL", "TIME_LIMIT", "NODE_LIMIT", "SOLUTION_LIMIT", "INTERRUPTED"},
                        f"unexpected Gurobi status {status}")
                lower, upper = entry["lower_bound"], entry["upper_bound"]
                require(0 <= lower <= 7 and (lower == 0 or entry["valid"]), "invalid Gurobi incumbent")
                require(upper is None or upper >= 7 - 1e-7, "invalid Gurobi upper bound")
                if status == "OPTIMAL":
                    require(lower == upper == 7, "unexpected Gurobi optimum")
                receipt["gurobi_outcome"] = status
        receipt["verified"] = True
    finally:
        (OUT / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")

if __name__ == "__main__":
    main()
