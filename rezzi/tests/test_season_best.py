import unittest

# local imports
from season_best import SeasonBest


class TestSeasonBest(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.rezzi_id = 19911

    def test_abstractness(self):
        self.assertRaises(TypeError, SeasonBest, self.rezzi_id, 2026)
