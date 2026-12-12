#!/usr/bin/env python3

import copy

# local imports
# from fonts import Font, printc
from result import ResultType
from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW
from utils.athletic import BASE_URL, HEADERS

# API endpoint for team data
TEAM_URL = BASE_URL + "TeamNav/Team"
athlete_params = {
    "team": 0,
    "sport": "",
    "season": 0,
}


class Team:
    """
    Represents a running team

    :param team_id: team ID number
    :type team_id: int
    """

    def __init__(self, team_id):
        """
        Constructor
        """

        if type(team_id) is not int:
            raise RuntimeError(
                "Invalid input to Team()! "
                + "ID must be an integer but was passed in as {}".format(type(team_id))
            )

        self.id = team_id
        self.name = ""

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

        self.raw_json_data = {}

        self.address = ""
        self.city = ""
        self.state = ""
        self.zip_code = ""

        self.mascot = ""
        self.colors = []

    def fetch_data(self, result_type):
        """
        Fetches athlete data from athletic.net

        :param result_type: type of results to fetch
        :type result_type: ResultType
        :return: JSON data from athletic.net
        :rtype: dict
        """

        params = copy.deepcopy(athlete_params)
        params["team"] = self.id

        if result_type == ResultType.XC_RESULT:
            params["sport"] = "xc"
        elif result_type == ResultType.TF_RESULT:
            params["sport"] = "tf"

        # query athletic.net
        response = self.http_session.get(TEAM_URL, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            # store raw JSON data
            self.raw_json_data[result_type] = json_data

            if json_data["team"] is not None:
                self.name = json_data["team"]["Name"]
                self.address = json_data["team"]["Address"]
                self.city = json_data["team"]["City"]
                self.state = json_data["team"]["State"]
                self.zip_code = json_data["team"]["ZipCode"]

                self.mascot = json_data["team"]["Mascot"]

                self.colors = []
                for color in json_data["team"]["colors"]:
                    if color is not None:
                        self.colors.append(color)

            return json_data

        return {}  # pragma: no cover

    def summarize(self):  # pragma: no cover
        """ """
        print("\n{} {}".format(self.name, self.mascot))
        print(" " * 4 + self.address)
        print(" " * 4 + "{}, {} {}".format(self.city, self.state, self.zip_code))
        print()


if __name__ == "__main__":  # pragma: no cover
    t = Team(19911)
    t.fetch_data(ResultType.XC_RESULT)
    t.summarize()
