"""Fetch the two additional general three-word obstructions for the twelve-letter proof."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from support_inputs import collect_face
from support3_middle import check_q19
from sources import collect

HEAD = 'b372ce85f1f29537ed24a12c126f91fdefeea352'
NAME = 'coupled-query-3-' + HEAD
ARCHIVE = dict(id=16006892708, sha256='6f437bee1116f62219c5a3023eeb5a0b50de599c1121daa496198befac88f43a')
RUN = 47696688963
FACE19 = 'four-cert-face19-ad13611bb617b2bf5d8894de3fdd968a5a6d0943.zip'


def load_inputs(folder):
    folder.mkdir(parents=True, exist_ok=True)
    collect_face(folder)
    first = check_q19(folder / FACE19)
    collect(NAME, ARCHIVE, folder, HEAD, RUN)
    with ZipFile(folder / (NAME + '.zip')) as z:
        pref = 'case-39/'
        second = json.loads(z.read(pref+'result.json'))
        assert (second['profile'], second['mode'], second['status'], second['exit'], second['proof_exit']) == (
            '212 244 244 344 344 444', 'word', 'UNSAT', 20, 0)
        command = json.loads(z.read(pref+'encode.command.json'))
        assert command[2].endswith('/issue16-three/formula.py') and command[3:5] == [second['profile'],'word']
        assert [int(z.read(pref+k+'.exit.txt')) for k in ('encode','solver','verify')] == [0,20,0]
        assert b's VERIFIED' in z.read(pref+'verify.stdout')
        for filename, digest in [('instance.cnf',second['sha256']), ('solver.drat',second['proof']['sha256'])]:
            assert sha256(gzip.decompress(z.read(pref+filename+'.gz'))).hexdigest() == digest
    return first, second


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archives',type=Path)
    p.add_argument('old',type=Path)
    p.add_argument('out',type=Path)
    a = p.parse_args()
    old = set(a.old.read_text().splitlines())
    assert len(old) == 183
    records = load_inputs(a.archives)
    assert all(v['profile'] not in old for v in records)
    pool = old.union(v['profile'] for v in records)
    a.out.write_text(''.join(s+'\n' for s in sorted(pool)),encoding='ascii')
    print(json.dumps(dict(historical=len(old), additions=[r['profile'] for r in records], total=len(pool))))
