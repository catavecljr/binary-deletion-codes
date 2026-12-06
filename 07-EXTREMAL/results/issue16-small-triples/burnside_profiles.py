"""Count all three-word spectra by Burnside on multisets of deficit columns."""
import argparse
from itertools import product
import json


def fixed_spectra(q, deficit, permutation):
    """Coefficient of X^q U^d V^d W^d for this single permutation of the rows."""
    width = deficit + 1
    stride = (width**3, width**2, width, 1)
    coefficients = [0] * ((q+1)*stride[0])
    coefficients[0] = 1
    seen = set()
    # All deficits are nonnegative. A coordinate exceeding d can never occur.
    for column in product(range(min(4, deficit)+1), repeat=3):
        if column in seen:
            continue
        orbit = []
        current = column
        while current not in seen:
            orbit.append(current)
            seen.add(current)
            current = tuple(current[r] for r in permutation)
        assert current == column
        size = len(orbit)
        a,b,c = map(sum, zip(*orbit))
        if max(a,b,c) > deficit:
            continue
        shift = size*stride[0] + a*stride[1] + b*stride[2] + c
        # Multiplying by (1-X^size U^a V^b W^c)^(-1). Ascending the
        # X exponent makes every nonnegative multiplicity available exactly once.
        for used in range(size,q+1):
            for i in range(a,width):
                for j in range(b,width):
                    head = used*stride[0] + i*stride[1] + j*stride[2]
                    for at in range(head+c,head+width):
                        coefficients[at] += coefficients[at-shift]
    return coefficients[-1]


def count(q, n):
    if q < 1 or not 0 <= n <= 4*q:
        raise ValueError('expected q >= 1 and 0 <= n <= 4*q')
    deficit = 4*q-n
    identity, swap, cycle = (fixed_spectra(q,deficit,p) for p in [(0,1,2),(1,0,2),(1,2,0)])
    total = identity + 3*swap + 2*cycle
    if total % 6:
        raise AssertionError('nonintegral Burnside average')
    return dict(q=q,n=n,row_deficit=deficit,identity=identity,transposition=swap,
                three_cycle=cycle,orbits=total//6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('parameters',type=int,nargs='*',metavar='Q_OR_N',help='pairs q n')
    args = parser.parse_args()
    if len(args.parameters)%2:
        parser.error('supply q and n for every case')
    cases = [(5,17),(5,18),(7,23)] if not args.parameters else zip(args.parameters[::2],args.parameters[1::2])
    for q,n in cases:
        print(json.dumps(count(q,n),separators=(',',':')))


if __name__=='__main__':
    main()
