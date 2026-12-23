"""Run with: python3 -m unittest -v"""
import itertools
import unittest

from dp import coin_change, fibonacci, knapsack, lcs


class DPTests(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual([fibonacci(n) for n in range(8)], [0, 1, 1, 2, 3, 5, 8, 13])
        self.assertEqual(fibonacci(50), 12586269025)
        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_coin_change(self):
        self.assertEqual(coin_change([1, 5, 10, 25], 63), 6)   # 25+25+10+1+1+1
        self.assertEqual(coin_change([1, 3, 4], 6), 2)         # 3+3, greedy would use 3 coins
        self.assertEqual(coin_change([5], 3), -1)
        self.assertEqual(coin_change([2], 0), 0)

    def test_knapsack(self):
        self.assertEqual(knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7), 9)
        self.assertEqual(knapsack([5], [10], 4), 0)
        self.assertEqual(knapsack([], [], 10), 0)
        with self.assertRaises(ValueError):
            knapsack([1], [1, 2], 5)

    def test_knapsack_against_brute_force(self):
        weights, values, cap = [2, 3, 4, 5, 9], [3, 4, 8, 8, 10], 10
        best = 0
        for mask in itertools.product([0, 1], repeat=len(weights)):
            if sum(w for w, m in zip(weights, mask) if m) <= cap:
                best = max(best, sum(v for v, m in zip(values, mask) if m))
        self.assertEqual(knapsack(weights, values, cap), best)

    def test_lcs(self):
        self.assertEqual(len(lcs("ABCBDAB", "BDCABA")), 4)
        self.assertEqual(lcs("abc", "abc"), "abc")
        self.assertEqual(lcs("abc", "xyz"), "")
        self.assertEqual(lcs("", "abc"), "")

    def test_lcs_result_is_a_subsequence_of_both_inputs(self):
        def is_subseq(s, t):
            it = iter(t)
            return all(ch in it for ch in s)
        a, b = "AGGTAB", "GXTXAYB"
        result = lcs(a, b)
        self.assertEqual(result, "GTAB")
        self.assertTrue(is_subseq(result, a) and is_subseq(result, b))


if __name__ == "__main__":
    unittest.main()
