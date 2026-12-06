"""Materialize minimal forbidden triples with their primary hosted archive locations."""

import argparse
import json
from pathlib import Path
import sys


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('small_triples',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('index',type=Path)
    args=p.parse_args()
    sys.path.insert(0,str(args.small_triples.resolve()))
    from short_profiles import prior_receipts
    old,_=prior_receipts()
    rows=[{'input':' '.join(''.join(map(str,c)) for c in core), 'source':where}
          for core,where in old.items()]
    rows.sort(key=lambda r:(len(r['input']),r['input']))
    args.output.write_text(''.join(row['input']+'\n' for row in rows),encoding='ascii')
    args.index.write_text(''.join(json.dumps(row)+'\n' for row in rows),encoding='ascii')
    print(len(rows))


if __name__=='__main__':
    main()
