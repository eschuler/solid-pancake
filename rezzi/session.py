#!/usr/bin/env python3

################################################################################
# Contains functionality for a HTTP session
################################################################################

import json
import os
import requests

import generate_env

from env import ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW
this_file = os.path.abspath(__file__)
env_file = os.path.join(os.path.dirname(this_file), "env.py")

if ATHLETIC_NET_EMAIL == "":
    print("\nError! athletic.net login email has not been defined in {}\n".format(env_file))
    exit(1)

if ATHLETIC_NET_PW == "":
    print("\nError! athletic.net password has not been defined in {}\n".format(env_file))
    exit(1)

# base URL for athletic.net HTTP requests
BASE_URL = "https://www.athletic.net/api/v1/"

# base HTTP request headers
HEADERS = {
     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:157.0) Gecko/20100101 Firefox/157.0",
}

# API endpoint for login authentication
LOGIN_URL =  BASE_URL + "Account/Login"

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
        """
        #print(session.cookies.get_dict())a
       
        login_data = {
            "e": email,
            "pw": password,
        }

        response = self.s.post(LOGIN_URL, json=login_data)
        #print(response)
        #print(response.text)
    
        json_data = json.loads(response.text)
        if json_data["Status"] == "Failure":
            print("Could not authenticate with athletic.net!")
            print(response.text)
            #exit(1)
        
        #print(session.cookies.get_dict())

    def get_cookies(self):
        """
        Gets current cookies

        :return: dictionary of cookies
        :rtype: dict
        """
        return self.s.cookies.get_dict()


if __name__ == "__main__":
    
    s = Session()
    s.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)
    
