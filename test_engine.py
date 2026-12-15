import unittest

from dp import make_change_dp
from greedy import make_change_greedy

COINS = [25, 50, 100, 500, 1000, 2000]


class TestEngines(unittest.TestCase):
    def test_zero(self):
        for f in (make_change_greedy, make_change_dp):
            self.assertEqual(f(COINS, 0), ([], 0, True))

    def test_impossible(self):
        for f in (make_change_greedy, make_change_dp):
            self.assertEqual(f(COINS, 15), ([], -1, False))

    def test_counterexample(self):
        self.assertEqual(make_change_greedy([10, 30, 40], 60)[1], 3)
        used, n, ok = make_change_dp([10, 30, 40], 60)
        self.assertEqual((sorted(used), n, ok), ([30, 30], 2, True))

    def test_default_agree(self):
        for a in range(0, 3000, 25):
            self.assertEqual(make_change_greedy(COINS, a)[1], make_change_dp(COINS, a)[1])


if __name__ == "__main__":
    unittest.main()
