from enum import Enum


class XCDistance(Enum):
    """
    Represents a XC race distance
    """

    FifteenHundred = 1500
    OneMile = 1609
    TwoK = 2000
    TwentyEightNinety = 2890
    ThreeK = 3000
    TwoMile = 3218
    FourK = 4000
    TwoAndHalfMile = 4023
    ThreeMile = 4828
    FiveK = 5000

    def __str__(self):  # pragma: no cover
        """
        To string function

        :return: string representation of this distance
        :rtype: string
        """
        if self == XCDistance.FifteenHundred:
            return "1500m"
        if self == XCDistance.OneMile:
            return "1M"
        if self == XCDistance.TwoK:
            return "2K"
        if self == XCDistance.TwentyEightNinety:
            return "2890m"
        if self == XCDistance.ThreeK:
            return "3K"
        if self == XCDistance.TwoMile:
            return "2M"
        if self == XCDistance.FourK:
            return "4K"
        if self == XCDistance.TwoAndHalfMile:
            return "2.5M"
        if self == XCDistance.ThreeMile:
            return "3M"
        if self == XCDistance.FiveK:
            return "5K"

        raise RuntimeError("Unhandled XC distance in __str__: {}".format(self.value))


class TFDistance(Enum):
    """
    Represents a TF race distance
    """

    OneHundredMeters = 1
    TwoHundredMeters = 2
    FourHundredMeters = 3
    EightHundredMeters = 4
    FifteenHundredMeters = 5
    ThreeK = 6
    FourByFourRelay = 8
    HighJump = 9
    ShotPut = 12
    LongJump = 17
    FourByEightRelay = 39
    DistanceMedleyRelay = 40
    SixteenHundredMeters = 52
    OneMile = 58
    ThirtyTwoHundredMeters = 60
    FiveK = 79
    SprintMedleyRelay1600 = 90
    FourBy1600M = 95
    FiveHundredMeters = 120

    def __str__(self):  # pragma: no cover
        """
        To string function

        :return: string representation of this distance
        :rtype: string
        """
        if self == TFDistance.OneHundredMeters:
            return "100m"
        if self == TFDistance.TwoHundredMeters:
            return "200m"
        if self == TFDistance.FourHundredMeters:
            return "400m"
        if self == TFDistance.EightHundredMeters:
            return "800m"
        if self == TFDistance.FifteenHundredMeters:
            return "1500m"
        if self == TFDistance.ThreeK:
            return "3000m"
        if self == TFDistance.FourByFourRelay:
            return "4x400m"
        if self == TFDistance.HighJump:
            return "HJ"
        if self == TFDistance.ShotPut:
            return "SP"
        if self == TFDistance.LongJump:
            return "LJ"
        if self == TFDistance.FourByEightRelay:
            return "4x800m"
        if self == TFDistance.DistanceMedleyRelay:
            return "DMR"
        if self == TFDistance.SixteenHundredMeters:
            return "1600m"
        if self == TFDistance.OneMile:
            return "1M"
        if self == TFDistance.ThirtyTwoHundredMeters:
            return "3200m"
        if self == TFDistance.FiveK:
            return "5000m"
        if self == TFDistance.SprintMedleyRelay1600:
            return "SMR 1600m 2-2-4-8"
        if self == TFDistance.FourBy1600M:
            return "4x1600m"
        if self == TFDistance.FiveHundredMeters:
            return "500m"

        raise RuntimeError("Unhandled TF distance in __str__: {}".format(self.value))
