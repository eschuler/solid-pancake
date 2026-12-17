import os
import unittest

from datetime import datetime

# local imports
from meet import Meet, MeetLocation
from result import ResultType
from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW


class TestMeet(unittest.TestCase):

    @classmethod
    def setUpClass(self):

        # 7202 - MD XC States 2007
        self.meet_id1 = 7202

        # 620556 - EE/Gator Invite 2026
        self.meet_id2 = 620556

        self.xc_states_2007 = Meet(self.meet_id1)
        self.ee_gator_2026 = Meet(self.meet_id2)

        self.http_session = Session()
        self.http_session.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

    def test_init(self):

        # test bad inputs
        self.assertRaises(TypeError, Meet, None)
        self.assertRaises(TypeError, Meet, -1)
        self.assertRaises(TypeError, Meet, "")
        self.assertRaises(TypeError, MeetLocation, None)
        self.assertRaises(TypeError, MeetLocation, -1)
        self.assertRaises(TypeError, MeetLocation, "")

        # test good inputs
        self.assertEqual(self.xc_states_2007.meet_id, self.meet_id1)
        self.assertEqual(self.ee_gator_2026.meet_id, self.meet_id2)

    def test_fetch(self):

        # test bad inputs
        self.assertRaises(TypeError, self.xc_states_2007.fetch_data, None, None)
        self.assertRaises(
            TypeError, self.xc_states_2007.fetch_data, None, ResultType.XC_RESULT
        )
        self.assertRaises(
            TypeError, self.xc_states_2007.fetch_data, 1234, ResultType.XC_RESULT
        )
        self.assertRaises(
            TypeError, self.xc_states_2007.fetch_data, self.http_session, None
        )

        # test good inputs

        self.xc_states_2007.fetch_data(self.http_session, ResultType.XC_RESULT)
        self.assertEqual(self.xc_states_2007.meet_id, self.meet_id1)
        self.assertEqual(
            self.xc_states_2007.meet_name,
            "2007 Maryland State Cross Country Championships",
        )
        self.assertEqual(self.xc_states_2007.season_id, 2007)
        self.assertEqual(self.xc_states_2007.owner_id, 22651)
        self.assertEqual(self.xc_states_2007.meet_datetime, datetime(2007, 11, 10))
        self.assertEqual(self.xc_states_2007.start_datetime, datetime(2007, 11, 10))
        self.assertEqual(self.xc_states_2007.end_datetime, datetime(2007, 11, 10))
        self.assertEqual(self.xc_states_2007.location.id, 1805)
        self.assertEqual(self.xc_states_2007.location.name, "Hereford HS")
        self.assertEqual(self.xc_states_2007.location.address, "17301 York Road")
        self.assertEqual(self.xc_states_2007.location.city, "Parkton")
        self.assertEqual(self.xc_states_2007.location.state, "MD")
        self.assertEqual(self.xc_states_2007.location.zip_code, 21120)
        self.assertEqual(self.xc_states_2007.location.lat, 39.5993623)
        self.assertEqual(self.xc_states_2007.location.lon, -76.6590156)

        self.ee_gator_2026.fetch_data(self.http_session, ResultType.TF_RESULT)
        self.assertEqual(self.ee_gator_2026.meet_id, self.meet_id2)
        self.assertEqual(
            self.ee_gator_2026.meet_name, "2026 Emerging Elite & Gator Invitational"
        )
        self.assertEqual(self.ee_gator_2026.season_id, 2026)
        self.assertEqual(self.ee_gator_2026.owner_id, 82053)
        self.assertEqual(self.ee_gator_2026.meet_datetime, datetime(2026, 4, 26))
        self.assertEqual(self.ee_gator_2026.start_datetime, datetime(2026, 4, 24))
        self.assertEqual(self.ee_gator_2026.end_datetime, datetime(2026, 4, 25))
        self.assertEqual(self.ee_gator_2026.location.id, 73678)
        self.assertEqual(self.ee_gator_2026.location.name, "Reservoir HS")
        self.assertEqual(
            self.ee_gator_2026.location.address, "11550 Sccaggsville Road"
        )  # sic - typo on athletic.net
        self.assertEqual(self.ee_gator_2026.location.city, "Fulton")
        self.assertEqual(self.ee_gator_2026.location.state, "MD")
        self.assertEqual(self.ee_gator_2026.location.zip_code, 20759)
        self.assertEqual(self.ee_gator_2026.location.lat, 39.1517279)
        self.assertEqual(self.ee_gator_2026.location.lon, -76.913347)

        # output to file
        this_dir = os.path.dirname(os.path.abspath(__file__))
        temp_dir = os.path.join(this_dir, "temp-outputs/meets")
        if not os.path.exists(temp_dir):  # pragma: no cover
            os.mkdir(temp_dir)

        for meet in [self.xc_states_2007, self.ee_gator_2026]:
            meet.output_to_json(temp_dir)
            self.assertTrue(
                os.path.exists(
                    os.path.join(
                        temp_dir,
                        "{}_{}.json".format(
                            meet.meet_id, meet.meet_name.replace(" ", "_").lower()
                        ),
                    )
                )
            )

        # test previous meet ID
        self.assertEqual(self.xc_states_2007.get_previous_meet_id(), -1)
        self.assertEqual(self.ee_gator_2026.get_previous_meet_id(), 577808)

        # test meet history
        ee_gator_history = self.ee_gator_2026.get_meet_history(self.http_session)
        self.assertEqual(ee_gator_history[0].meet_id, 577808)
        self.assertEqual(ee_gator_history[1].meet_id, 521495)

    def test_output_to_json(self):

        # test bad inputs
        self.assertRaises(TypeError, self.xc_states_2007.output_to_json, None)
        self.assertRaises(TypeError, self.xc_states_2007.output_to_json, 1234)
