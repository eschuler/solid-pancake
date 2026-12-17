import os
import unittest

# local imports
from athlete import Athlete
from distance import XCDistance
from result import ResultType
from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW


class TestAthlete(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.a1_id = 746445
        self.ath1 = Athlete(746445)

        self.invalid_ath = Athlete(2)

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

    def test_init(self):
        self.assertEqual(self.ath1.id, self.a1_id)

        # test bad inputs to constructor
        with self.assertRaises(RuntimeError):
            Athlete(None)

        with self.assertRaises(RuntimeError):
            Athlete("foo")

    def test_fetch(self):
        self.ath1.fetch_data(self.http_session, ResultType.XC_RESULT)
        self.ath1.fetch_data(self.http_session, ResultType.TF_RESULT)

        self.assertEqual(self.ath1.first_name, "Eric")
        self.assertEqual(self.ath1.last_name, "Schuler")
        self.assertEqual(self.ath1.full_name, "Eric Schuler")

        self.invalid_ath.fetch_data(self.http_session, ResultType.XC_RESULT)
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")

    def test_get_xc_pr(self):
        expected_prs = {
            XCDistance.ThreeMile: "17:14",
            XCDistance.FiveK: "16:06.38",
        }

        for dist in XCDistance:
            if dist in expected_prs:
                self.assertEqual(self.ath1.get_xc_pr(dist), expected_prs[dist])
            else:
                self.assertEqual(self.ath1.get_xc_pr(dist), "")

        self.assertEqual(self.ath1.get_all_xc_prs(), expected_prs)

    def test_output(self):

        this_dir = os.path.dirname(os.path.abspath(__file__))
        temp_dir = os.path.join(this_dir, "temp-outputs/athletes")

        # test outputting to CSV
        expected_file = os.path.join(
            temp_dir,
            "{}_{}.csv".format(
                self.ath1.last_name.lower(), self.ath1.first_name.lower()
            ),
        )

        # test invalid input to function
        with self.assertRaises(RuntimeError):
            self.ath1.output_to_file(temp_dir, "badext")

        self.ath1.output_to_file(temp_dir, "csv")
        self.assertTrue(os.path.exists(expected_file))

        # test outputting to JSON
        self.ath1.output_to_file(temp_dir, "json")

        for result_type in ResultType:
            expected_file = os.path.join(
                temp_dir,
                "{}_{}_{}.json".format(
                    self.ath1.last_name.lower(),
                    self.ath1.first_name.lower(),
                    result_type.get_short_name(),
                ),
            )

            # ensure the file was created
            self.assertTrue(os.path.exists(expected_file))
