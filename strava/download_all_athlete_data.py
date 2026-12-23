#!/usr/bin/env python

import os
import math

from tabulate import tabulate

# local imports
from client import get_authenticated_client
from conversions import meters_to_miles, seconds_to_time_string

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)

athletes = ["Eric Schuler"]

base_data_dir = os.path.join(this_dir, "data")

for athlete_name in athletes:
    client = get_authenticated_client(athlete_name)

    if client is None:
        continue

    # determine data dir for this athlete
    athlete_data = client.get_athlete()
    athlete_data_dir = os.path.join(
        base_data_dir,
        "{}_{}_{}".format(
            athlete_data.id,
            athlete_data.lastname.lower(),
            athlete_data.firstname.lower(),
        ),
    )

    # create the data dir if it doesn't exist
    if not os.path.exists(athlete_data_dir):
        os.makedirs(athlete_data_dir)

    # header for table to stdout
    table_data = [
        [
            "ID",
            "Start Date",
            "Start Time",
            "Distance (M)",
            "Elapsed Time",
            "Pace",
            "Moving Time",
            "Stoppage Time",
        ]
    ]

    print()

    # get all activity data
    for item in client.get_activities():

        # output file for this activity
        act_file_name = "{}_{}.json".format(
            item.id, item.start_date_local.strftime("%Y%m%d_%H%M%S")
        )

        act_file_path = os.path.join(athlete_data_dir, act_file_name)

        # write to the JSON file if it doesn't exist
        if not os.path.exists(act_file_path):
            with open(act_file_path, "w") as outfile:
                outfile.write(item.json())

        # convert data into the desired print format
        start_date = item.start_date_local.strftime("%m/%d/%Y")
        start_time = item.start_date_local.strftime("%H:%M:%S")
        distance = meters_to_miles(item.distance)
        elapsed_time = seconds_to_time_string(item.elapsed_time)
        pace = seconds_to_time_string(math.floor(item.elapsed_time / distance))
        moving_time = seconds_to_time_string(item.moving_time)
        stoppage_time = seconds_to_time_string(item.elapsed_time - item.moving_time)

        # store data for printing
        table_data.append(
            [
                item.id,
                start_date,
                start_time,
                distance,
                elapsed_time,
                pace,
                moving_time,
                stoppage_time,
            ]
        )

    # print the table of activity data
    print(tabulate(table_data, headers="firstrow") + "\n")
