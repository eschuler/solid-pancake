#!/usr/bin/env python

import os

from stravalib import Client
from stravalib import exc

# local imports
from code_to_token import (
    exchange_code_for_token,
    get_code_from_redirect_url,
    prompt_user_for_code,
)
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


def get_authenticated_client(athlete_name):
    """
    Gets an authenticated client to connect to the given athlete's data

    :param athlete_name: athlete to authenticate
    :type athlete_name: string
    :return: authenticated client if successful; None if not successful
    :rtype: stravalib.Client or None
    """

    client = Client()

    all_token_data = read_tokens_file()
    update_tokens_file = False

    if athlete_name not in all_token_data.keys():
        redirect_url = prompt_user_for_code(athlete_name)
        code = get_code_from_redirect_url(redirect_url)
        user_token_data = exchange_code_for_token(code)

        if len(user_token_data) == 0:
            return None

        all_token_data[athlete_name] = user_token_data

        update_tokens_file = True

    else:
        user_token_data = all_token_data[athlete_name]

    refresh_token = user_token_data["refresh_token"]

    # refresh the token if needed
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

    # see if the tokens file needs to be updated with a refreshed token
    if user_token_data != refresh_response:
        print("Refreshed tokens for " + athlete_name)
        all_token_data[athlete_name] = refresh_response
        user_token_data = refresh_response
        update_tokens_file = True

    # update the file if needed
    if update_tokens_file:
        print("Updating tokens file")
        write_tokens_file(all_token_data)

    return client
