import random
import unittest

from dp import make_change_dp
from greedy import make_change_greedy

COINS = [25, 50, 100, 500, 1000, 2000]
BOTH = (make_change_greedy, make_change_dp)


class TestEngines(unittest.TestCase):
    def test_zero(self):
        for f in BOTH:
            self.assertEqual(f(COINS, 0), ([], 0, True))

    def test_impossible(self):
        for f in BOTH:
            self.assertEqual(f(COINS, 15), ([], -1, False))

    def test_counterexample(self):
        self.assertEqual(make_change_greedy([10, 30, 40], 60)[1], 3)
        used, n, ok = make_change_dp([10, 30, 40], 60)
        self.assertEqual((sorted(used), n, ok), ([30, 30], 2, True))

    def test_default_agree(self):
        for a in range(0, 3000, 25):
            self.assertEqual(make_change_greedy(COINS, a)[1], make_change_dp(COINS, a)[1])

    def test_invalid_amount(self):
        for f in BOTH:
            for bad in (-1, 5.0):
                with self.assertRaises(ValueError):
                    f(COINS, bad)

    def test_invalid_coins(self):
        for f in BOTH:
            for bad in ([], [0], [-5], [25, -5], [25.0]):
                with self.assertRaises(ValueError):
                    f(bad, 100)

    def test_coin_larger_than_amount(self):
        for f in BOTH:
            self.assertEqual(f([10], 5), ([], -1, False))

    def test_duplicate_coins(self):
        for f in BOTH:
            self.assertEqual(f([5, 5, 10], 15)[1], 2)

    def test_single_denomination(self):
        for f in BOTH:
            self.assertEqual(f([7], 21)[1], 3)
            self.assertEqual(f([7], 20), ([], -1, False))

    def test_sum_invariant(self):
        rng = random.Random(0)
        for _ in range(200):
            coins = rng.sample(range(1, 101), rng.randint(1, 6))
            amount = rng.randint(0, 500)
            for f in BOTH:
                used, n, ok = f(coins, amount)
                if ok:
                    self.assertEqual(sum(used), amount)
                    self.assertTrue(set(used) <= set(coins))
                    self.assertEqual(n, len(used))
                else:
                    self.assertEqual((used, n), ([], -1))

    def test_greedy_never_beats_dp(self):
        rng = random.Random(1)
        for _ in range(200):
            coins = rng.sample(range(1, 101), rng.randint(1, 6))
            amount = rng.randint(0, 500)
            g = make_change_greedy(coins, amount)
            d = make_change_dp(coins, amount)
            if g[2]:
                self.assertTrue(d[2])
                self.assertGreaterEqual(g[1], d[1])


if __name__ == "__main__":
    unittest.main()
