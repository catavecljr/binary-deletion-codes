"""Check the reconstructed local spectra and compare two LCS algorithms on the four actual rows."""
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "issue16-four-small"))
sys.path.insert(0, str(HERE.parent / "issue16-four-coupled"))
from four_orders import bit_lcs
from sources import collect
from support3_middle import lcs


def collect_face(folder):
    head = "ad13611bb617b2bf5d8894de3fdd968a5a6d0943"
    source = dict(id=16008035326, sha256="0010636af6855750f8a3e0af2586e26b6b60458547a791c9873f4ce39e5f410e")
    collect("four-cert-face19-" + head, source, folder, head, 47697311795)


def compare(folder):
    for name in ("face-odd-cases.json", "q15-companions.json"):
        def project(path):
            return [(r["f"], r["lengths"], r["orbits"], r["layers"], r["open"],
                     [c["profile"] for c in r["certificates"]]) for r in json.loads(path.read_text())]
        assert project(HERE / name) == project(folder / name)
    actual = []
    for name in ("support3-even.jsonl", "support3-more.jsonl", "support3-constructions.jsonl"):
        for line in (HERE / name).read_text().splitlines():
            r = json.loads(line)
            if "words" not in r:
                continue
            w = r["words"]
            pairs = [bit_lcs(a, b) for a, b in combinations(w, 2)]
            assert len(w) == 4 and all(len(a) == r["n"] for a in w)
            assert pairs == [lcs(a, b) for a, b in combinations(w, 2)] and max(pairs) <= 4
            actual.append(dict(q=r["q"], n=r["n"], words=w, lcs=pairs))
    (folder / "independent-words.json").write_text(json.dumps(actual) + "\n")
    assert set(r["q"] for r in actual) == set(range(2, 22))
    print(json.dumps(dict(constructions=len(actual), pairs=6 * len(actual), alphabet_range=[2, 21])))


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        collect_face(Path(sys.argv[2]))
    elif sys.argv[1] == "check":
        compare(Path(sys.argv[2]))
    else:
        raise ValueError(sys.argv)
