"""Check the eight minimal three-row spectra for the 11/12-copy layer bound."""

import argparse
import hashlib
import io
from itertools import combinations_with_replacement, permutations
import json
from pathlib import Path
import sys
from zipfile import ZipFile


def minimal_inputs():
    near = ('344', '434', '443')
    shapes = set()
    for start, take in ((('444',), 3), ((), 5)):
        for choices in combinations_with_replacement(near, take):
            shapes.add(min(tuple(sorted(''.join(c[i] for i in p) for c in start+choices))
                           for p in permutations(range(3))))
    return sorted(shapes)


def archived(evidence, max_columns=5):
    pins = {'pr18.zip': 'bd546f7ea7932cb5edf7977c92a071882b0222fceb7e4d09d3dd26cb1a6283bc',
            'anchor-inputs.zip': '4e40af0bd9f485efbf6e47647e1c5853c7eb09b20b09f6915f7a8a0b5f4a22db',
            'search-inputs.zip': 'd12567ba6ec2d623a371c2d887b3ab742c2a06b3b935e9ec9ded1bc828132471'}
    bad = {'444 444': 'full two-label projection'}

    def ledger(z, outer):
        for name in z.namelist():
            if not name.endswith(('/queries.jsonl', '/packing.jsonl')) and name not in ('queries.jsonl', 'packing.jsonl'):
                continue
            for line in z.read(name).splitlines():
                row = json.loads(line)
                rec = row.get('result', row)
                if rec.get('status') != 'UNSAT':
                    continue
                key = rec['core'] if 'core' in rec else rec['profile']
                if len(key.split()) <= max_columns:
                    bad.setdefault(key, f'{outer}/{name}#{row.get("id", rec["profile"])}')

    for filename, expected in pins.items():
        data = (evidence / filename).read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected
        with ZipFile(io.BytesIO(data)) as z:
            if filename == 'pr18.zip':
                for row in json.loads(z.read('profiles.stdout').splitlines()[0])['ternary_catalog']:
                    if row['witness'] is None:
                        key = ' '.join(''.join(map(str, col)) for col in row['columns'])
                        bad.setdefault(key, filename+'/profiles.stdout')
                for key in z.read('cores.txt').decode().splitlines():
                    bad.setdefault(key, filename+'/cores.txt')
            elif filename == 'anchor-inputs.zip':
                ledger(z, filename)
            else:
                for name in z.namelist():
                    if name.endswith('.zip'):
                        with ZipFile(io.BytesIO(z.read(name))) as part:
                            ledger(part, filename+'/'+name)
    return bad


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='directory containing q9_search.py and evidence/')
    parser.add_argument('--remaining', type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.source.resolve()))
    from q9_search import embedding, profile
    library = archived(args.source/'evidence')
    left = []
    for row in minimal_inputs():
        text = ' '.join(row)
        target = profile(text)
        for small, src in sorted(library.items(), key=lambda item: (len(item[0]), item[0])):
            match = embedding(profile(small), target)
            if match:
                print(json.dumps({'input': text, 'old_core': small, 'source': src,
                                  'rows': match[0], 'columns': match[1]}))
                break
        else:
            left.append(text)
            print(json.dumps({'input': text, 'status': 'uncertified'}))
    if args.remaining:
        args.remaining.write_text(''.join(s+'\n' for s in left), encoding='ascii')


if __name__ == '__main__':
    main()
