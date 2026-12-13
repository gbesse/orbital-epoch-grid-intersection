import unittest
from orbital_epoch_grid_intersection import run
fixture = {'reference': [0, 2, 4], 'candidate': [0, 3, 4]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'shared': 2, 'reference_only': [2], 'candidate_only': [3]})
    def test_boundary(self):
        self.assertEqual(run({'reference': [], 'candidate': [1]}), {'shared': 0, 'reference_only': [], 'candidate_only': [1]})
