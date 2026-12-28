import unittest
from sensitivity import BASE, response, changes, analytic, numerical


class TestSensitivity(unittest.TestCase):
    def test_indices(self):
        for params in (BASE, dict(mass=2, damping=1, stiffness=3)):
            for key, expected in analytic(**params).items():
                for a,b in zip(expected,numerical(params,key)):
                    self.assertAlmostEqual(a,b,places=8)

    def test_scaling(self):
        self.assertEqual(response(**BASE),response(**{k:2*v for k,v in BASE.items()}))

    def test_half_life(self):
        self.assertEqual(changes(BASE,"stiffness",.1)[1],0)
        self.assertAlmostEqual(changes(BASE,"damping",.1)[1],-1/11)

    def test_invalid_inputs(self):
        for c in (-1,0,4,5):
            with self.assertRaises(ValueError):
                response(1,c,4)
