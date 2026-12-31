import json
import os
import unittest

from datetime import datetime, timezone
from numpy import nan

# local imports
from activity import Activity, WorkoutType, workout_type_int_to_enum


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

    def test_init(self):
        self.assertEqual(self.activity1.id, 18768055104)
        self.assertEqual(self.activity1.device_name, "Garmin Forerunner 35")
        self.assertEqual(self.activity1.distance, 5.53)
        self.assertEqual(self.activity1.elev_gain_total, 434.06)
        self.assertEqual(self.activity1.elev_min, 384.51)
        self.assertEqual(self.activity1.elev_max, 536.09)
        self.assertEqual(self.activity1.end_point, [39.24, -76.79])
        self.assertEqual(self.activity1.moving_time, 2345)
        self.assertEqual(self.activity1.speed_max, 10.92)
        self.assertEqual(self.activity1.sport_type, "Run")
        self.assertEqual(
            self.activity1.start_datetime,
            datetime(2026, 6, 3, 10, 15, 27, tzinfo=timezone.utc),
        )
        self.assertEqual(self.activity1.start_point, [39.24, -76.79])

        self.assertEqual(self.activity1.map.id, "a18768055104")
        self.assertEqual(self.activity1.map.polyline, None)
        self.assertTrue(self.activity1.map.summary_polyline.startswith("gsonFrqt"))

        self.assertEqual(self.activity2.id, 20806746675)
        self.assertEqual(self.activity2.device_name, "Garmin Forerunner 35")
        self.assertEqual(self.activity2.distance, 3.84)
        self.assertEqual(self.activity2.elev_gain_total, 939.63)
        self.assertEqual(self.activity2.elev_min, 1958.66)
        self.assertEqual(self.activity2.elev_max, 2907.48)
        self.assertEqual(self.activity2.end_point, [38.9, -78.92])
        self.assertEqual(self.activity2.moving_time, 7255)
        self.assertEqual(self.activity2.speed_max, 19.06)
        self.assertEqual(self.activity2.sport_type, "Walk")
        self.assertEqual(
            self.activity2.start_datetime,
            datetime(2026, 10, 31, 14, 3, 13, tzinfo=timezone.utc),
        )
        self.assertEqual(self.activity2.start_point, [38.9, -78.92])

        self.assertEqual(self.activity2.map.id, "a20806746675")
        self.assertEqual(self.activity2.map.polyline, None)
        self.assertTrue(self.activity2.map.summary_polyline.startswith("icmlF|rt"))

    def test_workout_type(self):

        # test bad inputs
        self.assertRaises(ValueError, WorkoutType, -1)
        self.assertRaises(ValueError, WorkoutType, 20)

        # test __str__
        print(WorkoutType(1))

        # test __repr__
        wt_array = [wt for wt in WorkoutType]
        print(wt_array)

    def test_workout_type_int_to_enum(self):

        # test bad inputs
        self.assertRaises(TypeError, workout_type_int_to_enum, None)
        self.assertRaises(TypeError, workout_type_int_to_enum, "")

        # test good inputs
        self.assertEqual(workout_type_int_to_enum(nan), "")
        self.assertEqual(workout_type_int_to_enum(0), "")
        self.assertEqual(workout_type_int_to_enum(1), "Race")
        self.assertEqual(workout_type_int_to_enum(2), "Long Run")
        self.assertEqual(workout_type_int_to_enum(3), "Workout")

