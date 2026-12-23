import os
import unittest

# local imports
from weekly_summary import bin_by_week, read_activity_data


class TestWeeklySummary(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        this_file = os.path.abspath(__file__)
        self.this_dir = os.path.dirname(this_file)
        self.input_data_dir = os.path.join(self.this_dir, "input_files")

    def test_weekly_summary(self):
        activity_data = read_activity_data(self.input_data_dir)
        table_data = bin_by_week(activity_data)

        # ['2026-06-01', 28.71, 10.02, '07:03'], ['2026-06-08', 37.97, 10.9, '06:57'], ['2026-06-15', 7.05, 7.05, '07:00']
        self.assertEqual(table_data[1][0], "2026-06-01")
        self.assertEqual(table_data[2][0], "2026-06-08")
        self.assertEqual(table_data[3][0], "2026-06-15")

        self.assertEqual(table_data[1][1], 28.71)
        self.assertEqual(table_data[2][1], 37.98)
        self.assertEqual(table_data[3][1], 7.05)

        self.assertEqual(table_data[1][2], 10.02)
        self.assertEqual(table_data[2][2], 10.9)
        self.assertEqual(table_data[3][2], 7.05)

        self.assertEqual(table_data[1][3], "07:03")
        self.assertEqual(table_data[2][3], "06:57")
        self.assertEqual(table_data[3][3], "07:00")
