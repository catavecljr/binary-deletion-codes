"""Require the expected byte and theorem receipts from the final Lean module."""
from pathlib import Path
import re
import sys

text = " ".join(Path(sys.argv[1]).read_text(encoding="utf-8").split())
expected = ("treeBytes.data 11 = some 1990243", "NoBallClique 12 3 11", "maxCodeSize 12 3 = 12")
if not all(item in text for item in expected):
    raise SystemExit("missing the exact frozen-byte theorem types")
for theorem in ("frozenFileCertificate", "noBallCliqueFromFrozenBytes", "maxCodeSizeFromFrozenBytes"):
    pattern = rf"'BinaryDeletion\.Frozen\.BD01\.{theorem}' depends on axioms: \[([^]]+)\]"
    found = re.search(pattern, text)
    if not found or set(found[1].split(", ")) != {"propext", "Classical.choice", "Quot.sound"}:
        raise SystemExit(f"unexpected axioms for {theorem}")
print("BD-01 final types and allowed axioms verified")
