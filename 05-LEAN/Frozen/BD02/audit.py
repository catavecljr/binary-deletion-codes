"""Check closed theorem signatures and the kernel's raw axiom output."""
from pathlib import Path
import re
import sys

report = Path(sys.argv[1]).read_text(encoding="utf8")
ns = "BinaryDeletion.Frozen.BD02."
allowed = {"propext", "Classical.choice", "Quot.sound"}
signatures = {"noBallCliqueFromFrozenBytes": "NoBallClique 12 4 5",
              "maxCodeSizeFromFrozenBytes": "maxCodeSize 12 4 = 6"}
for name, signature in signatures.items():
    pattern = rf"^{re.escape(ns + name)}\s*:\s*(?:BinaryDeletion\.)?{re.escape(signature)}\s*$"
    if not re.search(pattern, report, re.MULTILINE):
        sys.exit(f"Missing closed type for {name}")
for name in ["frozenFileCertificate", *signatures]:
    pattern = rf"^'{re.escape(ns + name)}' depends on axioms:\s*\[([^\]]+)\]$"
    found = re.findall(pattern, report, re.MULTILINE)
    if len(found) != 1 or set(re.split(r",\s*", found[0])) - allowed:
        sys.exit(f"Unaccepted axiom report for {name}: {found}")
print("Verified both closed types and all three axiom reports.")
