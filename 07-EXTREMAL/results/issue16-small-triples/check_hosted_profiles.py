"""Audit distinct hosted rows, Burnside totals, and every old deletion certificate."""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
from zipfile import ZipFile
from burnside_profiles import count
from rank_burnside import penalty,run

PREVIOUS_SHA256='1070186f7afada4890d12dfd5795687d1e2b6d5335c365af04be046a059cd6e8'
ENDPOINT_SHA256='bd546f7ea7932cb5edf7977c92a071882b0222fceb7e4d09d3dd26cb1a6283bc'
PERMS=tuple(permutations(range(3)))


def canonical(columns):
    return min(tuple(sorted(''.join(c[r] for r in perm) for c in columns)) for perm in PERMS)


def sources(pr20,pr18):
    @lru_cache(None)
    def file_records(name):
        return tuple(json.loads(line) for line in pr20.read(name).splitlines())

    @lru_cache(None)
    def bad(name, index):
        if name=='pr18:double-444':
            assert index==0
            return ['444','444']
        if name=='pr18:cores.txt':
            return pr18.read('cores.txt').decode().splitlines()[index].split()
        if name=='pr18:ternary_catalog':
            row=json.loads(pr18.read('profiles.stdout').splitlines()[0])['ternary_catalog'][index]
            assert row['witness'] is None
            return [''.join(map(str,c)) for c in row['columns']]
        raw=file_records(name)[index]
        if 'id' in raw:
            assert raw['id']==index
        row=raw.get('result',raw)
        assert row['status']=='UNSAT'
        cols=row['profile'].split()
        if 'core_indices' in row:
            indices=row['core_indices']
            assert len(indices)==len(set(indices)) and all(0<=j<len(cols) for j in indices)
            assert [cols[j] for j in indices]==row['core'].split()
        return row.get('core',row['profile']).split()
    return bad


def one(z, q, n, blocked):
    assert z.read('classify.exit.txt').strip()==b'0'
    expected=count(q,n)['orbits']
    ranked=run(q,n)['rank_orbits']
    source=z.read(f'profiles/{q}-{n}.jsonl')
    distinct=set()
    pending=set()
    status=Counter()
    for line in source.splitlines():
        rec=json.loads(line)
        cols=rec['profile'].split()
        assert len(cols)==q and all(len(c)==3 and all(ch in '01234' for ch in c) for c in cols)
        assert all(sum(int(c[r]) for c in cols)==n for r in range(3))
        assert sum(penalty(tuple(4-int(x) for x in c)) for c in cols)<=64-4*(3*n-8*q)
        representative=canonical(cols)
        assert representative not in distinct
        distinct.add(representative)
        dense=canonical(tuple(c for c in cols if '0' not in c))
        assert list(dense)==rec['canonical_dense'].split()
        status[rec['status']]+=1
        if rec['status']=='UNKNOWN':
            pending.add(' '.join(dense))
            continue
        # These three search ledgers describe the stage before the 106 new queries.
        assert rec['status']=='UNSAT'
        small=blocked(*rec['source'])
        assert small==rec['core'].split()
        rows,ids=rec['injection']
        assert tuple(rows) in PERMS and len(ids)==len(small)==len(set(ids))
        assert all(0<=i<len(dense) for i in ids)
        for old,j in zip(small,ids):
            assert all(int(old[r])<=int(dense[j][rows[r]]) for r in range(3))
    assert len(distinct)==ranked
    assert sorted(pending)==z.read(f'profiles/unknown-{q}-{n}.txt').decode().splitlines()
    return dict(q=q,n=n,total=expected,rank_excluded=expected-ranked,ranked=ranked,
                old_unsat=status['UNSAT'],pending_profiles=status['UNKNOWN'],pending_cores=len(pending),
                ledger_sha256=sha256(source).hexdigest())


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('hosted',type=Path,help='directory containing small-profiles-{q}-HEAD.zip')
    cli.add_argument('pr20',type=Path)
    cli.add_argument('pr18',type=Path)
    cli.add_argument('--head',help='read downloaded artifact directories at this commit')
    a=cli.parse_args()
    assert sha256(a.pr20.read_bytes()).hexdigest()==PREVIOUS_SHA256
    assert sha256(a.pr18.read_bytes()).hexdigest()==ENDPOINT_SHA256
    with ZipFile(a.pr20) as old, ZipFile(a.pr18) as short:
        blocked=sources(old,short)
        for q,ns in ((5,(17,18)),(7,(23,))):
            if a.head:
                folder=a.hosted/f'small-profiles-{q}-{a.head}'
                assert (folder/'head.txt').read_text().strip()==a.head
                class Members:
                    @staticmethod
                    def read(name):
                        return (folder/name).read_bytes()
                for n in ns:
                    print(json.dumps(dict(head=a.head,**one(Members,q,n,blocked)),separators=(',',':')))
                continue
            paths=list(a.hosted.glob(f'small-profiles-{q}-*.zip'))
            assert len(paths)==1
            with ZipFile(paths[0]) as z:
                head=z.read('head.txt').strip().decode()
                assert paths[0].name.endswith('-'+head+'.zip')
                for n in ns:
                    print(json.dumps(dict(head=head,**one(z,q,n,blocked)),separators=(',',':')))


if __name__=='__main__':
    main()
