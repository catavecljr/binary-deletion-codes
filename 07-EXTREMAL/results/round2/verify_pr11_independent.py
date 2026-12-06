"""Check every PR #11 profile and length vector without importing its verifier."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path


def lcs_length(left, right):
    """Bit differences of an LCS DP row, indexed by positions in right."""
    positions = {}
    for index, symbol in enumerate(right):
        positions[symbol] = positions.get(symbol, 0) | (1 << index)
    row = 0
    for symbol in left:
        candidates = row | positions.get(symbol, 0)
        row = candidates & ~(candidates - ((row << 1) | 1))
    return row.bit_count()


def check_witness(words, e):
    if len(words) != 3:
        raise ValueError("Expected three core words")
    for word in words:
        counts = Counter(word)
        if set(counts) != set(range(e)) or any(value > 2 for value in counts.values()):
            raise ValueError(f"Invalid core word: {word!r}")
    if any(lcs_length(x, y) > 2 for x, y in combinations(words, 2)):
        raise ValueError(f"Core words share an output of length three: {words!r}")


def forbidden_prefix_pairs(word, e):
    tails = [0] * e
    for a, b, c in combinations(word, 3):
        tails[c] |= 1 << (e * a + b)
    return tails


def admissible_words(counts, forbidden, first_predecessors=None):
    """Reject an extension at exactly the first completed forbidden triple."""
    e = len(counts)
    remaining = list(counts)
    prefix = []
    width = sum(counts)
    pair_extension = [
        [
            sum(1 << (e * a + b) for a in range(e) if letters & (1 << a))
            for b in range(e)
        ]
        for letters in range(1 << e)
    ]

    def search(letters, pairs):
        if len(prefix) == width:
            yield tuple(prefix)
            return
        for symbol in range(e):
            if remaining[symbol] == 0 or pairs & forbidden[symbol]:
                continue
            if first_predecessors is not None:
                predecessor = first_predecessors[symbol]
                if predecessor is not None and not letters & (1 << predecessor):
                    continue
            remaining[symbol] -= 1
            prefix.append(symbol)
            yield from search(letters | (1 << symbol), pairs | pair_extension[letters][symbol])
            prefix.pop()
            remaining[symbol] += 1

    yield from search(0, 0)


def exclude_profile(e, full, double_pairs):
    """Complete multiset DFS with no final-word catalogs or reused search code."""
    columns = [(1, 1, 1)] * (e - full - sum(double_pairs))
    for row, count in enumerate(double_pairs):
        columns += [tuple(1 if index == row else 2 for index in range(3))] * count
    columns += [(2, 2, 2)] * full
    counts = tuple(zip(*columns))
    same_type = {}
    predecessors = []
    for symbol, pattern in enumerate(columns):
        predecessors.append(same_type.get(pattern))
        same_type[pattern] = symbol

    roots = 0
    compatible_pairs = 0
    for first in admissible_words(counts[0], [0] * e, predecessors):
        roots += 1
        first_tails = forbidden_prefix_pairs(first, e)
        for second in admissible_words(counts[1], first_tails):
            compatible_pairs += 1
            second_tails = forbidden_prefix_pairs(second, e)
            combined = [u | v for u, v in zip(first_tails, second_tails)]
            third = next(admissible_words(counts[2], combined), None)
            if third is not None:
                raise ValueError(f"An excluded profile is feasible: {(first, second, third)!r}")
    return {"e": e, "full": full, "double_pairs": double_pairs,
            "canonical_first_words": roots, "compatible_first_pairs": compatible_pairs}


def audit(directory):
    vectors = []
    excluded = []
    accepted_profiles = 0
    for e in range(9):
        data = json.loads((directory / f"e{e}.json").read_text(encoding="utf-8"))
        if data["e"] != e:
            raise ValueError(f"Alphabet size differs in e{e}")
        expected_keys = {
            (full, pairs)
            for full in (0, 1)
            for pairs in combinations_with_replacement(range(e + 1), 3)
            if full + sum(pairs) <= e and e + 2 * full + sum(pairs) <= 8
        }
        actual_keys = {(entry["f"], tuple(entry["d"])) for entry in data["patterns"]}
        if actual_keys != expected_keys or len(actual_keys) != len(data["patterns"]):
            raise ValueError(f"Incomplete pattern partition at e={e}")
        expected_vectors = set()
        for profile in data["patterns"]:
            full, pairs = profile["f"], tuple(profile["d"])
            witness = profile["core"]
            if witness is None:
                excluded.append(exclude_profile(e, full, pairs))
                continue
            check_witness(witness, e)
            counts = Counter(tuple(word.count(symbol) for word in witness) for symbol in range(e))
            fillers = e - full - sum(pairs)
            expected_counts = Counter({(1, 1, 1): fillers, (2, 2, 2): full})
            for row, number in enumerate(pairs):
                expected_counts[tuple(1 if j == row else 2 for j in range(3))] = number
            if +counts != +expected_counts:
                raise ValueError(f"Multiplicity mismatch at e={e}")
            accepted_profiles += 1
            lengths = tuple(map(len, witness))
            for delta in product(range(fillers + 1), repeat=3):
                if sum(delta) <= fillers:
                    expected_vectors.add(tuple(sorted(a + b for a, b in zip(lengths, delta))))

        actual_vectors = set()
        for entry in data["vectors"]:
            check_witness(entry["words"], e)
            vector = tuple(entry["lengths"])
            if vector != tuple(map(len, entry["words"])) or vector != tuple(sorted(vector)):
                raise ValueError("Mislabeled length vector")
            actual_vectors.add(vector)
        if actual_vectors != expected_vectors or len(actual_vectors) != len(data["vectors"]):
            raise ValueError(f"Length vectors are incomplete or duplicated at e={e}")
        vectors.extend((e, vector) for vector in sorted(actual_vectors))

    def feasible(q, n):
        for e, lengths in vectors:
            if e <= q:
                degrees = [max(0, (n - length + 1) // 2) for length in lengths]
                if max(degrees) <= q - e and sum(degrees) <= 2 * (q - e):
                    return True
        return False

    for q in range(3, 91):
        threshold = (4 * q + 4) // 3
        if not feasible(q, threshold) or feasible(q, threshold + 1):
            raise ValueError(f"Threshold disagrees with verified profile table at q={q}")
    return {"length_vectors": len(vectors), "feasible_profiles": accepted_profiles,
            "excluded_profiles": excluded, "checked_alphabets": [3, 90]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path,
                        default=Path(__file__).resolve().parents[1] / "issue10" / "cores")
    args = parser.parse_args()
    print(json.dumps(audit(args.tables), indent=2))


if __name__ == "__main__":
    main()
