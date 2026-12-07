"""Verify the two unmodified source ZIPs, their member manifests and previous coverage."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
HEAD='0b0f64160c65ca39d968490e5063a471d9329247'
RUN=47709060470
ARCHIVES=(('near-faces',16011709739,'3832de1b4a2c1edbf53da7be3decf1a4a5997737fce13591ff8b7e80ad4bedb4'),
          ('near-coverage',16011823424,'5371f72394677d49e2e8c236d9cf2a361fb2915a9505bbc4fa4bfde9c9126b22'))


def main():
    for kind,artifact,expected in ARCHIVES:
        p=HERE/'original'/f'{kind}-{HEAD}.zip'
        raw=p.read_bytes(); assert sha256(raw).hexdigest()==expected
        with ZipFile(p) as z:
            assert z.read('head.txt').decode().strip()==HEAD
            for line in z.read('SHA256SUMS').decode().splitlines():
                digest,member=line.split(maxsplit=1)
                assert sha256(z.read(member.removeprefix('./'))).hexdigest()==digest
            if kind=='near-faces':
                for key in ('historical','cores','faces','compare'):
                    assert int(z.read(key+'.exit.txt'))==0
                for member,local in [('rebuilt-cores.txt','obstructions.txt'),('primary-21.txt','original-anchors.txt')]:
                    assert z.read(member)==(HERE/local).read_bytes().replace(b'\r\n',b'\n')
            else:
                assert int(z.read('aggregate.exit.txt'))==0
                open_rows=[json.loads(s) for s in z.read('open-anchors.jsonl').splitlines()]
                assert sorted(r['index'] for r in open_rows if r['q']==21)==[0,2,6,8,10,13,16]
        print(json.dumps(dict(head=HEAD,run=RUN,artifact=artifact,archive=p.name,bytes=len(raw),sha256=expected)))


if __name__=='__main__':main()
