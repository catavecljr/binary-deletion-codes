"""Pre-screen the two residual price inequalities for private faces."""
from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from zipfile import ZipFile
import json
import argparse
from faces import match


def lower(c):
    a, b, z = sorted(map(int, c))
    return a * b if a + b + z > 8 else b + 2 * a - 2


def candidates(e, loss):
    target = 4 * e - 16 + loss
    raw = [(12 - sum(map(int, c)), c) for c in map(''.join, product('1234', repeat=3))]
    types = sorted((d, c, lower(c) - 4 * (4 - d)) for d, c in raw if d <= target)
    perms = tuple(permutations(range(3)))

    def visit(start, cols, need, deficit, budget):
        if not need:
            if deficit:
                return
            lengths = [sum(int(c[i]) for c in cols) for i in range(3)]
            if sum((4 * e - a) // 4 for a in lengths) >= 3 - loss:
                return
            ordered = tuple(sorted(cols))
            if ordered != min(tuple(sorted(''.join(c[i] for i in p) for c in cols)) for p in perms):
                return
            yield ordered
            return
        for index in range(start, len(types)):
            d, c, charge = types[index]
            if d * need > deficit:
                break
            if charge <= budget:
                yield from visit(index + (c == '444'), cols + (c,), need - 1, deficit - d, budget - charge)

    yield from visit(0, (), e, target, 4 * loss)


def all_bans(archive):
    assert sha256(archive.read_bytes()).hexdigest() == 'd12567ba6ec2d623a371c2d887b3ab742c2a06b3b935e9ec9ded1bc828132471'
    ids = {0, 2, 3, 5, 6, 7, 8, 11, 12, 13, 20, 22}
    with ZipFile(archive) as z:
        run = next(r for r in json.loads(z.read('manifest.json')) if r['run'] == 47662902449)
        assert run['status'] == 'success' and run['head'] == '2b51088c0c40a6c53f3bcde8370cf1475f1053f9'
        meta = next(a for a in run['artifacts'] if a['id'] == 15992959307)
        raw = z.read('15992959307.zip')
        assert sha256(raw).hexdigest() == meta['sha256']
        with ZipFile(BytesIO(raw)) as inner:
            assert inner.read('head.txt').decode().strip() == run['head']
            records = [json.loads(s) for s in inner.read('search/queries.jsonl').splitlines()]
    bans = []
    for row in records:
        if row['id'] in ids:
            r = row['result']
            assert r['status'] == 'UNSAT' and r['profile'] == r['core'] and r['nodes'] > 0
            bans.append((tuple(r['profile'].split()), row['id']))
    assert len(bans) == len(ids)
    return sorted(bans, key=lambda item: (len(item[0]), item[0]))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--archive', type=Path, default=Path(__file__).resolve().parents[1]/'issue16-three/evidence/search-inputs.zip')
    cli.add_argument('--out', type=Path)
    args = cli.parse_args()
    known = all_bans(args.archive)
    ledger = []
    for e, loss, expected in ((5, 2, 34), (6, 1, 558)):
        counts, opened = Counter(), []
        for p in candidates(e, loss):
            counts['total'] += 1
            for small, source in known:
                if len(small) > e:
                    break
                injection = match(small, p)
                if injection is not None:
                    counts['excluded'] += 1
                    ledger.append(dict(profile=' '.join(p), core=' '.join(small), source=source, **injection))
                    break
            else:
                opened.append(' '.join(p))
        assert counts['total'] == counts['excluded'] == expected and not opened
        print(json.dumps(dict(e=e, loss=loss, counts=counts, open=opened)))
    mins = []
    low_charge = []
    for h in (4, 5):
        values = []
        for f in combinations_with_replacement(range(1, 5), h):
            gain = sum(f) - 8
            triples = list(combinations(f, 3))
            p = sum(max(b + 2 * a - 2, 4 * (a + b + c - 8)) for a, b, c in triples)
            values.append(3 * (p - 4 * gain) - 2 * (gain + h - 3))
            projection_costs = [lower(tuple(map(str, t))) for t in triples]
            if h == 4 and sum(projection_costs) - 4 * gain <= 4:
                low_charge.append(f)
        mins.append(min(values))
    assert mins == [0, 11] and low_charge == [(1, 1, 3, 4), (1, 1, 4, 4), (1, 2, 4, 4)]
    print(json.dumps(dict(source_queries=len(known), local_surplus=mins, loss_one_high=low_charge)))
    if args.out:
        args.out.write_text(''.join(json.dumps(r, separators=(',', ':'))+'\n' for r in ledger), encoding='utf-8')


if __name__ == '__main__':
    main()
