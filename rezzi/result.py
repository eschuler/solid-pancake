from datetime import datetime
from enum import Enum


class ResultType(Enum):
    XC_RESULT = 1
    TF_RESULT = 2


class RunningResult:

    def __init__(self, result_type):
        """
        Constructor
        """

        self.type = result_type

        # IDs numbers
        self.result_id = -1
        self.athlete_id = -1
        self.school_id = -1
        self.meet_id = -1

        # result info
        self.time = ""
        self.place = -1
        self.datetime = None
        self.season = -1

        # PR/SB
        self.personal_best = False
        self.season_best = False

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
        if "Result" in data_dict:
            self.time = data_dict["Result"]
        if "Place" in data_dict:
            self.place = data_dict["Place"]
        if "ResultDate" in data_dict:
            self.datetime = None

            if data_dict["ResultDate"] is not None:
                self.datetime = datetime.fromisoformat(data_dict["ResultDate"])

        if "SeasonID" in data_dict:
            self.season = data_dict["SeasonID"]
