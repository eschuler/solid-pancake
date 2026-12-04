import os
import shutil
import sys
import unittest

this_script = os.path.abspath(__file__)
this_dir = os.path.dirname(this_script)
upper_dir = os.path.dirname(this_dir)
sys.path.append(upper_dir)

from athlete import Athlete
from result import ResultType


class TestAthlete(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.a1_id = 746445
        self.ath1 = Athlete(746445)

        self.invalid_ath = Athlete(2)

    def test_init(self):
        self.assertEqual(self.ath1.id, self.a1_id)

        # test bad inputs to constructor
        with self.assertRaises(RuntimeError):
            Athlete(None)

        with self.assertRaises(RuntimeError):
            Athlete("foo")

    def test_fetch(self):
        self.ath1.fetch_data(ResultType.XC_RESULT)
        self.ath1.fetch_data(ResultType.TF_RESULT)

        self.assertEqual(self.ath1.first_name, "Eric")
        self.assertEqual(self.ath1.last_name, "Schuler")
        self.assertEqual(self.ath1.full_name, "Eric Schuler")

        self.invalid_ath.fetch_data(ResultType.XC_RESULT)
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")
        # self.assertEqual(self.a1., "")

    def test_output(self):

        temp_dir = os.path.join(this_dir, "temp-outputs")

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

        shutil.rmtree(temp_dir)
