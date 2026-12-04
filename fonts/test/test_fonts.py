import os
import sys
import unittest

this_script = os.path.abspath(__file__)
this_dir = os.path.dirname(this_script)
upper_dir = os.path.dirname(this_dir)
sys.path.append(upper_dir)

from fonts import Font, font_format, printc


class TestFonts(unittest.TestCase):

    def test_init(self):
        """ """
        print()
        printc("Plain")
        printc("Bold", Font.Bold)
        printc("Italic", Font.Italic)
        printc("Underline", Font.Underline)
        printc("Blinking", Font.Blinking)
        printc("Strikethrough", Font.Strikethrough)
        printc("DoubleUnderline", Font.DoubleUnderline)
        printc("Gray", Font.Gray)
        printc("Red", Font.Red)
        printc("Green", Font.Green)
        printc("Yello", Font.Yellow)
        printc("Blue", Font.Blue)
        printc("Purple", Font.Purple)
        printc("Cyan", Font.Cyan)
        printc("White", Font.White)
        printc("HL Gray", Font.HighlightedGray)
        printc("HL Red", Font.HighlightedRed)
        printc("HL Green", Font.HighlightedGreen)
        printc("HL Yellow", Font.HighlightedYellow)
        printc("HL Blue", Font.HighlightedBlue)
        printc("HL Purple", Font.HighlightedPurple)
        printc("HL Cyan", Font.HighlightedCyan)
        printc("HL White", Font.HighlightedWhite)
        printc("Bold Gray", Font.BoldGray)
        printc("Bold Red", Font.BoldRed)
        printc("Bold Green", Font.BoldGreen)
        printc("Bold Yellow", Font.BoldYellow)
        printc("Bold Blue", Font.BoldBlue)
        printc("Bold Purple", Font.BoldPurple)
        printc("Bold Cyan", Font.BoldCyan)
        printc("Bold White", Font.BoldWhite)

        # test with an array
        printc("Bold Underline Red", [Font.Bold, Font.Underline, Font.Red])

    def test_invalid(self):
        self.assertIsNone(font_format(None))
        font_format(None, None)
        font_format(None, 123)

        font_format("hello", 123)
        font_format("hello", {"bad": 123})
