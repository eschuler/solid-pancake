import unittest

# local imports
from distance import XCDistance
from xc_season_best import XCSeasonBest


class TestXCSeasonBest(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.team_id = 19911

        self.xc_season_bests = {}
        for season in [2010, 2017, 2020, 2024, 2026]:
            self.xc_season_bests[season] = XCSeasonBest(self.team_id, season)

        self.expected_distances = {
            2010: [XCDistance.ThreeMile, XCDistance.FiveK],
            2017: [
                XCDistance.OneAndHalfMile,
                XCDistance.ThreeK,
                XCDistance.TwoMile,
                XCDistance.ThreeMile,
                XCDistance.FiveK,
                XCDistance.ThreePointThreeMile,
            ],
            2020: [
                XCDistance.SixteenHundred,
                XCDistance.TwoMile,
                XCDistance.ThreeMile,
                XCDistance.FiveK,
            ],
            2024: [
                XCDistance.TwoMile,
                XCDistance.TwoAndHalfMile,
                XCDistance.ThreeMile,
                XCDistance.FiveK,
            ],
            2026: [XCDistance.TwoMile, XCDistance.ThreeMile, XCDistance.FiveK],
        }

    def test_init(self):

        # test invalid inputs
        with self.assertRaises(RuntimeError):
            XCSeasonBest("foo", 2026)
        with self.assertRaises(RuntimeError):
            XCSeasonBest(self.team_id, "foo")
        with self.assertRaises(RuntimeError):
            XCSeasonBest(self.team_id, 999)
        with self.assertRaises(RuntimeError):
            XCSeasonBest(self.team_id, 0)

    def test_fetch(self):

        for season, xc_season_best in self.xc_season_bests.items():
            xc_season_best.fetch_data()

            unique_dist = xc_season_best.get_unique_distances()
            self.assertEqual(unique_dist, self.expected_distances[season])

    def test_get_athletes(self):
        athletes_2010 = self.xc_season_bests[2010].get_athletes()
        self.assertEqual(athletes_2010[0].full_name, "Eric Schuler")
