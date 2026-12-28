import math
import unittest
from rk4 import solve


class TestSolver(unittest.TestCase):
    def test_grid(self):
        points = solve(lambda t, y: 0, 2, 4, 3, 10)
        self.assertEqual(len(points), 11)
        self.assertEqual(points[0], (2, 4))
        self.assertEqual(points[-1], (3, 4))

    def test_time_dependent(self):
        # y' = t + y with y(0) = 0 has solution exp(t) - t - 1
        value = solve(lambda t, y: t+y, 0, 0, 1, 100)[-1][1]
        self.assertAlmostEqual(value, math.e-2, places=8)

    def test_order(self):
        def error(n):
            value = solve(lambda t, y: -y, 0, 1, 1, n)[-1][1]
            return abs(value - math.exp(-1))
        self.assertAlmostEqual(math.log2(error(40)/error(80)), 4, delta=0.05)

    def test_invalid_steps(self):
        for n in (0, -2, 1.5, True):
            with self.assertRaises(ValueError):
                solve(lambda t, y: y, 0, 1, 1, n)
