#!/usr/bin/env python

import json
import json2parquet
import math
import os
import pandas

# local imports
from activity import workout_type_int_to_enum
from client import get_authenticated_client
from conversions import (
    datetime_str_to_date,
    datetime_str_to_time,
    meters_to_miles,
    seconds_to_time_string,
)

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)

athletes = ["Eric Schuler"]

base_data_dir = os.path.join(this_dir, "data/")
raw_data_dir = os.path.join(base_data_dir, "raw")
processed_data_dir = os.path.join(base_data_dir, "processed")

print()

for athlete_name in athletes:
    client = get_authenticated_client(athlete_name)

    if client is None:
        continue

    # determine data dir for this athlete
    athlete_data = client.get_athlete()

    athlete_parquet_file_name = "{}_{}_{}.parquet".format(
        athlete_data.id,
        athlete_data.lastname.lower(),
        athlete_data.firstname.lower(),
    )

    athlete_parquet_file_raw = os.path.join(raw_data_dir, athlete_parquet_file_name)
    athlete_parquet_file_processed = os.path.join(
        processed_data_dir, athlete_parquet_file_name
    )

    cols = [
        "id",
        "sport_type",
        "workout_type",
        "workout_type_enum",
        "manual",
        "start_date_local",
        "start_time_local",
        "distance",
        "moving_time",
        "pace",
        "elapsed_time",
        "stoppage_time",
        "start_latlng",
        "end_latlng",
    ]

    print("Processing athlete " + athlete_name)

    if not os.path.exists(athlete_parquet_file_raw):

        all_json_data = []

        # get all activity data
        for item in client.get_activities():
            all_json_data.append(json.loads(item.json()))

        # create a parquet object and save to a file
        parquet_obj = json2parquet.ingest_data(all_json_data)
        df = parquet_obj.to_pandas()
        df.to_parquet(athlete_parquet_file_raw, index=False)
        print("Saved to {}".format(athlete_parquet_file_raw))
        print()

    else:
        print("Reading in " + athlete_parquet_file_raw)
        df = pandas.read_parquet(athlete_parquet_file_raw)

        # get the latest activity
        df.sort_values("start_date", ascending=False, inplace=True)

        # get all activities since the latest one stored
        new_activities = []
        for activity in client.get_activities(after=df.iloc[0]["start_date"]):
            new_activities.append(json.loads(activity.json()))

        print(
            "# new activities since {}: {}".format(
                df.iloc[0]["start_date"], len(new_activities)
            )
        )

        # update the raw table if there were any new activities
        if len(new_activities) > 0:
            parquet_obj = json2parquet.ingest_data(new_activities)
            new_activities_df = parquet_obj.to_pandas()

            # combine new activities with existing table
            df = pandas.concat([new_activities_df, df])

            # overwrite the raw data with the updated table
            df.to_parquet(athlete_parquet_file_raw, index=False)
            print("Updated {}".format(athlete_parquet_file_raw))
            print()

    print(df.columns)

    # do some data processing on the data

    # convert distance to miles
    df["distance"] = df["distance"].apply(meters_to_miles)

    # convert workout type to enum
    df["workout_type_enum"] = df["workout_type"].apply(workout_type_int_to_enum)

    # split start datetime into date and time
    df["start_time_local"] = df["start_date_local"].apply(datetime_str_to_time)
    df["start_date_local"] = df["start_date_local"].apply(datetime_str_to_date)

    # calculate stoppage time
    df["stoppage_time"] = df["elapsed_time"] - df["moving_time"]
    df["stoppage_time"] = df["stoppage_time"].apply(seconds_to_time_string)

    # calculate average pace
    df["pace"] = df["moving_time"] / df["distance"]
    df["pace"] = df["pace"].apply(math.floor)
    df["pace"] = df["pace"].apply(seconds_to_time_string)

    # format times
    df["elapsed_time"] = df["elapsed_time"].apply(seconds_to_time_string)
    df["moving_time"] = df["moving_time"].apply(seconds_to_time_string)

    # output processed data
    print("{}\n".format(df[cols].iloc[20:50]))
    df.to_parquet(athlete_parquet_file_processed, index=False)
