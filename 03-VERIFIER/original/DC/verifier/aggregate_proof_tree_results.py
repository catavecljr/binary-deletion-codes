import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cases = [(12, 3), (12, 4), (13, 4), (14, 5), (15, 5)]
results = []
for n, t in cases:
    meta_path = ROOT / "certificate" / f"proof_tree_{n}_{t}.json"
    log_path = ROOT / "certificate" / f"check_tree_{n}_{t}.log"
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    log = log_path.read_text(encoding="utf-8")
    if f"PASS ({n},{t})" not in log:
        raise SystemExit(f"missing PASS record for {(n, t)}")
    results.append({
        "n": n,
        "t": t,
        "claimed_optimum": metadata["claimed_optimum"],
        "candidate_vertices": metadata["graph"]["vertices"],
        "candidate_edges": metadata["graph"]["edges"],
        "proof_tree_nodes": metadata["proof_tree"]["nodes"],
        "proof_tree_bytes": metadata["proof_tree"]["bytes"],
        "proof_tree_sha256": metadata["proof_tree"]["sha256"],
        "candidate_balls_sha256": metadata["candidate_balls"]["sha256"],
        "adjacency_sha256": metadata["graph"]["adjacency_sha256"],
        "python_checker": "PASS",
    })

output = ROOT / "certificate" / "proof_tree_check_results.json"
output.write_text(json.dumps({
    "schema": "binary-deletion-code-proof-tree-check-results-v1",
    "all_five_passed": len(results) == 5,
    "cases": results,
}, indent=2) + "\n", encoding="utf-8")
print(f"PASS: {len(results)} proof trees checked")
print(output)
