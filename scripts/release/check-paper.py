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
        f"({n},{t})  {adj}",
        f"({n},{t})  {row['proof_nodes']:9,}  {tree}",
        f"M_{t}({n})={m}",
    ]
    for entry in expected:
        if entry not in paper:
            sys.exit(f"Manuscript missing {entry!r}")
    block = re.search(r"```\n([01\s]+)\n```", appendix)
    words = block[1].split() if block else []
    if sorted(words) != sorted(row["witness"]["words"]):
        sys.exit(f"Appendix witness mismatch for ({n},{t})")
    print(f"({n},{t}) optimum={m} witness={len(words)} nodes={row['proof_nodes']} OK")

if len(sys.argv) > 2:
    rendered = Path(sys.argv[2]).read_text(encoding="utf-8")
    digests = sorted(re.findall(r"\b[0-9a-f]{64}\b", rendered))
    expected = sorted(r[key] for r in rows for key in ("adjacency_sha256", "tree_sha256"))
    if digests != expected:
        sys.exit("PDF must contain all ten complete graph and tree digests")
    sections = re.split(r"\bA\.[1-5]\.\s+Length\s+", rendered)[1:]
    if len(sections) != len(rows):
        sys.exit("Missing PDF appendix section")
    for section, row in zip(sections, rows):
        words = re.findall(rf"\b[01]{{{row['n']}}}\b", section)
        if sorted(words) != sorted(row["witness"]["words"]):
            sys.exit(f"PDF appendix mismatch for ({row['n']},{row['t']})")
    if "structured certificates" not in " ".join(rendered.split()):
        sys.exit("Missing PDF proof scope")
    print("PDF: all ten digests and all five appendix witness groups match the replay")
