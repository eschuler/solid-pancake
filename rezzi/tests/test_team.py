import os
import shutil
import sys
import unittest

this_script = os.path.abspath(__file__)
this_dir = os.path.dirname(this_script)
upper_dir = os.path.dirname(this_dir)
sys.path.append(upper_dir)

from result import ResultType
from team import Team


class TestTeam(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        self.rezzi_id = 19911
        self.team1 = Team(self.rezzi_id)

        self.invalid_team = Team(999999)

    def test_init(self):
        self.assertEqual(self.team1.id, self.rezzi_id)

        # test bad inputs to constructor
        with self.assertRaises(RuntimeError):
            Team(None)

        with self.assertRaises(RuntimeError):
            Team("foo")

    def test_fetch(self):
        self.team1.fetch_data(ResultType.XC_RESULT)
        self.team1.fetch_data(ResultType.TF_RESULT)

        self.assertEqual(self.team1.name, "Reservoir")
        self.assertEqual(self.team1.mascot, "Gators")
        self.assertEqual(self.team1.address, "11550 Scaggsville Rd")
        self.assertEqual(self.team1.city, "Fulton")
        self.assertEqual(self.team1.state, "MD")
        self.assertEqual(self.team1.zip_code, "20759")
        self.assertEqual(self.team1.colors, ["#14275A", "#F99822"])

        self.invalid_team.fetch_data(ResultType.XC_RESULT)
