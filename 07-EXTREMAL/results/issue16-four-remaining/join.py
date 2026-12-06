"""Verify partitions, historical evidence and new finite word-order decisions."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from hashlib import file_digest
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SUITE = HERE / "low-six"
sys.path[:0] = [str(SUITE), str(HERE.parent / "issue16-four-coupled")]
from match import Target, check_injection, columns
from sources import collect
from decide import verify


def read(path):
    return json.loads(path.read_bytes())


def profiles(path):
    return {json.loads(line)["profile"] for line in path.read_text().splitlines()}


def fetch():
    manifest = read(SUITE / "archives.json")
    with ThreadPoolExecutor(max_workers=3) as pool:
        downloads = []
        for entry in manifest:
            if "repo_path" in entry:
                continue
            folder = Path("archives") / entry["head"]
            folder.mkdir(parents=True, exist_ok=True)
            downloads.append(pool.submit(collect, Path(entry["archive"]).stem, entry, folder,
                                         entry["head"], entry["run"]))
        for task in downloads:
            task.result()
    subprocess.run([sys.executable, "-B", str(SUITE / "review.py"), "--ci", "archives",
                    "--repo", ".", "--mode", "receipts"], check=True)


def artifact(head, name, step):
    folder = Path("parts") / f"quartet-{name}-{head}"
    assert (folder / "head.txt").read_text().strip() == head
    assert int((folder / f"{step}.exit.txt").read_text()) == 0
    for line in (folder / "SHA256SUMS").read_text().splitlines():
        digest, suffix = line.split("  ./", 1)
        with (folder / suffix).open("rb") as src:
            assert file_digest(src, "sha256").hexdigest() == digest
    return folder


def partition(head, kind):
    united = set()
    for i in range(12):
        folder = artifact(head, f"set-{kind}-{i}", "partition")
        meta = read(folder / "tables.txt.meta.json")
        assert (meta["schema"], meta["mode"], meta["scope"], meta["shard"]) == (1, kind, "all", [i, 12])
        assert meta["archive_manifest"] == sha256((SUITE / "archives.json").read_bytes()).hexdigest()
        data = (folder / "tables.txt").read_bytes()
        assert meta["output"] == "tables.txt" and meta["sha256"] == sha256(data).hexdigest()
        entries = set(data.decode().splitlines())
        assert len(entries) == meta["count"]
        united.update(entries)
    ref = (profiles(SUITE / "low-reference.jsonl") if kind == "low" else
           set((SUITE / "six1334-reference.txt").read_text().splitlines()))
    assert united == ref and len(ref) == (89 if kind == "low" else 6)
    return united


def decision(head, label, filename):
    folder = artifact(head, label, "decision") / "case"
    result = read(folder / filename)
    rc = int((folder / "solver.exit.txt").read_text())
    assert rc == result["exit"]
    status = result["status"]
    if status == "UNSAT":
        assert rc == 20 and int((folder / "verify.exit.txt").read_text()) == result["proof_exit"] == 0
        assert "s VERIFIED" in (folder / "verify.stdout").read_text()
        assert (folder / "solver.drat.gz").is_file()
    elif status == "SAT":
        p = result.get("witness_profile", result.get("profile"))
        assert rc == 10 and verify(p, result["words"]) == result["lcs"] and max(result["lcs"]) <= 4
    else:
        assert status == "UNKNOWN" and rc in (0, 20, 124)
    return result


def audit(head):
    low = partition(head, "low")
    six = partition(head, "six")
    survivors = profiles(SUITE / "low-surviving.jsonl")
    assert len(survivors) == 8 and survivors <= low
    requests = read(HERE / "necessary-queries.json")
    outcomes = []
    for i, item in enumerate(requests):
        r = decision(head, f"probe-{i}", "result.json" if item["arity"] == 3 else "decision.json")
        assert r["profile"] == item["profile"]
        outcomes.append(r)
    evidence = Path("evidence")
    coverage = {}
    with (evidence / "injections.jsonl").open("w") as log:
        for kind, inputs, related in (("low", survivors, (0, 1, 2)), ("six-1334", six, (3,))):
            remaining = []
            for table in sorted(inputs):
                target = Target(columns(table))
                excluded = False
                for i in related:
                    q = columns(requests[i]["profile"])
                    rows, labels = target.embedding(q)
                    check_injection(q, target.big, rows, labels)
                    print(json.dumps(dict(scope=kind, table=table, query=i, rows=rows, labels=labels,
                                          status=outcomes[i]["status"])), file=log)
                    excluded |= outcomes[i]["status"] == "UNSAT"
                if not excluded:
                    remaining.append(table)
            coverage[kind] = dict(count=len(inputs), remaining=remaining)
    groups = read(HERE / "extension-groups.json")
    populations = Counter()
    tables = set()
    lifts = []
    for i, item in enumerate(groups):
        r = decision(head, f"lift-{i}", "decision.json")
        assert r["profiles"] == item["profiles"]
        for p in r["profiles"]:
            assert p not in tables
            tables.add(p)
            assert len(columns(p)) == item["q"] and list(map(sum, zip(*columns(p)))) == [item["n"]]*4
        populations[item["q"]] += len(r["profiles"])
        lifts.append(dict(q=item["q"], n=item["n"], **r))
    assert populations == {7: 5, 12: 1, 14: 6, 18: 6, 19: 19}
    assert sum(populations.values()) == len(tables) == 37
    report = dict(head=head, low_before_historical_decisions=len(low), coverage=coverage,
                  projections=outcomes, lifted_groups=lifts, lifted_counts=populations)
    (evidence / "coverage.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(dict(head=head, low=len(low), six=len(six),
                          queries=[r["status"] for r in outcomes],
                          remaining={k:len(v["remaining"]) for k,v in coverage.items()},
                          lifted=[(r["q"],len(r["profiles"]),r["status"]) for r in lifts])))


if __name__ == "__main__":
    if sys.argv[1:] == ["fetch"]:
        fetch()
    elif sys.argv[1:] == ["targets"]:
        groups = read(HERE / "extension-groups.json")
        for q in sorted({group["q"] for group in groups}):
            expected = [p for group in groups if group["q"] == q for p in group["profiles"]]
            actual = (Path("evidence") / f"extension-{q}.stdout").read_text().splitlines()
            assert sorted(actual) == sorted(expected)
            print(q, len(actual))
    else:
        assert len(sys.argv) == 3 and sys.argv[1] == "join"
        audit(sys.argv[2])
