"""Transfer only certified word-order obstructions to saturated local profiles."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import argparse
import json


def match(small, big):
    for p in permutations(range(3)):
        masks = [sum(1 << j for j, b in enumerate(big) if all(a[i] <= b[p[i]] for i in range(3)))
                 for a in small]
        if not all(masks):
            continue
        order = sorted(range(len(small)), key=lambda i: masks[i].bit_count())

        @lru_cache(None)
        def assign(i, used):
            if i == len(order):
                return ()
            todo = masks[order[i]] & ~used
            while todo:
                bit = todo & -todo
                todo ^= bit
                rest = assign(i + 1, used | bit)
                if rest is not None:
                    return (bit.bit_length() - 1, *rest)
            return None

        choice = assign(0, 0)
        if choice is not None:
            cols = [None] * len(choice)
            for i, j in zip(order, choice):
                cols[i] = j
            return dict(rows=p, columns=cols)
    return None


def main():
    import sys
    here = Path(__file__).resolve().parent
    three = here.parent / "issue16-three"
    short = here.parent / "issue16-small-triples"
    sys.path[:0] = [str(short),str(three)]
    from equality import prior
    from k4q29_spectra import forbidden, local
    from combine import check_inventory, original_sha
    from probe import CASES
    from q9_search import embedding, fmt, profile
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--proofs",type=Path,required=True)
    cli.add_argument("--head",required=True)
    cli.add_argument("--out",type=Path,required=True)
    args = cli.parse_args()
    earlier = prior(short/"evidence/pr20.zip")
    shapes = local(forbidden(three/"evidence/pr18.zip"))
    assert [len(shapes[m]) for m in (6,7,8)] == [7,93,290]
    later = []
    targets = [(short/"q10-targets.txt").read_text().splitlines()[-1], *CASES["eight-face"]]
    for i,text in enumerate(targets):
        folder = args.proofs/f"uniform-core-{i}-{args.head}"
        check_inventory(folder,args.head)
        result = json.loads((folder/"case/result.json").read_text())
        assert (result["profile"],result["mode"],result["status"],result["exit"],result["proof_exit"]) == (
            text,"packing","UNSAT",20,0)
        assert original_sha(folder/"case/instance.cnf.gz") == result["sha256"]
        assert original_sha(folder/"case/solver.drat.gz") == result["proof"]["sha256"]
        later.append((profile(text),dict(certificate=i,cnf=result["sha256"],drat=result["proof"]["sha256"])))
    totals=Counter()
    with args.out.open("w") as out:
        for m in (6,7,8):
            for cols in shapes[m]:
                lengths = sorted(sum(int(c[r]) for c in cols) for r in range(3))
                if (m==7 and lengths==[16,28,28]) or (m==8 and any(n%4==0 for n in lengths)):
                    continue
                target = profile(" ".join(cols))
                for small,src in [*earlier,*later]:
                    witness = embedding(small,target)
                    if witness:
                        print(json.dumps(dict(size=m,target=fmt(target),lengths=lengths,excluded=fmt(small),
                                              source=src,injection=witness)),file=out)
                        totals[m]+=1
                        break
                else:
                    raise AssertionError(("uncovered",m,cols,lengths))
    assert totals[6] == 7 and totals[8] == 85
    print(json.dumps(dict(excluded=totals,admissible_six=0,seven_length=[16,28,28],eight_has_zero_residue=True)))


if __name__ == "__main__":
    main()
