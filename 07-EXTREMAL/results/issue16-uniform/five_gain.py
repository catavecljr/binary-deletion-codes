"""Transfer archived deletion contradictions to the universal small-alphabet gain bound."""
import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import combinations, combinations_with_replacement, permutations
import json
from math import comb
from pathlib import Path
from zipfile import ZipFile
from faces import match


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--evidence', type=Path, default=Path(__file__).resolve().parents[1]/'issue16-three/evidence')
    cli.add_argument('--out', type=Path)
    args = cli.parse_args()
    source = args.evidence / 'pr18.zip'
    assert sha256(source.read_bytes()).hexdigest() == 'bd546f7ea7932cb5edf7977c92a071882b0222fceb7e4d09d3dd26cb1a6283bc'
    with ZipFile(source) as f:
        catalog = json.loads(f.read('profiles.stdout').splitlines()[0])['ternary_catalog']
        bad = [(tuple(''.join(map(str, a)) for a in row['columns']), f'pr18:ternary:{i}')
               for i, row in enumerate(catalog) if row['witness'] is None]
        bad.extend((tuple(s.split()), f'pr18:four:{i}') for i, s in enumerate(f.read('cores.txt').decode('ascii').splitlines()))
    later = args.evidence / 'search-inputs.zip'
    assert sha256(later.read_bytes()).hexdigest() == 'd12567ba6ec2d623a371c2d887b3ab742c2a06b3b935e9ec9ded1bc828132471'
    with ZipFile(later) as z:
        raw = z.read('15992959307.zip')
        runs = json.loads(z.read('manifest.json'))
        run = next(r for r in runs if r['run'] == 47662902449)
        meta = next(a for a in run['artifacts'] if a['id'] == 15992959307)
        assert run['status'] == 'success' and sha256(raw).hexdigest() == meta['sha256']
        with ZipFile(BytesIO(raw)) as f:
            assert f.read('head.txt').decode('ascii').strip() == run['head']
            rows = [json.loads(s) for s in f.read('search/queries.jsonl').splitlines()]
            record = next(r for r in rows if r['id'] == 20)['result']
            assert record['profile'] == record['core'] == '334 334 334 344'
            assert record['status'] == 'UNSAT' and record['nodes'] == 148602
            later_pattern = (tuple(record['core'].split()), '47662902449/15992959307/search/queries.jsonl:20')
    perms = tuple(permutations(range(3)))
    opts = sorted({''.join(p) for s in ['244', '334', '344', '444'] for p in permutations(s)})
    results = []
    counts = Counter()
    for size, required in [(4, 13), (5, 15)]:
        for cols in combinations_with_replacement(opts, size):
            if cols.count('444') > 1 or sum(sum(map(int, c)) - 8 for c in cols) != required:
                continue
            if tuple(cols) != min(tuple(sorted(''.join(c[i] for i in o) for c in cols)) for o in perms):
                continue
            for p, loc in sorted(bad, key=lambda row: (len(row[0]), row)) + [later_pattern]:
                injection = match(p, cols)
                if injection is not None:
                    results.append(dict(profile=cols, forbidden=p, source=loc, **injection))
                    counts[size] += 1
                    break
            else:
                raise ValueError(('missing contradiction', cols))
    assert counts == {4: 3, 5: 17}
    min_surplus = []
    for h in (4, 5):
        values = []
        for f in combinations_with_replacement(range(1, 5), h):
            gain = sum(f) - 8
            lower = sum(max(b + 2 * a - 2, 4 * (a + b + c - 8)) for a, b, c in combinations(f, 3))
            values.append(lower - 5 * gain)
        assert len(values) == comb(h + 3, 3)
        min_surplus.append(min(values))
    assert min_surplus == [0, 4]
    print(json.dumps(dict(excluded=counts, gain=[0, 4, 7, 10, 12, 14, 15, 16], high_support_surplus=min_surplus)))
    if args.out:
        args.out.write_text(''.join(json.dumps(r) + '\n' for r in results), encoding='utf-8')


if __name__ == '__main__':
    main()
