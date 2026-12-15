#!/usr/bin/env python3

import copy
import os

# local imports
from season_best import SeasonBest
from session import Session
from utils.athletic import BASE_URL

# API endpoint for athlete data
SEASON_BEST_URL = BASE_URL + "TeamHome/GetFullSeasonTeam"
athlete_params = {
    "teamId": 0,
    "seasonId": 0,
}


class TFSeasonBest(SeasonBest):
    """
    Contains functionality to interact with the GetSeasonBest athletic.net API endpoint

    :param team_id: team ID number
    :type team_id: int
    :param season: season (4 digit year)
    :type season: int
    :param is_outdoor: True if the user wants outdoor season results; False for indoor
    :type is_outdoor: bool
    """

    def __init__(self, team_id, season, is_outdoor=True):
        """
        Constructor
        """
        super().__init__(team_id, season)

        self.is_outdoor = is_outdoor
        self.json_file_name = "tf_season_bests_{}_{}.json".format(self.team_id, season)

    def fetch_data(self, http_session):
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: Session
        """

        params = copy.deepcopy(athlete_params)
        params["teamId"] = self.team_id

        # indoor has a leading 1
        prefix = ""
        if not self.is_outdoor:
            prefix = "1"

        params["seasonId"] = "{}{}".format(prefix, self.season)

        return super().__internal_fetch_data__(http_session, SEASON_BEST_URL, params)

    def get_unique_events(self):
        """
        Gets unique event names in the data

        :return: list of event names
        :rtype: list of strings
        """
        unique_events = {}

        for result in self.raw_json_data["data"]["athleteResults"]:
            curr_event = result["Event"]

            if curr_event not in unique_events.keys():
                unique_events[curr_event] = 0

            unique_events[curr_event] += 1

        return list(unique_events.keys())

    def get_athletes(self):
        """
        Gets list of athletes from the data

        :return: list of athlete data
        :rtype: list of Athlete
        """
        return super().get_athletes(self.raw_json_data["data"]["athleteResults"])


if __name__ == "__main__":  # pragma: no cover

    team_id = 19911
    data_dir = os.path.expanduser("~/data/tf_season_best/{}/".format(team_id))

    for season in [2011, 2026]:
        print(season)
        tfsb = TFSeasonBest(19911, season)

        cached_file = os.path.join(data_dir, tfsb.json_file_name)

        if os.path.exists(cached_file):
            print("Loading JSON from " + cached_file)
            tfsb.load_from_file(cached_file)
        else:
            print("Fetching data from athletic.net")
            http_session = Session()
            tfsb.fetch_data(http_session)
            tfsb.output_to_file(data_dir)

        # events = tfsb.get_unique_events()
        # for e in events:
        #    print(e)

        athletes = tfsb.get_athletes()
        for a in athletes:
            print(a.full_name)

        print()
