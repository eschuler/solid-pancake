from datetime import timedelta

METERS_TO_MILES = 0.0006213712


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
