import math
import sys

from datetime import datetime
from enum import Enum

# local imports
from conversions import meters_to_feet, meters_per_sec_to_miles_per_hr, meters_to_miles
from map import Map


class WorkoutType(Enum):
    """
    Captures values of an activity's workout type
    """

    NoType = 0
    Race = 1
    LongRun = 2
    Workout = 3

    def __str__(self):
        lookup = {
            WorkoutType.NoType: "",
            WorkoutType.Race: "Race",
            WorkoutType.LongRun: "Long Run",
            WorkoutType.Workout: "Workout",
        }

        return lookup[self]

    def __repr__(self):
        return self.__str__()


def workout_type_int_to_enum(workout_type_int):
    """
    Converts activity workout type as an int to an enum

    :param workout_type_int:
    :type workout_type_in:
    :return: workout type enum string
    :rtype: string
    """

    if not isinstance(workout_type_int, (int, float)):
        raise TypeError(
            "workout_type_int must be a number not {}!".format(type(workout_type_int))
        )

    if math.isnan(workout_type_int):
        return "{}".format(WorkoutType.NoType)

    return "{}".format(WorkoutType(workout_type_int))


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
