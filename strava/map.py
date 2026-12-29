
# local imports


class Map:
    """
    Represents a strava activity map

    :param json_data: JSON activity data
    :type json_data: dict
    """

    def __init__(self, json_data):
        """
        Constructor
        """

        self.id = json_data["id"]

        self.polyline = json_data["polyline"]
        self.summary_polyline = json_data["summary_polyline"]

