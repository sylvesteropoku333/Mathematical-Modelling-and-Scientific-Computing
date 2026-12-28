import unittest
from math import log2
from oscillator import exact, simulate, METHODS, error, rhs


class TestOscillator(unittest.TestCase):
    def test_initial(self):
        self.assertEqual(exact(0), (1, 0))

    def test_exact_satisfies_system(self):
        for t in (0.4, 2, 6):
            h = 1e-5
            for a,b,c in zip(exact(t+h),exact(t-h),rhs(exact(t))):
                self.assertAlmostEqual((a-b)/(2*h), c, places=7)

    def test_orders(self):
        for method,p in zip(METHODS,(1,2,4)):
            with self.subTest(method=method):
                ratio = error(simulate(method,800))/error(simulate(method,1600))
                self.assertAlmostEqual(log2(ratio),p,delta=.06)

    def test_rk4_velocity(self):
        self.assertAlmostEqual(simulate("RK4",400)[-1][1],exact(10)[1],delta=1e-6)
