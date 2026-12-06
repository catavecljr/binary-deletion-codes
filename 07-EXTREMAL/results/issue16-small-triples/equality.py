"""Classify rank-saturating three-word spectra at q=7,10 by deletion into prior receipts."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement as choices, permutations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

PERMS = tuple(permutations(range(3)))


def canon(cols):
    return min(tuple(sorted(''.join(c[i] for i in p) for c in cols)) for p in PERMS)


def spectra(q):
    n = (8*q+16)//3
    assert 3*n == 8*q+16
    d = 4*q-n
    parts = [v for k in range(d+1) for v in choices(range(1,5),k) if sum(v)==d]
    for deficits in choices(parts,3):
        total = sum(map(len,deficits))
        if total > q:
            continue
        dense = ['444']*(q-total)
        edge = []
        for r,row in enumerate(deficits):
            for loss in row:
                col = '4'*r + str(4-loss) + '4'*(2-r)
                (edge if loss==4 else dense).append(col)
        full = canon(dense+edge)
        assert list(map(sum,zip(*[(int(c[0]),int(c[1]),int(c[2])) for c in full])))==[n]*3
        yield full,canon(dense)


def prior(zfile):
    """Read the raw hosted query/truncated core and packing receipts."""
    from q9_search import profile
    bad = {}
    assert sha256(zfile.read_bytes()).hexdigest() == "1070186f7afada4890d12dfd5795687d1e2b6d5335c365af04be046a059cd6e8"
    with ZipFile(zfile) as z:
        assert z.read("head.txt").strip() == b"1281d198d29968da6e874bc52c7ebb91dc967995"
        assert z.read("classified.exit.txt").strip() == b"0"
        for name in sorted(z.namelist()):
            if name.startswith('inputs/') and name.endswith(('/queries.jsonl','/packing.jsonl')):
                for line_no,raw in enumerate(z.open(name)):
                    entry = json.loads(raw)
                    v = entry.get('result', entry)
                    if v['status']!='UNSAT':
                        continue
                    cols = profile(v.get('core',v['profile']))
                    bad.setdefault(cols,dict(file=name,id=line_no))
    return sorted(bad.items(), key=lambda item:(len(item[0]),sum(map(sum,item[0])),item[0]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source',type=Path,help='published issue16-three source directory')
    ap.add_argument('combined',type=Path,help='fixed PR20 combined hosted artifact ZIP')
    ap.add_argument('--out',type=Path,required=True)
    args = ap.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    from q9_search import embedding,fmt,profile
    from k4q29_spectra import forbidden
    historic = prior(args.combined)
    pr18 = forbidden(args.source/'evidence/pr18.zip')
    args.out.mkdir(parents=True,exist_ok=True)
    for q in (7,10):
        results = []
        unknown = set()
        for full,core in sorted(spectra(q)):
            record = dict(profile=' '.join(full),dense=' '.join(core))
            banned = next((p for k in range(2,5) for p in combinations(core,k) if p in pr18),None)
            if banned:
                record.update(status='PR18',core=' '.join(banned))
            else:
                columns = profile(' '.join(core))
                for bad,source in historic:
                    match=embedding(bad,columns)
                    if match:
                        record.update(status='UNSAT',core=fmt(bad),source=source,rows=match[0],columns=match[1])
                        break
                else:
                    unknown.add(' '.join(core))
                    record.update(status='UNKNOWN')
            results.append(record)
        counts = Counter(r['status'] for r in results)
        assert len(results) == len({r["profile"] for r in results}) == {7:20, 10:84}[q]
        assert len(unknown) == {7:0, 10:7}[q]
        (args.out/f'equality-q{q}.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in results),encoding='ascii')
        (args.out/f'unknown-q{q}.txt').write_text(''.join(k+'\n' for k in sorted(unknown)),encoding='ascii')
        print(json.dumps(dict(q=q,n=(8*q+16)//3,orbits=len(results),counts=counts,unknown_cores=len(unknown),sha256=sha256(args.combined.read_bytes()).hexdigest())))


if __name__=='__main__':
    main()
