#!/usr/bin/env python

import os
import re

from stravalib import Client, exc

# local imports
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

REDIRECT_URL_REGEX = re.compile(
    r"localhost/authorization\?state=\&code=([A-Za-z0-9]+)\&scope=(.*)"
)


def prompt_user_for_code(athlete_name):
    """
    Prompts the user to perform the authentication process

    :param athlete_name: name of athlete to authenticate
    :type athlete_name: string
    :return: redirected URL with code
    :rtype: string
    """
    print(
        "\nYou need to generate a Strava code string for user {}".format(athlete_name)
    )

    url = client.authorization_url(
        client_id=STRAVA_CLIENT_ID,
        redirect_uri="http://localhost/authorization",
    )

    print("\nEnter the following URL into a web browser")
    print(url)

    print(
        "\nWhen you have authenticated, copy and paste the URL of the redirected page here:"
    )
    redirect_url = input("Redirect URL: ")

    return redirect_url


def get_code_from_redirect_url(redirect_url):
    """
    Extracts authentication code from the redirect URL

    :param redirect_url: redirect URL that results from strava authentication
    :type: redirect_url: string
    :return: authentication code
    :rtype: string
    """
    match_obj = REDIRECT_URL_REGEX.search(redirect_url)

    if match_obj is None:
        raise RuntimeError("Could not parse URL!")

    groups = match_obj.groups()

    if len(groups) < 2:
        raise RuntimeError("Not enough tokens from URL!")

    return groups[0]


def exchange_code_for_token(code):
    """
    Exchanges authentication code for tokens

    :param code: authentication code
    :type code: string
    :return: token data
    :rtype: dict
    """
    return_val = {}

    try:
        return_val = client.exchange_code_for_token(
            client_id=STRAVA_CLIENT_ID, client_secret=STRAVA_CLIENT_SECRET, code=code
        )

    except exc.Fault:
        print("Could not translate code to token! Most likely the code expired")

    return return_val
