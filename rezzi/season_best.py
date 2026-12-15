import json
import os

from abc import ABC, abstractmethod
from datetime import datetime

# local imports
from athlete import Athlete
from fonts import Font, printc
from session import Session
from utils.athletic import HEADERS


class SeasonBest(ABC):
    """
    Abstract base class for XC/TF variants of season best data

    :param team_id: team ID number
    :type team_id: int
    :param season: season (4 digit year)
    :type season: int
    """

    def __init__(self, team_id, season):
        """
        Constructor
        """

        if type(team_id) is not int:
            raise RuntimeError("team_id must be an integer!")
        if type(season) is not int:
            raise RuntimeError("season must be an integer!")

        if season < 1000 or season > 9999:
            raise RuntimeError("season must be a 4 digit integer!")

        self.team_id = team_id
        self.season = season

        self.raw_json_data = {}
        self.current_year = datetime.now().year

    def __internal_fetch_data__(self, http_session, url, params):
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: Session
        :param url: HTTP request URL
        :type url: str
        :param params: HTTP request parameters
        :type params: dict
        """

        # error check inputs
        if not isinstance(http_session, Session):
            raise TypeError(
                "http_session must be requests.Session not {}!".format(
                    type(http_session)
                )
            )

        # query athletic.net
        response = http_session.get(url, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            self.raw_json_data = json_data

            return json_data

        return {}  # pragma: no cover

    @abstractmethod
    def fetch_data(self, http_session):  # pragma: no cover
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: Session
        """
        raise NotImplementedError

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

    def get_athletes(self, data_array):
        """
        Gets list of athletes from the data

        :param data_array: list of athlete performance JSON data
        :type data_array: list
        :return: list of athlete data
        :rtype: list of Athlete
        """

        athletes = {}
        return_val = []

        for result in data_array:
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
