import unittest
import numpy as np
from optimise import solve, exact, profit


class ProductionTests(unittest.TestCase):
    def test_optimum(self):
        np.testing.assert_allclose(solve(8), [4.5,3.5], atol=1e-7)
        self.assertAlmostEqual(profit(*solve(8)),56.5)

    def test_capacity_sweep(self):
        for c in [0,.5,1,1.5,*range(2,15)]:
            with self.subTest(capacity=c):
                z = solve(c)
                self.assertTrue(min(z)>=0 and sum(z)<=c+1e-8)
                np.testing.assert_allclose(z,exact(c),atol=1e-6,rtol=0)

    def test_surplus(self):
        np.testing.assert_allclose(solve(14),[6,5],atol=1e-7)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            solve(-1)
