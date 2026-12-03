"""Check the numerical claims in the candidate manuscript against the Python receipt."""
import json
from pathlib import Path
import re
import sys

paper = Path("paper/manuscript.md").read_text(encoding="utf-8")
rows = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
cases = [(12, 3, 12), (12, 4, 6), (13, 4, 7), (14, 5, 6), (15, 5, 7)]
if [(r["n"], r["t"], r["exact_computational_optimum"]) for r in rows] != cases:
    sys.exit("Missing or incorrect optimum in the five-case receipt")

appendices = re.split(r"^### A\.[1-5]\. ", paper, flags=re.MULTILINE)[1:]
if len(appendices) != len(cases):
    sys.exit("Expected five witness appendices")

for row, appendix in zip(rows, appendices):
    n, t, m = row["n"], row["t"], row["exact_computational_optimum"]
    params = f"| ({n},{t}) | "
    counts = [m, row["vertices"], row["edges"], row["forbidden_clique"], row["proof_nodes"]]
    adj, tree = row["adjacency_sha256"], row["tree_sha256"]
    expected = [
        params + " | ".join(f"{value:,}" for value in counts) + " |",
        params + f"{adj[:32]} | {adj[32:]} |",
        params + f"{row['proof_nodes']:,} | {tree[:32]} | {tree[32:]} |",
        f"M_{t}({n})={m}",
    ]
    for entry in expected:
        if entry not in paper:
            sys.exit(f"Manuscript missing {entry!r}")
    words = re.findall(r"^- ([01]+)$", appendix, flags=re.MULTILINE)
    if sorted(words) != sorted(row["witness"]["words"]):
        sys.exit(f"Appendix witness mismatch for ({n},{t})")
    print(f"({n},{t}) optimum={m} witness={len(words)} nodes={row['proof_nodes']} OK")
