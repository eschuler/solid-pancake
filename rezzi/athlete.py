#!/usr/bin/env python3

import argparse
import copy
from tabulate import tabulate

# local imports
from session import *
from xc_meet import XCMeet
from xc_result import XCResult

ATHLETE_ID_ERIC = 746445

BASE_URL = "https://www.athletic.net/api/v1/"

# base headers for any HTTP requests to athletic.net
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:157.0) Gecko/20100101 Firefox/157.0",
}

# API endpoint for athlete data
ATHLETE_URL = BASE_URL + "AthleteBio/GetAthleteBioData"
athlete_params = {
    "athleteId": 0,
    "sport": "",
    "level": 0,
}

LEVEL_HS = 4


class Athlete:
    """
    Represents a single athlete in athletic.net

    :param athlete_id: ID number of the athlete in athletic.net
    :type athlete_id: int
    """

    def __init__(self, athlete_id: int):
        """
        Constructor
        """

        if type(athlete_id) != int:
            raise RuntimeError(
                "Invalid input to Athlete()! ID must be an integer but was passed in as {}".format(
                    type(athlete_id)
                )
            )

        self.id = athlete_id

        self.first_name = ""
        self.last_name = ""
        self.full_name = ""

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

    def fetch_data(self):
        """
        Fetches athlete data from athletic.net

        :return: JSON data from athletic.net
        :rtype: dict
        """

        params = copy.deepcopy(athlete_params)
        params["athleteId"] = self.id

        # todo make these configurable
        params["sport"] = "xc"
        # params["level"] = LEVEL_HS

        # query athletic.net
        response = self.http_session.get(ATHLETE_URL, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            if "athlete" in json_data and json_data["athlete"] is not None:
                self.first_name = json_data["athlete"]["FirstName"]
                self.last_name = json_data["athlete"]["LastName"]
                self.full_name = "{} {}".format(self.first_name, self.last_name)

            if "meets" in json_data and json_data["meets"] is not None:
                self.parse_xc_meet_info(json_data["meets"])

            if "resultsXC" in json_data and json_data["resultsXC"] is not None:
                self.parse_xc_results(json_data["resultsXC"])
            else:  # pragma: no cover
                print("resultsXC not in {}!".format(json_data.keys()))

        return {}

    def parse_xc_meet_info(self, meet_data):
        """
        Parses XC meet info from athlete bio data

        :param xc_result_data: XC result data
        :type xc_result_data: list
        """
        self.xc_meet_info = {}

        for meet_id, meet_data in meet_data.items():
            xc_meet = XCMeet()
            xc_meet.populate_from_dict(meet_data)
            self.xc_meet_info[int(meet_id)] = xc_meet

    def parse_xc_results(self, xc_result_data):
        """
        Parses XC results from athlete bio data

        :param xc_result_data: XC result data
        :type xc_result_data: list
        """
        self.xc_results = []

        for item in xc_result_data:
            xc_result = XCResult()
            xc_result.populate_from_dict(item)
            self.xc_results.append(xc_result)

    def format_xc_results(self):  # pragma: no cover
        """
        Formats XC results for this athlete

        :return: formatted string in table format
        :rtype: string
        """
        table_data = [["Date", "Meet", "Distance", "Pl", "Time", "PR", "SB"]]

        for xc_result in self.xc_results:

            # mark if this row is a PR
            pr_str = ""
            if xc_result.personal_best:
                pr_str = "Y"

            # mark if this row is a SB
            sb_str = ""
            if xc_result.season_best:
                sb_str = "Y"

            # get meet info
            meet_name = ""
            if xc_result.meet_id in self.xc_meet_info.keys():
                meet_name = self.xc_meet_info[xc_result.meet_id].meet_name

            # new row in the table
            table_data.append(
                [
                    xc_result.datetime.strftime("%m/%d/%Y"),
                    meet_name,
                    xc_result.distance,
                    xc_result.place,
                    xc_result.time,
                    pr_str,
                    sb_str,
                ]
            )

        return tabulate(table_data, headers="firstrow")


if __name__ == "__main__":  # pragma: no cover

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-i",
        "--id",
        help="athlete ID on athletic.net",
        dest="athlete_id",
        default=ATHLETE_ID_ERIC,
    )
    args = parser.parse_args()

    a = Athlete(args.athlete_id)
    a.fetch_data()

    formatted_xc_results = a.format_xc_results()
    line_length = len(formatted_xc_results.split("\n")[0])

    print()
    print("-" * line_length)
    print("{} XC Results".format(a.full_name).center(line_length))
    print("-" * line_length)
    print(a.format_xc_results() + "\n")
