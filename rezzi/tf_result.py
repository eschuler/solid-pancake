import os
import sys

# local imports
from distance import TFDistance
from result import ResultType, RunningResult

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)
upper_dir = os.path.dirname(this_dir)
sys.path.append(os.path.join(upper_dir, "fonts"))
from fonts import Font, printc


class TFResult(RunningResult):
    """
    Contains data for a Track & Field result from athletic.net
    """

    def __init__(self):

        super().__init__(ResultType.TF_RESULT)

        self.event_id = -1
        self.event_type_id = -1

        self.round = ""
        self.wind = None
        self.fat = False

    def populate_from_dict(self, data_dict):
        """
        Populates data from a dict of values from athletic.net

        :param data_dict: dict of values from athletic.net GET response
        :type data_dict: dict
        """
        super().populate_from_dict(data_dict)

        # ID numbers
        if "EventID" in data_dict:
            self.event_id = data_dict["EventID"]

            try:
                self.distance = TFDistance(data_dict["EventID"])
            except ValueError:  # pragma: no cover
                printc(
                    "Invalid TF event ID: {}".format(data_dict["EventID"]), Font.BoldRed
                )
                exit(1)

        if "EventTypeID" in data_dict:
            self.event_type_id = data_dict["EventTypeID"]

        # PRs/SBs are ints in TF data for some reason
        if "PersonalBest" in data_dict:
            self.personal_best = data_dict["PersonalBest"] > 0
        if "SeasonBest" in data_dict:
            self.season_best = data_dict["SeasonBest"] > 0

        # race data
        if "Round" in data_dict:
            self.round = data_dict["Round"]
        if "Wind" in data_dict:
            self.wind = data_dict["Wind"]
        if "FAT" in data_dict:
            self.fat = data_dict["FAT"]

    def __str__(self):
        """
        Converts this object to a string

        :return: this object represented as as tring
        :rtype: string
        """
        return_val = ""

        return_val = "TF Result [{}]".format(self.result_id)
        return_val += "\n\tpl:{}, dist: {}, time: {}".format(
            self.place, self.distance, self.time
        )
        return_val += "\n\t{}".format(self.datetime)
        return_val += "\n\tPR: {}, SB: {}".format(self.personal_best, self.season_best)

        return return_val
