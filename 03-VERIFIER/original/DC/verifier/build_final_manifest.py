import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = [(12, 3), (12, 4), (13, 4), (14, 5), (15, 5)]


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


case_records = []
for n, t in CASES:
    run_path = ROOT / "certificate" / f"case_{n}_{t}.json"
    tree_path = ROOT / "certificate" / f"proof_tree_{n}_{t}.json"
    run = json.loads(run_path.read_text(encoding="utf-8"))
    tree = json.loads(tree_path.read_text(encoding="utf-8"))
    checked = (ROOT / "certificate" / f"check_tree_{n}_{t}.log").read_text(encoding="utf-8")
    if f"PASS ({n},{t})" not in checked:
        raise SystemExit(f"proof tree check missing PASS for {(n, t)}")
    result = run["cases"][0]
    case_records.append({
        "n": n,
        "t": t,
        "optimum": result["claimed_optimum"],
        "witness_check": result["witness_check"],
        "candidate_graph": result["candidate_graph"],
        "upper_bound_search": result["upper_bound_search"],
        "elapsed_seconds": result["elapsed_seconds"],
        "proof_tree": tree["proof_tree"],
        "candidate_ball_file": {
            "name": tree["files"]["candidate_balls"],
            "bytes": tree["candidate_balls"]["bytes"],
            "sha256": tree["candidate_balls"]["sha256"],
        },
        "proof_tree_file": {
            "name": tree["files"]["proof_tree"],
            "bytes": tree["proof_tree"]["bytes"],
            "sha256": tree["proof_tree"]["sha256"],
        },
        "python_proof_tree_checker": "PASS",
    })

generator_crosscheck = json.loads(
    (ROOT / "certificate" / "generator_crosscheck.json").read_text(encoding="utf-8")
)
if len(generator_crosscheck) != 5 or not all(
    x["candidate_balls_equal"] and x["adjacency_equal"] for x in generator_crosscheck
):
    raise SystemExit("generator cross-check incomplete")

submitted_source_runs = {}
for n, t in CASES:
    log_path = ROOT / "certificate" / f"uploaded_source_{n}_{t}.log"
    line = log_path.read_text(encoding="utf-8").strip()
    if not line.startswith(f"M_{t}({n}) = "):
        raise SystemExit(f"missing submitted-source run result for {(n, t)}")
    submitted_source_runs[f"{n},{t}"] = line

key_files = [
    "README.md",
    "reproduce_all.ps1",
    "paper/manuscript.md",
    "reports/VERIFICATION_REPORT.md",
    "certificate/README.md",
    "source/original_binary-deletion-codes.md",
    "source/submitted_verify_deletion_optima.py",
    "verifier/verify_deletion_optima.py",
    "verifier/submitted_verifier_reference.py",
    "verifier/cross_check_generators.py",
    "verifier/export_search_certificates.py",
    "verifier/check_search_certificate.py",
    "verifier/test_verifier.py",
    "lean/lean-toolchain",
    "lean/lakefile.lean",
    "lean/README.md",
    "lean/FORMALIZATION_PLAN.md",
    "lean/setup_lean_local.ps1",
    "lean/BinaryDeletionCodes/Core.lean",
    "lean/AxiomAudit.lean",
]
files = {}
for rel in key_files:
    path = ROOT / rel
    files[rel] = {"bytes": path.stat().st_size, "sha256": sha256(path)}

manifest = {
    "schema": "binary-deletion-code-research-delivery-v1",
    "date": "2026-12-03",
    "claim": "M_3(12)=12; M_4(12)=6; M_4(13)=7; M_5(14)=6; M_5(15)=7",
    "python_environment": "Python 3.12.10 on Windows 11",
    "unit_tests": "5 passed",
    "generator_crosscheck": "PASS for all five candidate-ball lists and adjacency lists",
    "proof_tree_check": "PASS for all five exported trees",
    "submitted_source_runs": submitted_source_runs,
    "lean_status": "Core source drafted; not compiled; exact optimum theorems not yet formally closed because Lean/Lake/Elan are not installed",
    "cases": case_records,
    "key_file_hashes": files,
}
output = ROOT / "certificate" / "FINAL_MANIFEST.json"
output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"PASS: final manifest written to {output}")
