import os
import unittest

# local imports
from distance import XCDistance
from xc_season_best import XCSeasonBest
from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW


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

        self.this_dir = os.path.dirname(os.path.abspath(__file__))
        self.input_file_dir = os.path.join(self.this_dir, "input_files/season_bests")

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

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

        for season, season_best in self.xc_season_bests.items():
            self.assertEqual(season_best.team_id, self.team_id)
            self.assertEqual(season_best.season, season)
            self.assertEqual(
                season_best.json_file_name,
                "xc_season_bests_{}_{}.json".format(self.team_id, season),
            )

    def test_fetch(self):

        # test bad inputs
        self.assertRaises(TypeError, self.xc_season_bests[2026].fetch_data, None)
        self.assertRaises(TypeError, self.xc_season_bests[2026].fetch_data, "")
        self.assertRaises(TypeError, self.xc_season_bests[2026].fetch_data, 1234)

        for season, xc_season_best in self.xc_season_bests.items():
            xc_season_best.fetch_data(self.http_session)

            unique_dist = xc_season_best.get_unique_distances()
            self.assertEqual(unique_dist, self.expected_distances[season])

    def test_get_athletes(self):
        athletes_2010 = self.xc_season_bests[2010].get_athletes()
        self.assertEqual(athletes_2010[0].full_name, "Eric Schuler")

    def test_load_from_file(self):
        season = 2026
        xc_season_best_from_file = XCSeasonBest(self.team_id, season)

        # test bad inputs
        self.assertRaises(TypeError, xc_season_best_from_file.load_from_file, None)
        self.assertRaises(TypeError, xc_season_best_from_file.load_from_file, 1234)
        self.assertRaises(
            RuntimeError, xc_season_best_from_file.load_from_file, "foobar.json"
        )

        # test good inputs
        xc_season_best_from_file.load_from_file(
            os.path.join(
                self.input_file_dir,
                "xc_season_bests_{}_{}.json".format(self.team_id, season),
            )
        )

    def test_output(self):
        temp_dir = os.path.join(self.this_dir, "test-outputs/xc-season-bests")

        # test outputting to JSON
        self.xc_season_bests[2026].output_to_file(temp_dir)

        expected_file = os.path.join(
            temp_dir,
            "xc_season_bests_{}_2026.json".format(
                self.team_id,
            ),
        )

        # ensure the file was created
        self.assertTrue(os.path.exists(expected_file))

        self.assertRaises(
            RuntimeError,
            self.xc_season_bests[2026].output_to_file,
            temp_dir,
            "bad_file_type",
        )
