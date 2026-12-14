import unittest

from distance import XCDistance


class TestDistance(unittest.TestCase):

    def test_init(self):

        # test bad inputs
        self.assertRaises(ValueError, XCDistance, None)
        self.assertRaises(ValueError, XCDistance, "")
        self.assertRaises(ValueError, XCDistance, -1)

        # test coverage of __repr__
        print([XCDistance(5000)])

        pass
