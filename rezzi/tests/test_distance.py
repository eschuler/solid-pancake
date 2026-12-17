import unittest

from distance import TFDistance, XCDistance


class TestDistance(unittest.TestCase):

    def test_init(self):

        # test bad inputs
        self.assertRaises(ValueError, XCDistance, None)
        self.assertRaises(ValueError, XCDistance, "")
        self.assertRaises(ValueError, XCDistance, -1)

        # test coverage of __repr__
        print([d for d in XCDistance])
        print([d for d in TFDistance])

        pass
