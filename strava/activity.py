import sys

from datetime import datetime

# local imports
from conversions import meters_to_miles


class Activity:
    """
    Represents a strava activity

    :param json_data: JSON activity data
    :type json_data: dict
    """

    def __init__(self, json_data):
        """
        Constructor
        """
        # print(json_data)

        # fromisoformat changed acceptable inputs in version 3.11
        minor_version = sys.version_info.minor

        if minor_version < 11:  # pragma: no cover
            # remove the trailing "Z"
            json_data["start_date"] = json_data["start_date"][:-1]

        self.distance = meters_to_miles(json_data["distance"])
        self.moving_time = json_data["moving_time"]
        self.sport_type = json_data["sport_type"]
        self.start_datetime = datetime.fromisoformat(json_data["start_date"])
