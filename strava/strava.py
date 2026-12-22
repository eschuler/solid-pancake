#!/usr/bin/env python

import os
import math

from tabulate import tabulate

from stravalib import Client
from stravalib import exc

# local imports
from code_to_token import (
    exchange_code_for_token,
    get_code_from_redirect_url,
    prompt_user_for_code,
)
from conversions import meters_to_miles, seconds_to_time_string
from utils import read_tokens_file, write_tokens_file

from env import STRAVA_CLIENT_ID, STRAVA_CLIENT_SECRET

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)
env_py = os.path.join(this_dir, "env.py")
tokens_file = os.path.join(this_dir, "tokens.json")

if STRAVA_CLIENT_ID == "" or STRAVA_CLIENT_SECRET == "":
    raise RuntimeError(
        "STRAVA_CLIENT_* variable is not set! Populate them in " + env_py
    )

client = Client()

athletes = ["Eric Schuler"]

all_token_data = read_tokens_file()
update_tokens_file = False

for athlete_name in athletes:
    if athlete_name not in all_token_data.keys():
        redirect_url = prompt_user_for_code(athlete_name)
        code = get_code_from_redirect_url(redirect_url)
        user_token_data = exchange_code_for_token(code)

        if len(user_token_data) == 0:
            continue

        all_token_data[athlete_name] = user_token_data

        update_tokens_file = True

    else:
        user_token_data = all_token_data[athlete_name]

    refresh_token = user_token_data["refresh_token"]

    try:
        refresh_response = client.refresh_access_token(
            client_id=STRAVA_CLIENT_ID,
            client_secret=STRAVA_CLIENT_SECRET,
            refresh_token=refresh_token,
        )

    except exc.Fault:
        print("Unable to refresh tokens for {}".format(athlete_name))

        # remove athlete token data
        all_token_data.pop(athlete_name)
        update_tokens_file = True

        # no further processing on this athlete
        continue

    if user_token_data != refresh_response:
        print("Refreshed tokens for " + athlete_name)
        all_token_data[athlete_name] = refresh_response
        user_token_data = refresh_response
        update_tokens_file = True

    # print()
    # print(client.get_athlete())

    table_data = [
        [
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
    for item in client.get_activities(limit=10):
        start_date = item.start_date_local.strftime("%m/%d/%Y")
        start_time = item.start_date_local.strftime("%H:%M:%S")
        distance = meters_to_miles(item.distance)
        elapsed_time = seconds_to_time_string(item.elapsed_time)
        pace = seconds_to_time_string(math.floor(item.elapsed_time / distance))
        moving_time = seconds_to_time_string(item.moving_time)
        stoppage_time = seconds_to_time_string(item.elapsed_time - item.moving_time)

        table_data.append(
            [
                start_date,
                start_time,
                distance,
                elapsed_time,
                pace,
                moving_time,
                stoppage_time,
            ]
        )

    print(tabulate(table_data, headers="firstrow") + "\n")

if update_tokens_file:
    print("Updating tokens file")
    write_tokens_file(all_token_data)
