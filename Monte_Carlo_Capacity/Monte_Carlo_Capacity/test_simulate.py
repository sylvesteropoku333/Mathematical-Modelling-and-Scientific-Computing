import unittest
import numpy as np
from simulate import profit, sample, summary, EXACT


class TestModel(unittest.TestCase):
    def test_stage9(self):
        c = np.linspace(4,12,101)
        x = np.minimum(6,(c+1)/2)
        y = np.minimum(5,(c-1)/2)
        np.testing.assert_allclose(profit(c),12*x+10*y-x*x-y*y)

    def test_boundaries(self):
        np.testing.assert_allclose(profit([7,8,11,12]),[53,56.5,61,61])
        with self.assertRaises(ValueError):
            profit(0)

    def test_midpoint_integral(self):
        c = 4+(np.arange(80000)+.5)/10000
        self.assertAlmostEqual(profit(c).mean(),EXACT,places=8)

    def test_repeatability(self):
        np.testing.assert_array_equal(sample(100),sample(100))

    def test_summary(self):
        n,m,se,lo,hi,low,high = summary(np.array([51.,61.]))
        self.assertEqual((m,se,low,high),(56,5,.5,.5))
        self.assertAlmostEqual(hi-lo,19.59964,places=4)
