from datetime import datetime

# local imports
from distance import Distance


class XCResult:
    """
    Contains data for an XC result from athletic.net
    """

    def __init__(self):

        # ID numbers
        self.result_id = -1
        self.athlete_id = -1
        self.school_id = -1
        self.meet_id = -1

        # PR/SB
        self.personal_best = False
        self.season_best = False

        # race data
        self.distance = -1
        self.time = ""
        self.place = -1
        self.datetime = ""
        self.season = -1

    def populate_from_dict(self, data_dict):
        """
        Populates data from a dict of values from athletic.net

        :param data_dict: dict of values from athletic.net GET response
        :type data_dict: dict
        """

        # ID numbers
        if "IDResult" in data_dict:
            self.result_id = data_dict["IDResult"]
        if "AthleteID" in data_dict:
            self.athlete_id = data_dict["AthleteID"]
        if "SchoolID" in data_dict:
            self.school_id = data_dict["SchoolID"]
        if "MeetID" in data_dict:
            self.meet_id = data_dict["MeetID"]

        # PR/SB
        if "PersonalBest" in data_dict:
            self.personal_best = data_dict["PersonalBest"]
        if "SeasonBest" in data_dict:
            self.season_best = data_dict["SeasonBest"]

        # race data
        if "Distance" in data_dict:
            self.distance = Distance(data_dict["Distance"])
        if "Result" in data_dict:
            self.time = data_dict["Result"]
        if "Place" in data_dict:
            self.place = data_dict["Place"]
        if "ResultDate" in data_dict:
            self.datetime = datetime.fromisoformat(data_dict["ResultDate"])
        if "SeasonID" in data_dict:
            self.season = data_dict["SeasonID"]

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
