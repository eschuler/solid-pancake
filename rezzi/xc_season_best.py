#!/usr/bin/env python3

import copy
import json
import os

from datetime import datetime

# local imports
from athlete import Athlete
from distance import XCDistance
from fonts import Font, printc
from session import Session
from utils.athletic import BASE_URL, HEADERS
from utils.conversions import MILES_TO_METERS

# API endpoint for athlete data
SEASON_BEST_URL = BASE_URL + "TeamHome/GetSeasonBest"
athlete_params = {
    "teamId": 0,
    "seasonId": 0,
}


class XCSeasonBest:
    """
    Contains functionality to interact with the GetSeasonBest athletic.net API endpoint

    :param team_id: team ID number
    :type team_id: int
    :param season: season (4 digit year)
    :type season: int
    """

    def __init__(self, team_id, season):
        """
        Constructor
        """

        error_prefix = "Invalid input to XCSeasonBest()! "

        if type(team_id) is not int:
            raise RuntimeError(
                error_prefix
                + "ID must be an integer but was passed in as {}".format(type(team_id))
            )

        if type(season) is not int:
            raise RuntimeError(
                error_prefix
                + "Season must be an integer but was passed in as {}".format(
                    type(team_id)
                )
            )

        if season < 1000:
            raise RuntimeError(error_prefix + "Season must be a 4 digit year")

        self.team_id = team_id
        self.season = season

        self.raw_json_data = {}
        self.json_file_name = "xc_season_bests_{}_{}.json".format(self.team_id, season)

        self.current_year = datetime.now().year

    def fetch_data(self, http_session):
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: Session
        """

        # error check inputs
        if not isinstance(http_session, Session):
            raise TypeError(
                "http_session must be requests.Session not {}!".format(
                    type(http_session)
                )
            )

        params = copy.deepcopy(athlete_params)
        params["teamId"] = self.team_id
        params["seasonId"] = self.season

        # query athletic.net
        response = http_session.get(SEASON_BEST_URL, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            self.raw_json_data = json_data

            return json_data

        return {}  # pragma: no cover

    def load_from_file(self, file_path):
        """
        Loads JSON data from a file

        :param file_path: path to JSON file with XC season best data
        :type file_path: string
        """

        # error check inputs
        if type(file_path) is not str:
            raise TypeError("file_path must be a string!")

        if not os.path.exists(file_path):
            raise RuntimeError(file_path + " does not exist")

        with open(file_path, "r") as infile:
            json_data = json.load(infile)

            self.raw_json_data = json_data

    def get_unique_distances(self):
        """
        Gets unique distances in the data

        :return: list of distance enum values
        :rtype: list of XCDistance
        """
        unique_distances = {}

        for result in self.raw_json_data["results"]:
            curr_dist = result["Distance"]

            # convert distance value to meters
            if result["Units"] == "Miles":
                curr_dist = curr_dist * MILES_TO_METERS

            elif result["Units"] != "Meters":  # pragma: no cover
                raise RuntimeError(
                    "Unhandled distance unit: {}".format(result["Units"])
                )

            # convert distance to enum
            try:
                curr_dist_enum = XCDistance(int(curr_dist))
            except ValueError:  # pragma: no cover
                raise RuntimeError(
                    "Unhandled distance value: {} {}".format(
                        result["Distance"], result["Units"]
                    )
                )

            if curr_dist_enum not in unique_distances.keys():
                unique_distances[curr_dist_enum] = 0

            unique_distances[curr_dist_enum] += 1

        return list(unique_distances.keys())

    def get_athletes(self):
        """
        Gets list of athletes from the data

        :return: list of athlete data
        :rtype: list of Athlete
        """

        athletes = {}
        return_val = []

        for result in self.raw_json_data["results"]:
            athlete_id = result["IDAthlete"]

            if athlete_id in athletes.keys():
                continue

            athlete_obj = Athlete(athlete_id)
            athlete_obj.set_name(result["FirstName"], result["LastName"])

            athletes[athlete_id] = athlete_obj
            return_val.append(athlete_obj)

        return return_val

    def output_to_json(self, output_dir):
        """
        Outputs the team data to a JSON file

        :param output_dir: path to output directory
        :type output_dir: string
        """

        file_path = os.path.join(output_dir, self.json_file_name)

        with open(file_path, "w") as outfile:
            outfile.write(json.dumps(self.raw_json_data))

    def output_to_file(self, output_dir, file_format="json"):
        """
        Outputs the team data to a file

        :param output_dir: path to output directory
        :type output_dir: string
        :param file_format: output file format
        :type file_format: string
        """

        valid_file_formats = ["json"]

        # ensure the input file format is valid
        if file_format not in valid_file_formats:
            raise RuntimeError(
                "XCSeasonBest::output_to_file - invalid file format: {}".format(
                    file_format
                )
            )

        # create the directory if it doesn't exist
        if not os.path.exists(output_dir):  # pragma: no cover
            printc("Output directory does not exist; creating it now", Font.Bold)
            os.makedirs(output_dir)
            printc("{} created".format(output_dir), Font.Green)

        if file_format == "json":
            self.output_to_json(output_dir)


if __name__ == "__main__":  # pragma: no cover

    team_id = 19911
    data_dir = os.path.expanduser("~/data/xc_season_best/{}/".format(team_id))

    # for season in [2026, 2024, 2010]:
    for season in [2010, 2026]:
        print(season)
        xcsb = XCSeasonBest(19911, season)

        cached_file = os.path.join(data_dir, xcsb.json_file_name)

        if os.path.exists(cached_file):
            print("Loading JSON from " + cached_file)
            xcsb.load_from_file(cached_file)
        else:
            print("Fetching data from athletic.net")
            xcsb.fetch_data()
            xcsb.output_to_file(data_dir)

        athletes = xcsb.get_athletes()

        for a in athletes:
            print(a.full_name)

        print()
