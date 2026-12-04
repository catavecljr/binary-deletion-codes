"""Require the final theorem, its byte certificate, and their kernel axiom reports."""
from pathlib import Path
import re
import sys

report = Path(sys.argv[1]).read_text(encoding="utf8")
namespace = "BinaryDeletion.Frozen.BD04."
allowed = {"propext", "Classical.choice", "Quot.sound"}
target = namespace + "noBallCliqueFromFrozenBytes"
signature = rf"^{re.escape(target)}\s*:\s*(?:BinaryDeletion\.)?NoBallClique 14 5 5\s*$"
if not re.search(signature, report, flags=re.MULTILINE):
    sys.exit("Missing the closed type NoBallClique 14 5 5")
for name in ("frozenFileCertificate", "noBallCliqueFromFrozenBytes"):
    pattern = rf"^'{re.escape(namespace + name)}' depends on axioms: \[([^\]]*)\]$"
    found = re.findall(pattern, report, flags=re.MULTILINE)
    if len(found) != 1 or set(found[0].split(", ")) - allowed:
        sys.exit(f"Unexpected axiom report for {name}: {found}")
print(f"Verified closed type and both axiom reports for {target}")
