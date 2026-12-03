class Font:
    """
    Defines ANSI font codes
    """

    Bold = "1"
    Italic = "3"
    Underline = "4"
    Blinking = "5"
    Strikethrough = "9"
    DoubleUnderline = "21"

    Gray = "30"
    Red = "31"
    Green = "32"
    Yellow = "33"
    Blue = "34"
    Purple = "35"
    Cyan = "36"
    White = "37"

    HighlightedGray = "40"
    HighlightedRed = "41"
    HighlightedGreen = "42"
    HighlightedYellow = "43"
    HighlightedBlue = "44"
    HighlightedPurple = "45"
    HighlightedCyan = "46"
    HighlightedWhite = "47"

    BoldGray = ";".join([Bold, Gray])
    BoldRed = ";".join([Bold, Red])
    BoldGreen = ";".join([Bold, Green])
    BoldYellow = ";".join([Bold, Yellow])
    BoldBlue = ";".join([Bold, Blue])
    BoldCyan = ";".join([Bold, Cyan])
    BoldPurple = ";".join([Bold, Purple])
    BoldWhite = ";".join([Bold, White])


def font_format(msg, font=None):
    """
    Formats given text using ANSI font codes

    :param msg: message to print
    :type msg: string
    :param font: ANSI font codes in which to print
    :type font: Font or list of Font
    """
    if type(font) == list:
        font = ";".join(font)

    if font:
        msg = "\033[{}m{}\033[0m".format(font, msg)

    return msg


def printc(msg, font=None):
    """
    Formats given text using ANSI font codes

    :param msg: message to print
    :type msg: string
    :param font: ANSI font codes in which to print
    :type font: Font or list of Font
    """
    print(font_format(msg, font))
