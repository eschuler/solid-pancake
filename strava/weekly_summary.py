#!/usr/bin/env python

import argparse
import json
import math
import os
import sys

from csv import DictWriter
from datetime import datetime, timedelta
from tabulate import tabulate

# local imports
from conversions import meters_to_miles, seconds_to_time_string

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)
base_dir = os.path.join(this_dir, "data")


def parse_args():  # pragma: no cover
    """
    Parses command line arguments

    :return: parsed arguments
    :rtype: argparse.namespace
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-d", "--data", help="path to athlete data directory", required=True
    )
    parser.add_argument(
        "-o", "--output", help="path to desired output file", required=False
    )
    return parser.parse_args()


def read_activity_data(data_path):
    """
    Reads activity data

    :param data_path: path to activity files
    :type data_path: string
    """
    activity_data = []

    # read each file
    for f in os.listdir(data_path):
        curr_json = {}

        with open(os.path.join(data_path, f), "r") as infile:
            curr_json = json.load(infile)

        # only concerned about runs
        if curr_json["sport_type"] != "Run":
            continue

        # fromisoformat changed acceptable inputs in version 3.11
        minor_version = sys.version_info.minor

        if minor_version < 11:  # pragma: no cover
            # remove the trailing "Z"
            curr_json["start_date"] = curr_json["start_date"][:-1]

        activity_data.append(curr_json)

    # sort data by date
    activity_data = sorted(activity_data, key=lambda x: x["start_date"])

    return activity_data


def bin_by_week(activity_data):
    """
    Bins data by week

    :param activity_data: activity data
    :type activity_data: dict
    :return: summarized activity data
    :rtype: list
    """

    # first and last activities
    first_activity = datetime.fromisoformat(activity_data[0]["start_date"])
    last_activity = datetime.fromisoformat(activity_data[-1]["start_date"])

    # get first Monday to mark the start of the first week
    curr_monday = first_activity - timedelta(days=first_activity.weekday())
    curr_monday = datetime(
        curr_monday.year,
        curr_monday.month,
        curr_monday.day,
        0,
        0,
        0,
        0,
        curr_monday.tzinfo,
    )
    next_monday = curr_monday + timedelta(weeks=1)

    # index for current activity being processed
    activity_idx = 0

    curr_activity_date = datetime.fromisoformat(
        activity_data[activity_idx]["start_date"]
    )

    # track these variables per week
    curr_week_distance = 0
    curr_week_longest = 0
    curr_week_elapsed_time = 0

    table_data = [["Week Of", "Total Distance", "Longest Run", "Average Pace"]]

    while curr_monday < last_activity:

        # iterate through activities until one that is no longer in the current week
        while curr_activity_date < next_monday:

            # get data for current activity and combine with the rest of the week
            curr_activity = activity_data[activity_idx]
            curr_week_distance += curr_activity["distance"]
            curr_week_longest = max(curr_week_longest, curr_activity["distance"])
            curr_week_elapsed_time += curr_activity["moving_time"]
            activity_idx += 1

            # if we've reached the end of all activities, exit the loop
            if activity_idx >= len(activity_data):
                break

            curr_activity_date = datetime.fromisoformat(
                activity_data[activity_idx]["start_date"]
            )

        # convert to miles
        curr_week_distance_miles = meters_to_miles(curr_week_distance)

        # calculate average pace and format it
        avg_pace = 0
        if curr_week_distance > 0:
            avg_pace = math.floor(curr_week_elapsed_time / curr_week_distance_miles)
        avg_pace = seconds_to_time_string(avg_pace)

        # store data for current week
        table_data.append(
            [
                curr_monday.strftime("%Y-%m-%d"),
                curr_week_distance_miles,
                meters_to_miles(curr_week_longest),
                avg_pace,
            ]
        )

        # advance the week markers
        curr_monday += timedelta(weeks=1)
        next_monday += timedelta(weeks=1)

        # reset weekly data
        curr_week_distance = 0
        curr_week_longest = 0
        curr_week_elapsed_time = 0

    return table_data


if __name__ == "__main__":  # pragma: no cover

    args = parse_args()
    data_path = os.path.abspath(args.data)

    if not os.path.exists(data_path):
        print("Could not find data dir!" + data_path)
        exit(1)

    # setup output directory
    if args.output is not None:
        output_file_path = os.path.abspath(args.output)
        output_dir = os.path.dirname(output_file_path)

        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    activity_data = read_activity_data(data_path)
    table_data = bin_by_week(activity_data)

    # output data
    if args.output is not None:

        with open(output_file_path, "w") as outfile:
            col_names = table_data[0]
            csv_writer = DictWriter(outfile, fieldnames=col_names)
            csv_writer.writeheader()
            num_cols = len(col_names)

            for row in table_data[1:]:
                row_data = {}
                for i in range(num_cols):
                    row_data[col_names[i]] = row[i]
                csv_writer.writerow(row_data)

    else:
        print(tabulate(table_data, headers="firstrow"))
        print()
