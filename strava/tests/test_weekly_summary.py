import os
import subprocess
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
        print(table_data)
