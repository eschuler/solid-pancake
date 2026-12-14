#!/usr/bin/env python3

import copy
import os

# local imports
from distance import XCDistance
from season_best import SeasonBest
from utils.athletic import BASE_URL
from utils.conversions import MILES_TO_METERS

# API endpoint for athlete data
SEASON_BEST_URL = BASE_URL + "TeamHome/GetSeasonBest"
athlete_params = {
    "teamId": 0,
    "seasonId": 0,
}


class XCSeasonBest(SeasonBest):
    """
    Contains functionality to interact with the GetSeasonBest athletic.net API endpoint

    :param team_id: team ID number
    :type team_id: int
    :param season: season (4 digit year)
    :type season: int
    """

    def __init__(self, team_id, season):
        """
        Constructor
        """
        super().__init__(team_id, season)

        self.json_file_name = "xc_season_bests_{}_{}.json".format(self.team_id, season)

    def fetch_data(self, http_session):
        """
        Fetches data from athletic.net

        :param http_session: HTTP session
        :type http_session: Session
        """

        params = copy.deepcopy(athlete_params)
        params["teamId"] = self.team_id
        params["seasonId"] = self.season

        super().__internal_fetch_data__(http_session, SEASON_BEST_URL, params)

    def get_unique_distances(self):
        """
        Gets unique distances in the data

        :return: list of distance enum values
        :rtype: list of XCDistance
        """
        unique_distances = {}

        for result in self.raw_json_data["results"]:
            curr_dist = result["Distance"]

            # convert distance value to meters
            if result["Units"] == "Miles":
                curr_dist = curr_dist * MILES_TO_METERS

            elif result["Units"] != "Meters":  # pragma: no cover
                raise RuntimeError(
                    "Unhandled distance unit: {}".format(result["Units"])
                )

            # convert distance to enum
            try:
                curr_dist_enum = XCDistance(int(curr_dist))
            except ValueError:  # pragma: no cover
                raise RuntimeError(
                    "Unhandled distance value: {} {}".format(
                        result["Distance"], result["Units"]
                    )
                )

            if curr_dist_enum not in unique_distances.keys():
                unique_distances[curr_dist_enum] = 0

            unique_distances[curr_dist_enum] += 1

        return list(unique_distances.keys())

    def get_athletes(self):
        """
        Gets list of athletes from the data

        :return: list of athlete data
        :rtype: list of Athlete
        """
        return super().get_athletes(self.raw_json_data["results"])


if __name__ == "__main__":  # pragma: no cover

    team_id = 19911
    data_dir = os.path.expanduser("~/data/xc_season_best/{}/".format(team_id))

    # for season in [2026, 2024, 2010]:
    for season in [2010, 2026]:
        print(season)
        xcsb = XCSeasonBest(19911, season)

        cached_file = os.path.join(data_dir, xcsb.json_file_name)

        if os.path.exists(cached_file):
            print("Loading JSON from " + cached_file)
            xcsb.load_from_file(cached_file)
        else:
            print("Fetching data from athletic.net")
            xcsb.fetch_data()
            xcsb.output_to_file(data_dir)

        athletes = xcsb.get_athletes()

        for a in athletes:
            print(a.full_name)

        print()
