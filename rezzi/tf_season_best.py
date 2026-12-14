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
SEASON_BEST_URL = BASE_URL + "TeamHome/GetFullSeasonTeam"
athlete_params = {
    "teamId": 0,
    "seasonId": 0,
}


class TFSeasonBest:
    """
    Contains functionality to interact with the GetSeasonBest athletic.net API endpoint

    :param team_id: team ID number
    :type team_id: int
    :param season: season (4 digit year)
    :type season: int
    :param is_outdoor: True if the user wants outdoor season resulst; False for indoor
    :type is_outdoor: bool
    """

    def __init__(self, team_id, season, is_outdoor=True):
        """
        Constructor
        """

        error_prefix = "Invalid input to TFSeasonBest()! "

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

        if season < 1000 or season > 9999:
            raise RuntimeError(error_prefix + "Season must be a 4 digit year")

        self.team_id = team_id
        self.season = season
        self.is_outdoor = is_outdoor

        self.raw_json_data = {}
        self.json_file_name = "tf_season_bests_{}_{}.json".format(self.team_id, season)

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

        # indoor has a leading 1
        prefix = ""
        if not self.is_outdoor:
            prefix = "1"

        params["seasonId"] = "{}{}".format(prefix, self.season)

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

        :param file_path: path to JSON file with TF season best data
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

    def get_unique_events(self):
        """
        Gets unique event names in the data

        :return: list of event names
        :rtype: list of strings
        """
        unique_events = {}

        for result in self.raw_json_data["data"]["athleteResults"]:
            curr_event = result["Event"]

            if curr_event not in unique_events.keys():
                unique_events[curr_event] = 0

            unique_events[curr_event] += 1

        return list(unique_events.keys())

    def get_athletes(self):
        """
        Gets list of athletes from the data

        :return: list of athlete data
        :rtype: list of Athlete
        """

        athletes = {}
        return_val = []

        for result in self.raw_json_data["data"]["athleteResults"]:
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
                "TFSeasonBest::output_to_file - invalid file format: {}".format(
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
    data_dir = os.path.expanduser("~/data/tf_season_best/{}/".format(team_id))

    for season in [2011, 2026]:
        print(season)
        tfsb = TFSeasonBest(19911, season)

        cached_file = os.path.join(data_dir, tfsb.json_file_name)

        if os.path.exists(cached_file):
            print("Loading JSON from " + cached_file)
            tfsb.load_from_file(cached_file)
        else:
            print("Fetching data from athletic.net")
            http_session = Session()
            tfsb.fetch_data(http_session)
            tfsb.output_to_file(data_dir)

        #events = tfsb.get_unique_events()
        #for e in events:
        #    print(e)

        athletes = tfsb.get_athletes()
        for a in athletes:
            print(a.full_name)

        print()
