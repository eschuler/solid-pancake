# local imports
from datetime import datetime, timedelta

METERS_TO_FEET = 3.28084
METERS_TO_MILES = 0.0006213712
SECONDS_TO_HOURS = 3600


def datetime_str_to_date(datetime_str):
    """
    Extracts the time from a datetime formatted string

    :param datetime_str: datetime formatted string
    :type datetime_str: string
    :return: date string extracted from the given datetime
    :rtype: string
    """

    # error check input
    if type(datetime_str) is not str:
        raise TypeError("datetime_str must be a string!")

    dt = datetime.fromisoformat(datetime_str)
    return dt.strftime("%Y-%m-%d")


def datetime_str_to_time(datetime_str):
    """
    Extracts the time from a datetime formatted string

    :param datetime_str: datetime formatted string
    :type datetime_str: string
    :return: time string extracted from the given datetime
    :rtype: string
    """

    # error check input
    if type(datetime_str) is not str:
        raise TypeError("datetime_str must be a string!")

    dt = datetime.fromisoformat(datetime_str)
    return dt.strftime("%H:%M:%S")


def meters_to_feet(meters_val):
    """
    Converts meters to feet

    :param meters_val:
    :type meters_val: float
    :return: value in feet
    :rtype: float
    """

    # error check input
    if not isinstance(meters_val, (int, float)):
        raise TypeError("meters_val must be a number!")

    return round(meters_val * METERS_TO_FEET, 2)


def meters_per_sec_to_miles_per_hr(mps_val):
    """
    Converts speed value in meters per second to miles per hour

    :param mps_val: numeric value to convert
    :type meters_val: float
    :return: value in miles per hour
    :rtype: float
    """

    # error check input
    if not isinstance(mps_val, (int, float)):
        raise TypeError("mps_val must be a number!")

    return round(mps_val * METERS_TO_MILES * SECONDS_TO_HOURS, 2)


def meters_to_miles(meters_val):
    """
    Converts meters to miles

    :param meters_val:
    :type meters_val: float
    :return: value in miles
    :rtype: float
    """

    # error check input
    if not isinstance(meters_val, (int, float)):
        raise TypeError("meters_val must be a number!")

    return round(meters_val * METERS_TO_MILES, 2)


def seconds_to_time_string(seconds):
    """
    Converts a time value in seconds to a time string

    :param seconds: time in seconds
    :type seconds: float
    :return: time value in H:M:S string format
    :rtype: string
    """

    # error check input
    if not isinstance(seconds, (int, float)) or seconds < 0:
        raise TypeError("seconds must be a positive number!")

    delta = timedelta(seconds=seconds)
    full_time_str = "{}".format(delta)

    # remove leading "0:" if hours is 0
    if full_time_str.startswith("0:"):
        full_time_str = full_time_str[2:]

    return full_time_str
