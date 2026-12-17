from enum import Enum


class XCDistance(Enum):
    """
    Represents a XC race distance
    """

    FifteenHundred = 1500
    SixteenHundred = 1600
    OneMile = 1609
    TwoK = 2000
    OneAndHalfMile = 2414
    TwentyEightNinety = 2890
    ThreeK = 3000
    TwoMile = 3218
    FourK = 4000
    TwoAndHalfMile = 4023
    ThreeMile = 4828
    FiveK = 5000
    ThreePointThreeMile = 5310

    def __str__(self):
        """
        To string function

        :return: string representation of this distance
        :rtype: string
        """
        lookup_dict = {
            1500: "1500m",
            1600: "1600m",
            1609: "1M",
            2000: "2K",
            2414: "1.5M",
            2890: "2890m",
            3000: "3K",
            3218: "2M",
            4000: "4K",
            4023: "2.5M",
            4828: "3M",
            5000: "5K",
            5310: "3.3M",
        }

        if self.value not in lookup_dict.keys():  # pragma: no cover
            raise RuntimeError(
                "Unhandled XC distance in __str__: {}".format(self.value)
            )

        return lookup_dict[self.value]

    def __repr__(self):
        """
        Repr function

        :return: string representation of this distance
        :rtype: string
        """
        return self.__str__()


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

    def __str__(self):
        """
        To string function

        :return: string representation of this distance
        :rtype: string
        """
        lookup_dict = {
            1: "100m",
            2: "200m",
            3: "400m",
            4: "800m",
            5: "1500m",
            6: "3K",
            8: "4x400m",
            9: "HJ",
            12: "SP",
            17: "LJ",
            39: "4x800m",
            40: "DMR",
            52: "1600m",
            58: "1M",
            60: "3200m",
            79: "5K",
            90: "SMR 1600m 2-2-4-8",
            95: "4x1600m",
            120: "500m",
        }

        if self.value not in lookup_dict.keys():  # pragma: no cover
            raise RuntimeError(
                "Unhandled TF distance in __str__: {}".format(self.value)
            )

        return lookup_dict[self.value]

    def __repr__(self):
        """
        Repr function

        :return: string representation of this distance
        :rtype: string
        """
        return self.__str__()
