import json
import os
import unittest

from datetime import datetime, timezone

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

        with open(self.filepath1, "r") as infile:
            json_data = json.load(infile)
            self.activity1 = Activity(json_data)

        with open(self.filepath2, "r") as infile:
            json_data = json.load(infile)
            self.activity2 = Activity(json_data)

    def test_init(self):
        self.assertEqual(self.activity1.distance, 5.53)
        self.assertEqual(self.activity1.moving_time, 2345)
        self.assertEqual(self.activity1.sport_type, "Run")
        self.assertEqual(
            self.activity1.start_datetime,
            datetime(2026, 6, 3, 10, 15, 27, tzinfo=timezone.utc),
        )

        self.assertEqual(self.activity2.distance, 3.84)
        self.assertEqual(self.activity2.moving_time, 7255)
        self.assertEqual(self.activity2.sport_type, "Walk")
        self.assertEqual(
            self.activity2.start_datetime,
            datetime(2026, 10, 31, 14, 3, 13, tzinfo=timezone.utc),
        )
