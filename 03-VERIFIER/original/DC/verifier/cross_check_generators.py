"""Cross-check the submitted recurrence against direct position combinations."""
import hashlib
import json
from pathlib import Path

from verify_deletion_optima import (
    CODES, build_compatibility_graph, generate_candidate_balls, graph_fingerprint
)
from submitted_verifier_reference import deletion_balls, compatible_neighbors

CASES = list(CODES)
results = []
for n, t in CASES:
    kept = n - t
    universe = 1 << kept
    forbidden = 1 | (1 << (universe - 1))

    submitted = sorted({
        ball for ball in deletion_balls(n, kept) if not (ball & forbidden)
    })
    independent = generate_candidate_balls(n, kept)
    if submitted != independent:
        raise SystemExit(f"candidate-ball mismatch at {(n, t)}")

    submitted_adj = compatible_neighbors(submitted, universe)
    independent_adj = build_compatibility_graph(independent, kept)
    if submitted_adj != independent_adj:
        raise SystemExit(f"adjacency mismatch at {(n, t)}")

    fingerprint = graph_fingerprint(independent, independent_adj, kept)
    results.append({
        "n": n, "t": t,
        "candidate_balls_equal": True,
        "adjacency_equal": True,
        **fingerprint,
    })
    print(
        f"PASS generator+graph cross-check ({n},{t}) "
        f"vertices={fingerprint['vertices']} edges={fingerprint['edges']} "
        f"adj={fingerprint['adjacency_sha256']}",
        flush=True,
    )

output = Path(__file__).resolve().parents[1] / "certificate" / "generator_crosscheck.json"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(f"CERTIFICATE_WRITTEN {output}", flush=True)
