import os
import sys

# local imports
from distance import XCDistance
from result import ResultType, RunningResult

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)
upper_dir = os.path.dirname(this_dir)
sys.path.append(os.path.join(upper_dir, "fonts"))
from fonts import Font, printc


class XCResult(RunningResult):
    """
    Contains data for an XC result from athletic.net
    """

    def __init__(self):

        super().__init__(ResultType.XC_RESULT)

        self.distance = -1

    def populate_from_dict(self, data_dict):
        """
        Populates data from a dict of values from athletic.net

        :param data_dict: dict of values from athletic.net GET response
        :type data_dict: dict
        """

        super().populate_from_dict(data_dict)

        # race data
        if "Distance" in data_dict:
            try:
                self.distance = XCDistance(data_dict["Distance"])
            except ValueError:  # pragma: no cover
                printc(
                    "Invalid XC distance value: {}".format(data_dict["Distance"]),
                    Font.BoldRed,
                )
                exit(1)

    def __str__(self):  # pragma: no cover
        """
        Converts this object to a string

        :return: this object represented as as tring
        :rtype: string
        """
        return_val = ""

        return_val = "XC Result [{}]".format(self.result_id)
        return_val += "\n\tpl:{}, dist: {}, time: {}".format(
            self.place, self.distance, self.time
        )
        return_val += "\n\t{}".format(self.date_str)
        return_val += "\n\tPR: {}, SB: {}".format(self.personal_best, self.season_best)

        return return_val
