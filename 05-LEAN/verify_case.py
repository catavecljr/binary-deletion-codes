"""Build and audit one of BD-02 through BD-05 with the locked Lean toolchain."""

from argparse import ArgumentParser
from pathlib import Path
import re
import subprocess


PROJECT = Path(__file__).resolve().parent / 'source/Lean-Formalization'
PREFIX = 'BinaryDeletionFormalization'
EXPECTED = {2: '12_4', 3: '13_4', 4: '14_5', 5: '15_5'}
STANDARD_AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}


def build(*targets):
    subprocess.run(['lake', '--fail-fast', 'build', *targets], cwd=PROJECT, check=True)


def build_shards(shards):
    for source in sorted(shards):
        target = '.'.join(source.relative_to(PROJECT).with_suffix('').parts)
        build(target)


def check_audit(case, report):
    names = dict(re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", report))
    prefix = f'BinaryDeletion.BD{case:02}'
    required = {f'{prefix}.exactOptimum', f'{prefix}.maxCodeSize_{EXPECTED[case]}'}
    if not required.issubset(names):
        raise ValueError(f'Missing axiom audit for {required - names.keys()}')
    for name, raw_axioms in names.items():
        extras = {x.strip() for x in raw_axioms.split(',') if x.strip()} - STANDARD_AXIOMS
        if extras:
            raise ValueError(f'Unexpected axioms for {name}: {extras}')


def verify(case):
    label = f'BD{case:02}'
    model = PROJECT / PREFIX
    if case in (2, 4):
        build(f'{PREFIX}.{label}Weights')
        shards = list((model / f'{label}Checks').glob('*.lean'))
    else:
        build(f'{PREFIX}.{label}Grid', f'{PREFIX}.{label}Root')
        shards = [path for path in (model / f'{label}Proofs').glob('*.lean')
                  if not path.stem.startswith('Owners')]
    if not shards:
        raise ValueError(f'No proof shards found for {label}')

    # A sequential schedule bounds the maximum number of expensive Lean jobs.
    build_shards(model.glob(f'{label}RootColour*.lean'))
    build_shards(shards)
    build(f'{PREFIX}.{label}Exact')
    result = subprocess.run(['lake', 'env', 'lean', f'{label}FinalAxiomAudit.lean'],
                            cwd=PROJECT, check=True, stdout=subprocess.PIPE, encoding='utf-8')
    print(result.stdout, end='')
    check_audit(case, result.stdout)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('case', choices=EXPECTED, type=int)
    verify(parser.parse_args().case)
