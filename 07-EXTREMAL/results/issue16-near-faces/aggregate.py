"""Check the partition of anchors and retain each unresolved orbit by name."""
import json
from collections import Counter
from pathlib import Path
import subprocess
import sys


def read_checked(path, head):
    assert (path / "head.txt").read_text().strip() == head
    subprocess.run(["sha256sum", "--quiet", "-c", "SHA256SUMS"], cwd=path, check=True)


def main(head):
    prep = Path("prep")
    read_checked(prep, head)
    results = {}
    unresolved = []
    summaries = json.loads((prep / "faces.json").read_text())
    for q, n, initial, heavy, total in ((21,57,26,1,17),(22,59,206,5,101),(23,61,311,13,273)):
        primary = (prep / f"primary-{q}.txt").read_text().splitlines()
        meta = summaries[str(q)]
        assert (meta["all"], len(meta["live"]), len(set(primary)), len(primary)) == (initial,heavy,total,total)
        seen = {}
        leaves = Counter()
        for i in range(16):
            path = Path("partitions") / f"near-trees-{q}-{i}-{head}"
            read_checked(path, head)
            assert all(int((path / (cmd + ".exit.txt")).read_text()) == 0 for cmd in ["build", "replay"])
            batch = json.loads((path / "verified.json").read_text())
            assert (batch["q"],batch["n"],batch["part"],batch["parts"]) == (q,n,i,16)
            assert [r["index"] for r in batch["rows"]] == list(range(i,total,16))
            for row in batch["rows"]:
                index = row["index"]
                assert index not in seen and row["excluded"] == (row["leaves"].get("open", 0) == 0)
                seen[index] = row["excluded"]
                leaves.update(row["leaves"])
                if not row["excluded"]:
                    unresolved.append(dict(q=q,n=n,index=index,anchor=primary[index],part=i))
        assert set(seen) == set(range(total))
        results[q] = dict(n=n,initial_faces=initial,heavy_faces=heavy,anchors=total,
                          excluded=sum(seen.values()), open=total-sum(seen.values()),nodes=leaves)
    out=Path("evidence")
    (out / "coverage.json").write_text(json.dumps(results,indent=2)+"\n")
    (out / "open-anchors.jsonl").write_text("".join(json.dumps(x)+"\n" for x in unresolved))
    print(json.dumps(results))


if __name__ == "__main__":
    main(sys.argv[1])
