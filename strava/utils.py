import json
import os

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)
tokens_file = os.path.join(this_dir, "tokens.json")

METERS_TO_MILES = 0.0006213712


def read_tokens_file():
    """
    Reads strava authentication tokens file

    :return: contents of tokens file
    :rtype: dict
    """
    return_val = {}

    if os.path.exists(tokens_file):
        with open(tokens_file, "r") as infile:
            return_val = json.load(infile)

    return return_val


def write_tokens_file(data):
    """
    Writes strava authentication tokens file

    :param data: token data to write
    :type data: dict
    """
    with open(tokens_file, "w") as outfile:
        json.dump(data, outfile)
