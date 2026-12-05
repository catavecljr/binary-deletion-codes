"""Check fresh compiler output against the pinned theorem types and axiom lists."""
import sys
from pathlib import Path

case, actual_name, expected_name = sys.argv[1:]
expected = Path(expected_name).read_text(encoding="utf-8")
actual = Path(actual_name).read_text(encoding="utf-8")
# Lean line-wraps the certificate type. Compare tokens including the namespace,
# complete statements, and every axiom line. The reference is in the pinned ZIP.
if " ".join(expected.split()) not in " ".join(actual.split()):
    raise SystemExit(f"{case}: fresh declarations or axiom lines differ from reference")
instance = {"BD03": "13_4", "BD05": "15_5"}[case]
required = {
    f"balls_{instance}.bin byte identical",
    f"no_clique_tree_{instance}.bin byte identical",
    f"{case}FrozenExact exit 0",
}
if missing := required.difference(actual.splitlines()):
    raise SystemExit(f"{case}: missing fresh output {sorted(missing)}")
print(expected.strip())
