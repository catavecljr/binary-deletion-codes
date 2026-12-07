"""Decide explicit three- or four-word projections and audit their real rows or proof exits."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/"issue16-four-small"),str(HERE.parent/"issue16-three")]
from experiment import solve as triple
from four_orders import solve as quartet
from cross_witnesses import lcs


def verify(profile, words):
    cols=[tuple(map(int,c)) for c in profile.split()]
    rows=[[ord(x)-48 for x in w] if isinstance(w,str) else w for w in words]
    assert len(rows)==len(cols[0])
    for i,w in enumerate(rows):
        assert Counter(w)==+Counter({j:c[i] for j,c in enumerate(cols)})
    return [lcs(a,b) for a,b in combinations(rows,2)]


def main(part):
    inputs=json.loads((HERE/"necessary-queries.json").read_text())
    assert len({(r["arity"],r["profile"]) for r in inputs})==len(inputs)
    item=inputs[part]
    profile=item["profile"]
    bin_dir=Path("solver/bin")
    dest=Path("evidence/case")
    if item["arity"]==3:
        result=triple(profile,"word",850,dest,bin_dir,Path("."))
    else:
        assert item["arity"]==4
        result=quartet(profile,bin_dir,dest,950)
    if result["status"]=="SAT":
        pairs=verify(profile,result["words"])
        assert pairs==result["lcs"] and max(pairs)<=4
    elif result["status"]=="UNSAT":
        assert (result["exit"],result["proof_exit"])==(20,0)
        assert "s VERIFIED" in (dest/"verify.stdout").read_text()
    else:
        assert result["status"]=="UNKNOWN"
    data={k:result[k] for k in ("profile","status","exit","proof_exit","words","lcs") if k in result}
    print(json.dumps(dict(label=item["label"],arity=item["arity"],**data)))


if __name__=="__main__":
    if sys.argv[1]=="projection":
        main(int(sys.argv[2]))
    elif sys.argv[1]=="extension":
        from profile_batch import solve as decide_group
        cases=json.loads((HERE/"extension-groups.json").read_text())
        item=cases[int(sys.argv[2])]
        for p in item["profiles"]:
            cols=[tuple(map(int,c)) for c in p.split()]
            assert len(cols)==item["q"] and list(map(sum,zip(*cols)))==[item["n"]]*4
        result=decide_group(item["profiles"],Path("solver/bin"),Path("evidence/case"),850)
        if result["status"]=="SAT":
            assert verify(result["witness_profile"],result["words"])==result["lcs"] and max(result["lcs"])<=4
        elif result["status"]=="UNSAT":
            assert (result["exit"],result["proof_exit"])==(20,0)
        print(json.dumps({k:result[k] for k in ("profiles","status","exit","proof_exit","witness_profile","words","lcs") if k in result}))
    else:
        raise ValueError(sys.argv)
