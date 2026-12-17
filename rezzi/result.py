from datetime import datetime
from enum import Enum


class ResultType(Enum):
    XC_RESULT = 1
    TF_RESULT = 2

    def get_short_name(self):
        """
        Gets a short name identifier of the enum value

        :return: short name identifier of the enum value
        :rtype: string
        """
        return self.name[:2].lower()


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

        param_mapping = {
            "IDResult": "result_id",
            "AthleteID": "athlete_id",
            "SchoolID": "school_id",
            "MeetID": "meet_id",
            "PersonalBest": "personal_best",
            "SeasonBest": "season_best",
            "Result": "time",
            "Place": "place",
            "ResultDate": "datetime",
            "SeasonID": "season",
        }

        for json_key, class_key in param_mapping.items():
            if json_key in data_dict:

                if json_key == "ResultDate":
                    setattr(self, class_key, None)

                    if data_dict[json_key] is not None:
                        setattr(
                            self, class_key, datetime.fromisoformat(data_dict[json_key])
                        )

                else:
                    json_value = data_dict[json_key]

                    if json_key == "Result":
                        if json_value.endswith("a"):
                            json_value = json_value[:-1]

                    setattr(self, class_key, json_value)
