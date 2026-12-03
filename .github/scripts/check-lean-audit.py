"""Check the recorded output of the project's final #print axioms calls."""

import re
import sys
from pathlib import Path

target, log_path = sys.argv[1:]
final_theorem = {"BD03": "maxCodeSize_13_4", "BD04": "maxCodeSize_14_5"}[target]
expected = {
    f"BinaryDeletion.{target}.{name}"
    for name in ("lowerBound", "noClique", "exactOptimum", final_theorem)
}
allowed_axioms = {"propext", "Classical.choice", "Quot.sound"}
output = Path(log_path).read_text(encoding="utf-8")
pattern = r"^'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)\s*$"
for report in re.finditer(pattern, output, re.MULTILINE):
    theorem, axioms = report.groups()
    if theorem not in expected:
        raise SystemExit(f"Unexpected or duplicate audit output for {theorem}")
    expected.remove(theorem)
    unexpected = {a.strip() for a in (axioms or "").split(",") if a.strip()} - allowed_axioms
    if unexpected:
        raise SystemExit(f"{theorem} depends on unexpected axioms: {sorted(unexpected)}")
if expected:
    raise SystemExit(f"Missing audit output: {sorted(expected)}")
print(f"All four {target} axiom reports passed.")
