import os
import unittest

# local imports
from tf_season_best import TFSeasonBest
from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW


class TestTFSeasonBest(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.team_id = 19911

        self.tf_season_bests = {}
        self.tf_season_bests[2010] = TFSeasonBest(self.team_id, 2010, False)
        self.tf_season_bests[2011] = TFSeasonBest(self.team_id, 2011)
        self.tf_season_bests[2026] = TFSeasonBest(self.team_id, 2026)

        self.this_dir = os.path.dirname(os.path.abspath(__file__))
        self.input_file_dir = os.path.join(self.this_dir, "input_files/season_bests")

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

    def test_init(self):

        # test invalid inputs
        with self.assertRaises(RuntimeError):
            TFSeasonBest("foo", 2026)
        with self.assertRaises(RuntimeError):
            TFSeasonBest(self.team_id, "foo")
        with self.assertRaises(RuntimeError):
            TFSeasonBest(self.team_id, 999)
        with self.assertRaises(RuntimeError):
            TFSeasonBest(self.team_id, 0)

        for season, season_best in self.tf_season_bests.items():
            self.assertEqual(season_best.team_id, self.team_id)
            self.assertEqual(season_best.season, season)

            if season == 2010:
                self.assertFalse(season_best.is_outdoor)
            else:
                self.assertTrue(season_best.is_outdoor)

            self.assertEqual(
                season_best.json_file_name,
                "tf_season_bests_{}_{}.json".format(self.team_id, season),
            )

    def test_fetch(self):

        # test bad inputs
        self.assertRaises(TypeError, self.tf_season_bests[2026].fetch_data, None)
        self.assertRaises(TypeError, self.tf_season_bests[2026].fetch_data, "")
        self.assertRaises(TypeError, self.tf_season_bests[2026].fetch_data, 1234)

        for season, tf_season_best in self.tf_season_bests.items():
            tf_season_best.fetch_data(self.http_session)

            unique_events = tf_season_best.get_unique_events()

            if tf_season_best.is_outdoor:
                self.assertTrue("100 Meters" in unique_events)
            else:
                self.assertTrue("55 Meter" in unique_events)

    def test_get_athletes(self):
        athletes_2010 = self.tf_season_bests[2010].get_athletes()
        self.assertEqual(len(athletes_2010), 84)

    def test_load_from_file(self):
        season = 2011
        tf_season_best_from_file = TFSeasonBest(self.team_id, season)

        # test bad inputs
        self.assertRaises(TypeError, tf_season_best_from_file.load_from_file, None)
        self.assertRaises(TypeError, tf_season_best_from_file.load_from_file, 1234)
        self.assertRaises(
            RuntimeError, tf_season_best_from_file.load_from_file, "foobar.json"
        )

        # test good inputs
        tf_season_best_from_file.load_from_file(
            os.path.join(
                self.input_file_dir,
                "tf_season_bests_{}_{}.json".format(self.team_id, season),
            )
        )

    def test_output(self):
        temp_dir = os.path.join(self.this_dir, "test-outputs/tf-season-bests")

        # test outputting to JSON
        self.tf_season_bests[2026].output_to_file(temp_dir)

        expected_file = os.path.join(
            temp_dir,
            "tf_season_bests_{}_2026.json".format(
                self.team_id,
            ),
        )

        # ensure the file was created
        self.assertTrue(os.path.exists(expected_file))

        self.assertRaises(
            RuntimeError,
            self.tf_season_bests[2026].output_to_file,
            temp_dir,
            "bad_file_type",
        )
