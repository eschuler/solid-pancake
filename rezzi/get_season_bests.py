#!/usr/bin/env python3

import copy
import json
import os
import re
import requests
import time

from datetime import datetime
from enum import Enum
from operator import itemgetter
from tabulate import tabulate

BASE_URL = "https://www.athletic.net/api/v1/"

REZZI_TEAM_ID = 19911
ERIC_ATHLETE_ID = 746445
YEAR = 2026

# season best
SEASON_BEST_URL = BASE_URL + "TeamHome/GetSeasonBest"
SEASON_BEST_PARAMS = {
    "teamId": REZZI_TEAM_ID,
    "seasonId": YEAR,
}

# athlete data
ATHLETE_URL = BASE_URL + "AthleteBio/GetAthleteBioData"
athlete_params = {
    "athleteId": 0,
    "sport": "xc",
    "level": 4,
}

HEADERS = {
     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:157.0) Gecko/20100101 Firefox/157.0",
}

LOGIN_URL =  BASE_URL + "Account/Login"
LOGIN_DATA = {
    "e": "eric.schuler2@gmail.com",
    "pw": "",
}

this_file = os.path.abspath(__file__)
this_dir = os.path.dirname(this_file)

# authenticate
session = requests.Session()
    
def authenticate():
    #print(session.cookies.get_dict())
    response = session.post(LOGIN_URL, json=LOGIN_DATA)
    #print(response)
    #print(response.text)
    
    json_data = json.loads(response.text)
    if json_data["Status"] == "Failure":
        print("Could not authenticate with athletic.net!")
        exit(1)
        
    #print(session.cookies.get_dict())

class Gender(Enum):
    """
    Represents a gender
    """
    Male = 0
    Female = 1
    
class Grade(Enum):
    """
    Represents a high school grade
    """
    Freshman = 9
    Sophomore = 10
    Junior = 11
    Senior = 12
    
class Distance(Enum):
    """
    Represents a race distance
    """
    FiveK = 5000
    ThreeMile = 4828
    FourK = 4023
    TwoMile = 3218
    
    def __str__(self):
        if self == Distance.FiveK:
            return "5K"
        if self == Distance.ThreeMile:
            return "3M"
        if self == Distance.FourK:
            return "2.5M"
        if self == Distance.TwoMile:
            return "2M"
            
def meters_int_to_distance_enum(meters_int):
    """
    Converts an integer in meters to the distance enum
    
    :param meters_int:
    :type meters_int:
    :return: distance enum
    """
    
    if meters_int == 5000:
        return Distance.FiveK
        
    if meters_int == 4828:
        return Distance.ThreeMile
        
    if meters_int == 4023:
        return Distance.FourK
        
    if meters_int == 3218:
        return Distance.TwoMile

class Athlete:
    
    # def __init__(self, runner_id, first_name, last_name, gender):
        # """
        # Constructor
        
        # :param runner_id: athletic.net runner ID
        # :type runner_id: int
        # :param name: runner name
        # :type name: string
        # :param gender: runner gender
        # :type gender: Gender
        # """
        # self.runner_id = runner_id
        # self.name = "{} {}".format(first_name, last_name)
        
        # # handle nickname i.e. "Jonathan (JT)"
        # match_obj = re.match("([A-Z][a-z]*) \((.*)\)", first_name)
        # if match_obj is not None:
            # self.first_name = match_obj.groups()[0]
            # self.nick_name = match_obj.groups()[1]
        # else:
            # self.first_name = first_name
            
        # self.last_name = last_name
        # self.gender = gender
        # self.prs = {}
        
        # #self.fetch_prs()
    
    def __init__(self, json_data):
        """
        Constructor. Populates the object from athletic.net JSON data
        
        :param json_data: athletic.net JSON data from the GetAthleteBioData endpoint
        :type json_data: JSON string
        """
        self.runner_id = json_data["athlete"]["IDAthlete"]
        
        # handle nickname i.e. "Jonathan (JT)"
        match_obj = re.match("([A-Z][a-z]*) \((.*)\)", json_data["athlete"]["FirstName"])
        if match_obj is not None:
            self.first_name = match_obj.groups()[0]
            self.nick_name = match_obj.groups()[1]
        else:
            self.first_name = json_data["athlete"]["FirstName"]
            self.nick_name = None
            
        self.last_name = json_data["athlete"]["LastName"]
        
        if json_data["athlete"]["Gender"] == "M":
            self.gender = Gender.Male
        else:
            self.gender = Gender.Female
            
        # parse meet data
        self.meets = {}
        for meet_id_str in json_data["meets"]:
            meet_id_int = int(meet_id_str)
            meet_json = json_data["meets"][meet_id_str]
            self.meets[meet_id_int] = Meet(meet_id_int, meet_json["MeetName"], meet_json["EndDate"])
            
        # parse XC results data
        self.xc_results = []
        self.prs = {}
        for xc_result in json_data["resultsXC"]:
            self.xc_results.append(XCResult(xc_result))
            
            if xc_result["PersonalBest"]:
                self.prs[meters_int_to_distance_enum(xc_result["Distance"])] = xc_result["Result"]
        
    def get_first_name(self): return self.first_name
    def get_last_name(self): return self.last_name
    
    def get_name(self): 
        if self.nick_name is not None:
            return "{} {}".format(self.nick_name, self.last_name)
        return "{} {}".format(self.first_name, self.last_name)
        
    def fetch_latest_data(self):
        """
        Fetches latest athlete data from athletic.net
        
        :returns: JSON data or None if an error occurred
        """
        params = copy.deepcopy(athlete_params)
        params["athleteId"] = self.runner_id
    
        # query athletic.net
        response = session.get(ATHLETE_URL, params=params, headers=HEADERS)
    
        # if successful, return the JSON data
        if response.status_code == 200:
            return response.json()
            
        return None
        
    def fetch_prs(self):
        """
        Fetchs PRs from athletic.net
        """
        params = copy.deepcopy(athlete_params)
        params["athleteId"] = self.runner_id
    
        # query athletic.net
        response = session.get(ATHLETE_URL, params=params, headers=HEADERS)
    
        # if successful, return the JSON data
        if response.status_code == 200:
            json_data = response.json()
            
            for result in json_data["resultsXC"]:
                if result["PersonalBest"] == True:
                    if result["Distance"] == 5000:
                        self.prs[Distance.FiveK] = result["Result"]
                    elif result["Distance"] == 4828:
                        self.prs[Distance.ThreeMile] = result["Result"]
                    elif result["Distance"] == 4023:
                        self.prs[Distance.FourK] = result["Result"]
                    elif result["Distance"] == 3218:
                        self.prs[Distance.TwoMile] = result["Result"]
                        
    def display_prs(self):
        table_data = [["Distance", "Time"]]
        
        for dist in Distance:
            if dist in self.prs.keys():
                table_data.append(["{}".format(dist), self.prs[dist]])
                
        print(tabulate(table_data, headers="firstrow"))
        
    def display_race_history(self):
        table_data = [["Season", "Meet", "Date", "Distance", "Time"]]
        
        for xc_result in self.xc_results:
            
            meet_name = None
            meet_date = None
            
            if xc_result.meet_id in self.meets.keys():
                meet_name = self.meets[xc_result.meet_id].name
                meet_date = self.meets[xc_result.meet_id].date.strftime("%m/%d/%Y")
            
            table_data.append(
                [
                    xc_result.season, 
                    meet_name, 
                    meet_date, 
                    "{}".format(xc_result.distance), 
                    xc_result.time,
                ]
            )
                
        print(tabulate(table_data, headers="firstrow"))
        
    def __str__(self):
        
        if self.nick_name is None:
            full_name = "{} {}".format(self.first_name, self.last_name)
        else:
            full_name = "{} {}".format(self.nick_name, self.last_name)
            
        return "{} (#{}) {}".format(full_name, self.runner_id, self.gender.name)
        
class Meet():
    
    def __init__(self, meet_id, name, date):
        self.meet_id = meet_id
        self.name = name
        
        datetime_regex = re.compile("(\d\d\d\d)-(\d\d)-(\d\d)T\d\d:\d\d:\d\d")
        
        match_obj = datetime_regex.match(date)
        
        if match_obj is not None:
            groups = match_obj.groups()
            year = int(groups[0])
            month = int(groups[1])
            day = int(groups[2])
            self.date = datetime(year, month, day)
            
        else:
            raise RuntimeError("Could not parse date! " + date)
        
    def __str__(self):
        return "{} {}".format(self.name, self.date.strftme("%M/%D/%Y"))
        
    def __repr__(self):
        return self.__str__()
        
class XCResult():
    
    def __init__(self, json_data):
        """
        Constructor. Populates object from JSON data
        """
        self.result_id = json_data["IDResult"]
        self.athlete_id = json_data["AthleteID"]
        self.time = json_data["Result"]
        self.place = json_data["Place"]
        self.was_exhibition = json_data["Exhibition"]
        self.pr = json_data["PersonalBest"]
        self.sb = json_data["SeasonBest"]
        self.school_id = json_data["SchoolID"]
        self.distance = meters_int_to_distance_enum(json_data["Distance"])
        self.meet_id = json_data["MeetID"]
        self.season = json_data["SeasonID"]

def get_runner_data(runner_id):
    """
    Gets data for a given runner
    
    :param runner_id: ID number of runner to query
    :type runner_id: int
    :return: JSON data from athletic.net or None if an error occurred
    """
    params = copy.deepcopy(athlete_params)
    params["athleteId"] = runner_id
    
    # query athletic.net
    response = session.get(ATHLETE_URL, params=params, headers=HEADERS)
    
    # if successful, return the JSON data
    if response.status_code == 200:
        return response.json()
        
    print("An error occurred!")
    print(response.text)
    return None
    
def get_team_season_bests():
    """
    Gets team season best data 
    
    :return: JSON data from athletic.net or None if an error occurred
    """
    
    # query athletic.net
    response = session.get(SEASON_BEST_URL, params=SEASON_BEST_PARAMS, headers=HEADERS)
    
    # if successful, return the JSON data
    if response.status_code == 200:
        return response.json()
        
    print("An error occurred!")
    print(response.text)
    return None

if __name__ == "__main__":
    
    authenticate()
    
    test = "runner data"
    test = "team data"
    test = "save team data"
    test = "process json data"
    
    # test getting my runner data
    if test == "runner data":
        eric_runner_data = get_runner_data(ERIC_ATHLETE_ID)
    
        for xc_result in eric_runner_data["resultsXC"]:
            if xc_result["PersonalBest"]:
                print(xc_result)
                
    # test getting RHS team data
    elif test == "team data":
        team_data = get_team_season_bests()
        
        boys_5k = []
        boys_3m = []
        girls_5k = []
        girls_3m = []
        all_athletes = {}
        
        for result in team_data["results"]:
            #print(result.keys())
            
            curr_name = "{} {}".format(result["FirstName"], result["LastName"])
            curr_id = result["IDAthlete"]
            
            if result["GenderID"] == "M":
                curr_gender = Gender.Male
            elif result["GenderID"] == "F":
                curr_gender = Gender.Female
                
            curr_athlete = Athlete(curr_id, curr_name, curr_gender)
            #print(curr_athlete)
            
            if curr_id not in all_athletes.keys():
                all_athletes[curr_id] = curr_athlete
            
            #break
            
        print("# athletes = {}".format(len(all_athletes)))
        for curr_id in sorted(all_athletes.keys()):
            print(all_athletes[curr_id])
        
        # Celeste
        #print()
        #celeste = all_athletes[23635804]
        #print(celeste)
        #celeste.fetch_prs()
        #celeste.display_prs()
        
    elif test == "save team data":
        team_data = get_team_season_bests()
        
        outdir = os.path.join(this_dir, "json")
        if not os.path.exists(outdir):
            os.mkdir(outdir)
            
        processed_athlete_ids = {}
        
        for result in team_data["results"]:
            
            # temp
            if result["LastName"] != "Linera Feliciano":
                continue
                
            curr_id = result["IDAthlete"]
            
            # don't reprocess the same athlete
            if curr_id in processed_athlete_ids.keys():
                continue
            
            if result["GenderID"] == "M":
                curr_gender = Gender.Male
            elif result["GenderID"] == "F":
                curr_gender = Gender.Female
                
            curr_athlete = Athlete(curr_id, result["FirstName"], result["LastName"], curr_gender)
            print("Processing " + curr_athlete.name)
            json_data = curr_athlete.fetch_latest_data()
            #print(json_data)
            
            file_name = "{}_{}.json".format(
                curr_athlete.get_last_name().lower().replace(" ", "_"),
                curr_athlete.get_first_name().lower(),
            )
            
            with open(os.path.join(outdir, file_name), "w") as outfile:
                json.dump(json_data, outfile)
                
            processed_athlete_ids[curr_id] = True
                
            # don't throttle athletic.net
            time.sleep(1)
            
    elif test == "process json data":
        
        indir = os.path.join(this_dir, "json")
        
        all_prs_headers = [["Athlete", "5K PR"]]
        all_prs = []
        
        for f in os.listdir(indir):
            
            # testing - Griffin
            #if f != "ellinghaus_griffin.json":
            #    continue
            
            #print("Processing " + f)
            
            with open(os.path.join(indir, f)) as infile:
                json_data = json.load(infile)
                
            #print(json_data)
            if json_data is None:
                print("Could not parse!!!")
                continue
            curr_athlete = Athlete(json_data)
            
            # testing Josh
            #if curr_athlete.runner_id == 32952926:
            #    print("\n{}".format(curr_athlete))
            #    print("\nPRs:")
            #    curr_athlete.display_prs()
            #    print("\nRace History:")
            #    curr_athlete.display_race_history()
            
            pr_5k = None
            if Distance.FiveK in curr_athlete.prs.keys():
                pr_5k = curr_athlete.prs[Distance.FiveK]
                
            if pr_5k is not None:
                all_prs.append([curr_athlete.get_name(), pr_5k])
            #print("{} 5K PR: {}".format(curr_athlete.get_name(), pr_5k))
            #print(type(pr_5k))
            
            #break
            
        all_prs = sorted(all_prs, key=itemgetter(1))
            
        table_data = all_prs_headers + all_prs
        print("\nAll 5K PRs:\n" + tabulate(table_data, headers="firstrow"))
        
        
    