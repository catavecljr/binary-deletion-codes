"""Require the final theorem, its byte certificate, and their kernel axiom reports."""
from pathlib import Path
import re
import sys

report = Path(sys.argv[1]).read_text(encoding="utf8")
namespace = "BinaryDeletion.Frozen.BD04."
allowed = {"propext", "Classical.choice", "Quot.sound"}
signatures = {"noBallCliqueFromFrozenBytes": "NoBallClique 14 5 5",
              "maxCodeSizeFromFrozenBytes": "maxCodeSize 14 5 = 6"}
for name, signature in signatures.items():
    pattern = rf"^{re.escape(namespace + name)}\s*:\s*(?:BinaryDeletion\.)?{re.escape(signature)}\s*$"
    if not re.search(pattern, report, flags=re.MULTILINE):
        sys.exit(f"Missing closed type for {name}")
for name in ["frozenFileCertificate", *signatures]:
    pattern = rf"^'{re.escape(namespace + name)}' depends on axioms:\s*\[([^\]]+)\]$"
    found = re.findall(pattern, report, flags=re.MULTILINE)
    if len(found) != 1 or set(re.split(r",\s*", found[0])) - allowed:
        sys.exit(f"Unexpected axiom report for {name}: {found}")
print("Verified both closed types and all three axiom reports.")
