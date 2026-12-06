"""Fetch immutable inputs and assemble disjoint graph shards for the seven-shared-letter proof."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / "issue16-four-coupled"))
from sources import collect


def fetch(folder):
    manifest = json.loads((HERE / "high7" / "h7-review-archives.json").read_text())
    items = [i for i in manifest if "repo_path" not in i]
    assert len(manifest) == 14 and len(items) == 13
    def read(item):
        dest = folder / item["head"]
        dest.mkdir(parents=True, exist_ok=True)
        collect(Path(item["archive"]).stem, item, dest, item["head"],item["run"])
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(read, items))
    print(json.dumps(dict(archives=len(items), runs=sorted({i["run"] for i in items}))))


def combine(parts,head):
    all_spectra = {}
    coarse = layouts = 0
    for graph in range(21):
        folder = parts / f"four-cert-h7-graph-{graph%7}-{head}"
        assert (folder/"head.txt").read_text().strip() == head
        assert int((folder/f"graph-{graph}.exit.txt").read_text()) == 0
        output = [json.loads(s) for s in (folder/f"graph-{graph}.stdout").read_text().splitlines()]
        summary = output[-1]
        counts = output[-2]
        assert counts['graph'] == graph and summary['outer'] == 540 and summary['eligible'] == 21
        assert counts["coarse"] == summary["coarse"] and counts["layouts"] == summary["viable_layouts"]
        rows = [json.loads(s) for s in (folder/f"graph-{graph}.jsonl").read_text().splitlines()]
        assert len(rows) == counts['orbits'] == summary['complete_spectra'] and summary['remaining'] == 0
        coarse += counts['coarse']
        layouts += counts['layouts']
        for row in rows:
            assert row['profile'] not in all_spectra
            all_spectra[row['profile']] = dict(graph=graph, **row)
    prior = (HERE.parent/"issue16-four-coupled/h7-all-four.txt").read_text().splitlines()
    assert (coarse,layouts,len(all_spectra)) == (132,7,126)
    assert set(all_spectra) == set(prior)
    result = dict(outer=540, eligible=21, coarse=coarse, layouts=layouts, quartet_orbits=len(all_spectra), remaining=0)
    (Path("evidence")/"injections.jsonl").write_text("".join(json.dumps(r)+"\n" for _,r in sorted(all_spectra.items())))
    (Path("evidence")/"high7.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        fetch(Path(sys.argv[2]))
    elif sys.argv[1] == "combine":
        combine(Path(sys.argv[2]),sys.argv[3])
    else:
        raise ValueError(sys.argv)
