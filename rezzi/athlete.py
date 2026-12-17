#!/usr/bin/env python3

import argparse
import copy
import json
import os
from tabulate import tabulate

# local imports
from distance import TFDistance
from fonts import Font, printc
from meet import Meet
from result import ResultType
from tf_result import TFResult
from utils.athletic import BASE_URL, HEADERS
from xc_result import XCResult

ATHLETE_ID_ERIC = 746445
ATHLETE_ID_GRIFF = 27105567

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

        if type(athlete_id) is not int:
            raise RuntimeError(
                "Invalid input to Athlete()! "
                + "ID must be an integer but was passed in as {}".format(
                    type(athlete_id)
                )
            )

        self.id = athlete_id

        self.first_name = ""
        self.last_name = ""
        self.full_name = ""

        # raw JSON results from GET request on athlete bio data
        self.raw_json_data = {}
        for result_type in ResultType:
            self.raw_json_data[result_type] = {}

        self.xc_results = []
        self.tf_results = []

        self.xc_meet_info = {}
        self.tf_meet_info = {}

    def get_all_prs(self, discipline):
        """
        Gets all the athlete's PRs for the given discipline

        :param discipline: type of result
        :type discipline: ResultType
        :return: PRs
        :rtype: dict
        """

        # error check input
        if type(discipline) is not ResultType:
            raise TypeError("discipline must be a ResultType!")

        mapping = {
            ResultType.XC_RESULT: self.xc_results,
            ResultType.TF_RESULT: self.tf_results,
        }

        indoor_prs = {}
        outdoor_prs = {}

        for result in mapping[discipline]:
            if result.personal_best:
                if result.season > 9999:
                    indoor_prs[result.distance] = result.time
                else:
                    outdoor_prs[result.distance] = result.time

        return outdoor_prs

    def get_xc_pr(self, xc_distance):
        """
        Gets the athlete's XC PR for the given distance

        :param xc_distance: distance to query
        :type xc_distance: XCDistance
        :return: PR
        :rtype: string
        """
        pr = ""

        for result in self.xc_results:
            if result.distance == xc_distance and result.personal_best:
                pr = result.time

        return pr

    def set_name(self, first_name, last_name):
        """
        Helper function for setting name variables

        :param first_name: first name of athlete
        :type first_name: string
        :param last_name: last name of athlete
        :type last_name: string
        """
        self.first_name = first_name
        self.last_name = last_name
        self.full_name = " ".join([first_name, last_name])

    def fetch_data(self, http_session, result_type):
        """
        Fetches athlete data from athletic.net

        :param http_session: HTTP session
        :type http_session: requests.Session
        :param result_type: type of results to fetch
        :type result_type: ResultType
        :return: JSON data from athletic.net
        :rtype: dict
        """

        params = copy.deepcopy(athlete_params)
        params["athleteId"] = self.id

        if result_type == ResultType.XC_RESULT:
            params["sport"] = "xc"
        elif result_type == ResultType.TF_RESULT:
            params["sport"] = "tf"

        # params["level"] = LEVEL_HS

        # query athletic.net
        response = http_session.get(ATHLETE_URL, params=params, headers=HEADERS)

        # if successful, return the JSON data
        if response.ok:
            json_data = response.json()

            # store raw JSON data
            self.raw_json_data[result_type] = json_data

            if "athlete" in json_data and json_data["athlete"] is not None:
                self.first_name = json_data["athlete"]["FirstName"]
                self.last_name = json_data["athlete"]["LastName"]
                self.full_name = "{} {}".format(self.first_name, self.last_name)

            if "meets" in json_data and json_data["meets"] is not None:
                self.parse_meet_info(result_type, json_data["meets"])

            if "resultsXC" in json_data and json_data["resultsXC"] is not None:
                self.parse_results(result_type, json_data["resultsXC"])

            if "resultsTF" in json_data and json_data["resultsTF"] is not None:
                self.parse_results(result_type, json_data["resultsTF"])

        return {}

    def parse_meet_info(self, result_type, meet_data):
        """
        Parses XC meet info from athlete bio data

        :param result_type: type of results to fetch
        :type result_type: ResultType
        :param xc_result_data: XC result data
        :type xc_result_data: list
        """
        if result_type == ResultType.XC_RESULT:
            self.xc_meet_info = {}
        elif result_type == ResultType.TF_RESULT:
            self.tf_meet_info = {}

        for meet_id, meet_data in meet_data.items():
            meet = Meet(int(meet_id))
            meet.populate_from_athlete_dict(meet_data)

            if result_type == ResultType.XC_RESULT:
                self.xc_meet_info[int(meet_id)] = meet
            elif result_type == ResultType.TF_RESULT:
                self.tf_meet_info[int(meet_id)] = meet

    def parse_results(self, result_type, result_data):
        """
        Parses XC/TF results from athlete bio data

        :param result_type: type of results being parsed
        :type result_type: ResultType
        :param result_data: result data
        :type result_data: list
        """
        if result_type == ResultType.XC_RESULT:
            self.xc_results = []
        elif result_type == ResultType.TF_RESULT:
            self.tf_results = []

        for item in result_data:

            if result_type == ResultType.XC_RESULT:
                xc_result = XCResult()
                xc_result.populate_from_dict(item)
                self.xc_results.append(xc_result)

            elif result_type == ResultType.TF_RESULT:
                tf_result = TFResult()
                tf_result.populate_from_dict(item)
                self.tf_results.append(tf_result)

    def format_results(self, result_type):  # pragma: no cover
        """
        Formats XC/TF results for this athlete

        :param result_type: type of results to format
        :type result_type: ResultType
        :return: formatted string in table format
        :rtype: string
        """
        table_data = [["Date", "Meet", "Distance", "Pl", "Time", "PR", "SB"]]

        if result_type == ResultType.XC_RESULT:
            data_to_format = self.xc_results
        else:
            data_to_format = self.tf_results

        for result in data_to_format:

            # mark if this row is a PR
            pr_str = ""
            if result.personal_best:
                pr_str = "Y"

            # mark if this row is a SB
            sb_str = ""
            if result.season_best:
                sb_str = "Y"

            # get meet info
            meet_name = ""
            if result.meet_id in self.xc_meet_info.keys():
                meet_name = self.xc_meet_info[result.meet_id].meet_name
            elif result.meet_id in self.tf_meet_info.keys():
                meet_name = self.tf_meet_info[result.meet_id].meet_name

            distance = ""

            if result.type == ResultType.XC_RESULT:
                distance = result.distance
            elif result.type == ResultType.TF_RESULT:
                distance = result.distance

            date = ""
            if result.datetime is not None:
                date = result.datetime.strftime("%m/%d/%Y")

            # new row in the table
            table_data.append(
                [
                    date,
                    meet_name,
                    distance,
                    result.place,
                    result.time,
                    pr_str,
                    sb_str,
                ]
            )

        return tabulate(table_data, headers="firstrow")

    def output_to_json(self, output_dir):
        """
        Outputs the athlete's data to a JSON file

        :param output_dir: path to output directory
        :type output_dir: string
        """

        # output separate files for XC and TF
        for result_type in ResultType:
            file_path = os.path.join(
                output_dir,
                "{}_{}_{}.json".format(
                    self.last_name.lower(),
                    self.first_name.lower(),
                    result_type.get_short_name(),
                ),
            )

            with open(file_path, "w") as outfile:
                outfile.write(json.dumps(self.raw_json_data[result_type]))

    def output_to_csv(self, output_dir):
        """
        Outputs the athlete's data to a CSV file

        :param output_dir: path to output directory
        :type output_dir: string
        """

        # output file is lastname_firstname.csv
        output_file = os.path.join(
            output_dir,
            "{}_{}.csv".format(self.last_name.lower(), self.first_name.lower()),
        )

        header = ["Sport", "Date", "Meet", "Distance", "Pl", "Time", "PR", "SB"]

        results_lists = [self.xc_results, self.tf_results]
        results_labels = ["XC", "TF"]

        # start writing
        with open(output_file, "w") as outfile:
            outfile.write(",".join(header) + "\n")

            for i in range(len(results_lists)):
                results_list = results_lists[i]
                results_label = results_labels[i]

                for result in results_list:
                    date = ""
                    if result.datetime is not None:
                        date = result.datetime.strftime("%m/%d/%Y")

                    # mark if this row is a PR
                    pr_str = ""
                    if result.personal_best:
                        pr_str = "Y"

                    # mark if this row is a SB
                    sb_str = ""
                    if result.season_best:
                        sb_str = "Y"

                    # get meet info
                    meet_name = ""
                    if result.meet_id in self.xc_meet_info.keys():
                        meet_name = self.xc_meet_info[result.meet_id].meet_name
                    elif result.meet_id in self.tf_meet_info.keys():
                        meet_name = self.tf_meet_info[result.meet_id].meet_name

                    # output the data
                    line = "{},{},{},{},{},{},{},{}\n".format(
                        results_label,
                        date,
                        meet_name,
                        result.distance,
                        result.place,
                        result.time,
                        pr_str,
                        sb_str,
                    )
                    outfile.write(line)

    def output_to_file(self, output_dir, file_format="csv"):
        """
        Outputs the athlete's data to a file

        :param output_dir: path to output directory
        :type output_dir: string
        :param file_format: output file format
        :type file_format: string
        """

        valid_file_formats = ["csv", "json"]

        # ensure the input file format is valid
        if file_format not in valid_file_formats:
            raise RuntimeError(
                "Athlete::output_to_file - invalid file format: {}".format(file_format)
            )

        # create the directory if it doesn't exist
        if not os.path.exists(output_dir):  # pragma: no cover
            printc("Output directory does not exist; creating it now", Font.Bold)
            os.makedirs(output_dir)
            printc("{} created".format(output_dir), Font.Green)

        if file_format == "json":
            self.output_to_json(output_dir)
        else:
            self.output_to_csv(output_dir)


if __name__ == "__main__":  # pragma: no cover

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-i",
        "--id",
        help="athlete ID on athletic.net",
        dest="athlete_id",
        default=ATHLETE_ID_ERIC,
        # default=ATHLETE_ID_GRIFF,
    )

    parser.add_argument("-o", "--output", help="path to desired output directory")

    # output file format options
    format_options = ["csv", "json"]
    parser.add_argument(
        "-f",
        "--format",
        help="output file format",
        choices=format_options,
        default=format_options[0],
    )

    args = parser.parse_args()

    # initialize the athlete object
    a = Athlete(args.athlete_id)
    a.fetch_data(ResultType.XC_RESULT)
    a.fetch_data(ResultType.TF_RESULT)

    # if no output file is desired, print data to the console
    if args.output is None:
        formatted_xc_results = a.format_results(ResultType.XC_RESULT)
        line_length = len(formatted_xc_results.split("\n")[1])

        print()
        print("-" * line_length)
        print("{} XC Results".format(a.full_name).center(line_length))
        print("-" * line_length)
        print(formatted_xc_results + "\n")

        formatted_tf_results = a.format_results(ResultType.TF_RESULT)
        line_length = len(formatted_tf_results.split("\n")[1])

        print()
        print("-" * line_length)
        print("{} TF Results".format(a.full_name).center(line_length))
        print("-" * line_length)
        print(formatted_tf_results + "\n")

    else:
        output_dir = os.path.abspath(args.output)
        a.output_to_file(output_dir, args.format)
