"""Read DIMACS independently, check its digest and optionally a CaDiCaL SAT model."""
import argparse
import hashlib
import json
from pathlib import Path


def read_model(path):
    assignment = {}
    with path.open('rb') as stream:
        for line in stream:
            if not line.startswith(b'v '):
                continue
            for lit in map(int, line.split()[1:]):
                if not lit:
                    continue
                name = abs(lit)
                value = lit > 0
                assert name not in assignment or assignment[name] == value
                assignment[name] = value
    assert assignment
    return assignment


def inspect(path, model=None):
    hasher = hashlib.sha256()
    assignment = read_model(model) if model is not None else None
    checked = 0
    variables = clauses = None
    with path.open('rb') as stream:
        for line in stream:
            hasher.update(line)
            words = line.split()
            if not words or words[0] == b'c':
                continue
            if words[0] == b'p':
                assert variables is None and len(words) == 4 and words[1] == b'cnf'
                variables, clauses = map(int, words[2:])
                continue
            assert variables is not None and words[-1] == b'0'
            literals = [int(x) for x in words[:-1]]
            assert all(1 <= abs(v) <= variables for v in literals)
            distinct = set(literals)
            assert len(distinct) == len(literals) and all(-v not in distinct for v in literals)
            if assignment is not None:
                assert any(assignment.get(abs(v)) is (v > 0) for v in literals), checked + 1
            checked += 1
    assert checked == clauses and variables is not None
    if assignment is not None:
        assert max(assignment) <= variables
    return dict(variables=variables, clauses=checked, sha256=hasher.hexdigest(),
                checked_model=assignment is not None)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dimacs', type=Path)
    parser.add_argument('--model', type=Path)
    parser.add_argument('--sha256')
    args = parser.parse_args()
    result = inspect(args.dimacs, args.model)
    if args.sha256 is not None:
        assert result['sha256'] == args.sha256
    print(json.dumps(result))
