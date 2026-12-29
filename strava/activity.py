import sys

from datetime import datetime

# local imports
from conversions import meters_to_feet, meters_per_sec_to_miles_per_hr, meters_to_miles
from map import Map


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

        # fromisoformat changed acceptable inputs in version 3.11
        minor_version = sys.version_info.minor

        if minor_version < 11:  # pragma: no cover
            # replace the trailing "Z" with "+00:00"
            json_data["start_date"] = json_data["start_date"][:-1]
            json_data["start_date"] += "+00:00"

        self.id = json_data["id"]

        self.device_name = json_data["device_name"]
        self.distance = meters_to_miles(json_data["distance"])
        self.elev_gain_total = meters_to_feet(json_data["total_elevation_gain"])
        self.elev_min = meters_to_feet(json_data["elev_low"])
        self.elev_max = meters_to_feet(json_data["elev_high"])
        self.end_point = json_data["start_latlng"]
        self.moving_time = json_data["moving_time"]
        self.speed_max = meters_per_sec_to_miles_per_hr(json_data["max_speed"])
        self.sport_type = json_data["sport_type"]
        self.start_datetime = datetime.fromisoformat(json_data["start_date"])
        self.start_point = json_data["start_latlng"]

        self.map = Map(json_data["map"])
