import itertools
import random
import unittest

from verify_deletion_optima import (
    CODES,
    deletion_ball_mask,
    has_clique,
    verify_witness,
)
from submitted_verifier_reference import deletion_balls as submitted_deletion_balls


def brute_has_clique(adjacency, target):
    n = len(adjacency)
    for subset in itertools.combinations(range(n), target):
        if all((adjacency[i] >> j) & 1 for i, j in itertools.combinations(subset, 2)):
            return True
    return target == 0


class IndependentVerifierTests(unittest.TestCase):
    def test_single_word_deletion_ball(self):
        # 1011 has length-2 subsequences 10, 11, 01.
        mask = deletion_ball_mask(int("1011", 2), 4, 2)
        expected = sum(1 << int(x, 2) for x in {"10", "11", "01"})
        self.assertEqual(mask, expected)

    def test_all_five_witnesses(self):
        expected = {(12, 3): 12, (12, 4): 6, (13, 4): 7, (14, 5): 6, (15, 5): 7}
        for params, words in CODES.items():
            n, t = params
            self.assertEqual(len(verify_witness(words, n, t)["witness_sha256"]), 64)
            self.assertEqual(len(words), expected[params])

    def test_clique_solver_matches_bruteforce_on_small_graphs(self):
        rng = random.Random(20261203)
        for n in range(1, 11):
            for _ in range(12):
                adjacency = [0] * n
                for i in range(n):
                    for j in range(i):
                        if rng.randrange(2):
                            adjacency[i] |= 1 << j
                            adjacency[j] |= 1 << i
                for target in range(1, min(5, n) + 1):
                    got, _ = has_clique(adjacency, target)
                    self.assertEqual(got, brute_has_clique(adjacency, target))

    def test_submitted_recurrence_matches_direct_combinations(self):
        for n in range(1, 9):
            for kept in range(1, n + 1):
                submitted = submitted_deletion_balls(n, kept)
                direct = [deletion_ball_mask(word, n, kept) for word in range(1 << n)]
                self.assertEqual(len(submitted), len(direct))
                self.assertEqual(submitted, direct)

    def test_constant_output_exclusion_logic(self):
        n, t = 12, 3
        kept = n - t
        zeros = "0" * n
        ones = "1" * n
        self.assertEqual(len(set(zeros[:kept])), 1)
        self.assertEqual(len(set(ones[:kept])), 1)
        # Since n > 2t, no length-n binary word can contain both 0^k and 1^k.
        self.assertGreater(2 * kept, n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
