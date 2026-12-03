#!/usr/bin/env python3

################################################################################
# Contains functionality for a HTTP session
################################################################################

import json
import os
import requests

# local imports
import generate_env
from env import ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW

# env.py file with athletic.net credentials
this_file = os.path.abspath(__file__)
env_file = os.path.join(os.path.dirname(this_file), "env.py")

# base URL for athletic.net HTTP requests
BASE_URL = "https://www.athletic.net/api/v1/"

# base HTTP request headers
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:157.0) Gecko/20100101 Firefox/157.0",
}

# API endpoint for login authentication
LOGIN_URL = BASE_URL + "Account/Login"


class Session:
    """
    Contains functionality for an HTTP session
    """

    def __init__(self):
        """
        Constructor
        """
        self.s = requests.Session()

    def authenticate(self, email, password):
        """
        Authenticates the session

        :param email: email address to use as the auntheticated user
        :type email: string
        :param password: password of the user
        :type password: string
        :return: HTTP response data
        :rtype: dict
        """
        login_data = {
            "e": email,
            "pw": password,
        }

        response = self.s.post(LOGIN_URL, json=login_data)

        json_data = json.loads(response.text)

        return json_data

    def get(self, url, params, headers):
        """
        Performs HTTP GET request

        :param url: URL to quety
        :type url: string
        :param params: HTTP request parameters
        :type params: dict
        :param headers: HTTP headers
        :type headers: dict
        :return: HTTP response
        :rtype: requests.models.Response
        """
        return self.s.get(url, params=params, headers=headers)

    def get_cookies(self):
        """
        Gets current cookies

        :return: dictionary of cookies
        :rtype: dict
        """
        return self.s.cookies.get_dict()


if __name__ == "__main__":  # pragma: no cover

    s = Session()
    s.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)
