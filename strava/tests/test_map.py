import json
import os
import unittest

# local imports
from activity import Activity


class TestWeeklySummary(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        this_file = os.path.abspath(__file__)
        self.this_dir = os.path.dirname(this_file)
        self.input_data_dir = os.path.join(self.this_dir, "input_files")

        self.filepath1 = os.path.join(
            self.input_data_dir, "18768055104_20260603_061527.json"
        )

        self.filepath2 = os.path.join(
            self.input_data_dir, "20806746675_20261031_100313.json"
        )

        # running activity
        with open(self.filepath1, "r") as infile:
            json_data = json.load(infile)
            self.activity1 = Activity(json_data)

        # hike (walking activity)
        with open(self.filepath2, "r") as infile:
            json_data = json.load(infile)
            self.activity2 = Activity(json_data)

    def test_get_decoded_polyline(self):
        map1 = self.activity1.map.get_decoded_polyline()
        self.assertEqual(len(map1), 341)
        self.assertEqual(map1[0], (39.24292, -76.78762))
        self.assertEqual(map1[100], (39.24827, -76.80445))

        map2 = self.activity2.map.get_decoded_polyline()
        self.assertEqual(len(map2), 512)
        self.assertEqual(map2[0], (38.90245, -78.91775))
        self.assertEqual(map2[200], (38.90323, -78.90512))
