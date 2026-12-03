from enum import Enum


class Distance(Enum):
    """
    Represents a race distance
    """

    FiveK = 5000
    ThreeMile = 4828
    FourK = 4023
    TwoMile = 3218

    def __str__(self):  # pragma: no cover
        """
        To string function

        :return: string representation of this distance
        :rtype: string
        """
        if self == Distance.FiveK:
            return "5K"
        if self == Distance.ThreeMile:
            return "3M"
        if self == Distance.FourK:
            return "4K"
        if self == Distance.TwoMile:
            return "2M"
