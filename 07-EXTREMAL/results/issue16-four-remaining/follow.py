"""Test small projections shared by entire support strata and their complete candidate spectra."""
from pathlib import Path
import json
import sys
from decide import HERE, verify, triple
from profile_batch import solve as quartet_union

PROBES = (
    "224 442 443 443 444",
    "114 114 114 114 114 114 442 442 443 443 444",
    "144 144 144 144 144 244 344 344 434",
)


def main(index):
    folder = Path("evidence/case")
    binaries = Path("solver/bin")
    if index < len(PROBES):
        p = PROBES[index]
        result = triple(p, "word", 900, folder, binaries, Path("."))
    else:
        rows = (HERE/"q14n40-three-high-full.txt").read_text().splitlines()
        assert len(rows) == len(set(rows)) == 9
        start = 3*(index-len(PROBES))
        assert 0 <= start < len(rows)
        result = quartet_union(rows[start:start+3], binaries, folder, 1100)
    if result["status"] == "UNSAT":
        assert (result["exit"], result["proof_exit"]) == (20, 0)
        assert "s VERIFIED" in (folder/"verify.stdout").read_text()
    elif result["status"] == "SAT":
        p = result.get("witness_profile", result.get("profile"))
        assert verify(p,result["words"]) == result["lcs"] and max(result["lcs"]) <= 4
    else:
        assert result["status"] == "UNKNOWN"
    print(json.dumps(result))


if __name__ == "__main__":
    main(int(sys.argv[1]))
