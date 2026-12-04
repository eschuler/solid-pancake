from datetime import datetime


class Meet:
    """
    Contains XC/TF meet information
    """

    def __init__(self):
        """
        Constructor
        """
        self.meet_id = -1
        self.meet_name = ""
        self.meet_datetime = None

    def populate_from_dict(self, meet_data):
        """
        Populates the object from JSON data from an athletic.net GET request

        :param meet_data: meet data
        :type meet_data: dict
        """
        if "IDMeet" in meet_data.keys():
            self.meet_id = meet_data["IDMeet"]
        if "MeetName" in meet_data.keys():
            self.meet_name = meet_data["MeetName"]
        if "EndDate" in meet_data.keys():
            self.meet_datetime = datetime.fromisoformat(meet_data["EndDate"])

    def __str__(self):  # pragma: no cover
        """
        To string function

        :return: this meet info as a string
        :rtype: string
        """
        return "Meet[{}]: {} {}".format(
            self.meet_id, self.meet_name, self.meet_datetime.strftime("%m/%d/%Y")
        )

    def __repr__(self):  # pragma: no cover
        """
        Creates a string to represent this object

        :return: string representation of this object
        :rtype: string
        """
        return "[Meet {} on {} ({})]".format(
            self.meet_name, self.meet_datetime.strftime("%m/%d/%Y"), self.meet_id
        )
