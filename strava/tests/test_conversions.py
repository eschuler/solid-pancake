import unittest

# local imports
from conversions import meters_to_miles, seconds_to_time_string


class TestConversions(unittest.TestCase):

    @classmethod
    def setUpClass(self):
        pass

    def test_meters_to_miles(self):

        # test bad inputs
        self.assertRaises(TypeError, meters_to_miles, None)
        self.assertRaises(TypeError, meters_to_miles, "")

        # test good inputs
        self.assertEqual(meters_to_miles(0), 0)
        self.assertEqual(meters_to_miles(1600), 0.99)
        self.assertEqual(meters_to_miles(3200), 1.99)

    def test_seconds_to_time_string(self):

        # test bad inputs
        self.assertRaises(TypeError, seconds_to_time_string, None)
        self.assertRaises(TypeError, seconds_to_time_string, "")
        self.assertRaises(TypeError, seconds_to_time_string, -1)

        # test good inputs
        self.assertEqual(seconds_to_time_string(0), "00:00")
        self.assertEqual(seconds_to_time_string(1), "00:01")
        self.assertEqual(seconds_to_time_string(59), "00:59")
        self.assertEqual(seconds_to_time_string(60), "01:00")
        self.assertEqual(seconds_to_time_string(119), "01:59")
        self.assertEqual(seconds_to_time_string(120), "02:00")
        self.assertEqual(seconds_to_time_string(599), "09:59")
        self.assertEqual(seconds_to_time_string(600), "10:00")
        self.assertEqual(seconds_to_time_string(3599), "59:59")
        self.assertEqual(seconds_to_time_string(3600), "1:00:00")
        self.assertEqual(seconds_to_time_string(7200), "2:00:00")
        self.assertEqual(seconds_to_time_string(35999), "9:59:59")
        self.assertEqual(seconds_to_time_string(36000), "10:00:00")
