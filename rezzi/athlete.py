#!/usr/bin/env python3

import copy
from tabulate import tabulate

# local imports
from session import *
from xc_result import XCResult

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

            if "resultsXC" in json_data and json_data["resultsXC"] is not None:
                self.parse_xc_results(json_data["resultsXC"])
            else:  # pragma: no cover
                print("resultsXC not in {}!".format(json_data.keys()))

        return {}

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
        table_data = [["Result ID", "Date", "Distance", "Pl", "Time", "PR", "SB"]]

        for xc_result in self.xc_results:

            # mark if this row is a PR
            pr_str = ""
            if xc_result.personal_best:
                pr_str = "Y"

            # mark if this row is a SB
            sb_str = ""
            if xc_result.season_best:
                sb_str = "Y"

            # new row in the table
            table_data.append(
                [
                    xc_result.result_id,
                    xc_result.date_str,
                    xc_result.distance,
                    xc_result.place,
                    xc_result.time,
                    pr_str,
                    sb_str,
                ]
            )

        return tabulate(table_data, headers="firstrow")


if __name__ == "__main__":  # pragma: no cover
    a = Athlete(746445)
    a.fetch_data()
    print(a.format_xc_results())
