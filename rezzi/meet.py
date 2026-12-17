import copy
import json
import os
import re

from datetime import datetime

# local imports
from result import ResultType
from session import Session
from utils.athletic import BASE_URL, HEADERS

MEET_URL = BASE_URL + "Meet/GetMeetData"
meet_params = {
    "meetId": 0,
    "sport": "",
}

# used for matching the value of meet/Template
PRIOR_MEET_REGEX = re.compile(r"PriorMeet \- (\d+)")


class MeetLocation:
    """
    Contains information for a meet location
    """

    def __init__(self, location_id):
        """
        Constructor
        """

        # error check the inputs
        if type(location_id) is not int or location_id < 0:
            raise TypeError("location_id must be a positive int!")

        self.id = location_id

        self.name = ""
        self.address = ""
        self.city = ""
        self.state = ""
        self.zip_code = 0

        self.lat = 0.0
        self.lon = 0.0

        self.result_type = None

    def populate_from_meet_dict(self, meet_location_data):
        """
        Populates the object from JSON data from the
        athletic.net GetMeetData endpoint

        :param meet_location_data: meet location data
        :type meet_location_data: dict
        """

        # maps JSON keys to class variable names
        mapping = {
            "ID": "id",
            "Name": "name",
            "Address": "address",
            "City": "city",
            "State": "state",
            "PostalCode": "zip_code",
            "Lat": "lat",
            "Long": "lon",
        }

        data_type = {
            "ID": int,
            "Name": str,
            "Address": str,
            "City": str,
            "State": str,
            "PostalCode": int,
            "Lat": float,
            "Long": float,
        }

        for json_key, attr_name in mapping.items():
            if json_key in meet_location_data.keys():
                json_value = meet_location_data[json_key]

                if data_type[json_key] is int:
                    json_value = int(json_value)
                elif data_type[json_key] is float:
                    json_value = float(json_value)

                setattr(self, attr_name, json_value)


class Meet:
    """
    Contains XC/TF meet information

    :param meet_id: athletic.net ID number of the meet
    :type meet_id: int
    """

    def __init__(self, meet_id):
        """
        Constructor
        """

        # error check inputs
        if type(meet_id) is not int or meet_id < 0:
            raise TypeError("meet_id must be a positive int!")

        self.meet_id = meet_id
        self.season_id = -1
        self.meet_name = ""
        self.owner_id = -1

        # timing
        self.meet_datetime = None
        self.start_datetime = None
        self.end_datetime = None

        # meet location data
        self.location = None

        self.raw_json_data = {}

    def get_previous_meet_id(self):
        """
        Gets the meet ID of the prior event in the meet's history

        :return: meet ID or -1 if not found
        :rtype: int
        """
        prior_meet_id = -1

        # the value we want in the JSON is under meet/Template
        if "meet" in self.raw_json_data.keys():
            meet_data = self.raw_json_data["meet"]

            if "Template" in meet_data.keys() and meet_data["Template"] is not None:
                template_val = meet_data["Template"]

                # we want a value of "PriorMeet - <meet ID>"
                match_obj = PRIOR_MEET_REGEX.match(template_val)

                # extract the meet ID from the text if it exists
                if match_obj is not None:
                    prior_meet_id = int(match_obj.groups()[0])

        return prior_meet_id

    def get_meet_history(self, http_session):
        """
        Gets the meet's prior history

        :return: list of prior meets
        :rtype: list of Meet objects
        """
        meet_history = []

        # get immediate prior meet if there is one
        prior_meet_id = self.get_previous_meet_id()

        # keep going back in history to get more meets
        while prior_meet_id != -1:
            prior_meet = Meet(prior_meet_id)
            meet_history.append(prior_meet)

            # fetch the meet data then try to get the previous meet ID
            prior_meet.fetch_data(http_session, self.result_type)
            prior_meet_id = prior_meet.get_previous_meet_id()

        return meet_history

    def populate_from_athlete_dict(self, meet_data):
        """
        Populates the object from JSON data from an athletic.net GET request

        :param meet_data: meet data
        :type meet_data: dict
        """

        # maps JSON keys to class variable names
        mapping = {
            "IDMeet": "meet_id",
            "MeetName": "meet_name",
            "EndDate": "meet_datetime",
        }

        for json_key, attr_name in mapping.items():
            if json_key in meet_data.keys():

                attr_value = meet_data[json_key]

                if json_key == "EndDate":
                    attr_value = datetime.fromisoformat(attr_value)

                setattr(self, attr_name, attr_value)

    def populate_from_meet_dict(self, meet_data):
        """
        Populates the object from JSON data from the
        athletic.net GetMeetData endpoint

        :param meet_data: meet data
        :type meet_data: dict
        """

        # maps JSON keys to class variable names
        mapping = {
            "SeasonID": "season_id",
            "Name": "meet_name",
            "OwnerID": "owner_id",
            "MeetDate": "meet_datetime",
            "StartDate": "start_datetime",
            "EndDate": "end_datetime",
        }

        for json_key, attr_name in mapping.items():
            if json_key in meet_data.keys():

                attr_value = meet_data[json_key]

                if json_key.endswith("Date"):
                    attr_value = datetime.fromisoformat(attr_value)

                setattr(self, attr_name, attr_value)

        if "Location" in meet_data.keys():
            location_data = meet_data["Location"]
            location_id = location_data["ID"]
            location_obj = MeetLocation(location_id)
            location_obj.populate_from_meet_dict(location_data)

            self.location = location_obj

    def fetch_data(self, http_session, result_type):
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: requests.Session
        :param result_type: type of results to fetch
        :type result_type: ResultType
        :return: JSON data from athletic.net
        :rtype: dict
        """

        # error check inputs
        if type(http_session) is not Session:
            raise TypeError("http_session must be a Session object!")
        if type(result_type) is not ResultType:
            raise TypeError("result_type must be a ResultType object!")

        params = copy.deepcopy(meet_params)
        params["meetId"] = self.meet_id

        if result_type == ResultType.XC_RESULT:
            params["sport"] = "xc"
        elif result_type == ResultType.TF_RESULT:
            params["sport"] = "tf"

        # query athletic.net
        response = http_session.get(MEET_URL, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            if json_data is not None:

                # store raw JSON data
                self.raw_json_data = json_data

                # get the type of results - XC or TF
                if json_data["sport"] == "xc":
                    self.result_type = ResultType.XC_RESULT
                elif json_data["sport"] == "tf":
                    self.result_type = ResultType.TF_RESULT
                else:  # pragma: no cover
                    raise RuntimeError(
                        "Unrecognized sport! {}".format(json_data["sport"])
                    )

                if "meet" in json_data and json_data["meet"] is not None:
                    meet_data = json_data["meet"]

                    self.populate_from_meet_dict(meet_data)

        return {}

    def output_to_json(self, output_dir):
        """
        Outputs the meet's data to a JSON file

        :param output_dir: path to output directory
        :type output_dir: string
        """

        # error check input
        if type(output_dir) is not str:
            raise TypeError("output_dir must be a string!")

        file_name = "{}_{}.json".format(
            self.meet_id, self.meet_name.replace(" ", "_").lower()
        )
        file_path = os.path.join(output_dir, file_name)

        with open(file_path, "w") as outfile:
            outfile.write(json.dumps(self.raw_json_data))

    def __str__(self):  # pragma: no cover
        """
        To string function

        :return: this meet info as a string
        :rtype: string
        """
        return "Meet[{}]: {} {}".format(
            self.meet_id, self.meet_name, self.meet_datetime.strftime("%m/%d/%Y")
        )

    def __repr__(self):  # pragma: no cover
        """
        Creates a string to represent this object

        :return: string representation of this object
        :rtype: string
        """
        return "[Meet {} on {} ({})]".format(
            self.meet_name, self.meet_datetime.strftime("%m/%d/%Y"), self.meet_id
        )
