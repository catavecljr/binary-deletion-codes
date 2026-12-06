"""Rebuild every n=16 pair by bit-parallel LCS and compare its graph digest."""

from hashlib import sha256
import json
from pathlib import Path

import numba
import numpy as np


@numba.njit
def fill_row(row, values, vertex, popcount, n, cutoff):
    ones = values[vertex]
    zeros = ones ^ ((1 << n) - 1)
    num_edges = 0
    for later in range(vertex + 1, len(values)):
        word = values[later]
        state = 0
        for _ in range(n):
            positions = ones if word & 1 else zeros
            combined = state | positions
            state = combined & ~(combined - ((state << 1) | 1))
            word >>= 1
        if popcount[state] <= cutoff:
            row[later // 8] |= 1 << (later % 8)
            num_edges += 1
    return num_edges


def main():
    expected = json.loads(Path(__file__).with_name("binary-receipt.json").read_text(encoding="utf-8"))
    case = next(item for item in expected["results"] if item["n"] == 16 and item["t"] == 6)
    n, t = case["n"], case["t"]
    popcount = np.array([word.bit_count() for word in range(1 << n)], dtype=np.uint8)
    values = np.array(
        [word for word in range(1 << n) if t < popcount[word] < n - t],
        dtype=np.int64,
    )
    row = np.zeros((len(values) + 7) // 8, dtype=np.uint8)
    digest = sha256()
    num_edges = 0
    for vertex in range(len(values)):
        row.fill(0)
        num_edges += fill_row(row, values, vertex, popcount, n, n - t - 1)
        digest.update(row.tobytes())

    expected_record = (case["vertices"], case["forward_edges"], case["forward_rows_sha256"])
    actual = (len(values), num_edges, digest.hexdigest())
    if actual != expected_record:
        raise SystemExit(f"LCS and deletion-ball graphs differ: {actual}")
    print(f"numpy={np.__version__} numba={numba.__version__}")
    print(f"LCS graph agrees: {actual[0]} vertices, {actual[1]} edges, sha256={actual[2]}")


if __name__ == "__main__":
    main()
