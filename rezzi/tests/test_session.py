import os
import shutil
import sys
import unittest

this_script = os.path.abspath(__file__)
this_dir = os.path.dirname(this_script)
upper_dir = os.path.dirname(this_dir)
sys.path.append(upper_dir)

from session import Session, ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW


class TestSesssion(unittest.TestCase):

    def test_clean_env(self):
        env_file_path = os.path.join(upper_dir, "env.py")
        temp_path = os.path.join(upper_dir, "temp_env.py")

        if os.path.exists(env_file_path):  # pragma: no cover
            shutil.move(env_file_path, temp_path)

        s = Session()
        s.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)

        if os.path.exists(temp_path):
            shutil.copy(temp_path, env_file_path)

    def test_init(self):
        s = Session()

        # no cookies should be present on session init
        cookies = s.get_cookies()
        self.assertEqual(len(cookies), 0)

        # test empty email and password
        auth_result = s.authenticate("", "")
        self.assertEqual(auth_result["Status"], "Failure")
        self.assertEqual(
            auth_result["Message"],
            "Login failed! Email and Password are both required.",
        )
        self.assertEqual(len(cookies), 0)

        # test empty password
        auth_result = s.authenticate(ATHLETIC_NET_EMAIL, "")
        self.assertEqual(auth_result["Status"], "Failure")
        self.assertEqual(
            auth_result["Message"],
            "Login failed! Email and Password are both required.",
        )
        self.assertEqual(len(cookies), 0)

        # test empty email
        auth_result = s.authenticate("", ATHLETIC_NET_PW)
        self.assertEqual(auth_result["Status"], "Failure")
        self.assertEqual(
            auth_result["Message"],
            "Login failed! Email and Password are both required.",
        )
        self.assertEqual(len(cookies), 0)

        # test invalid email
        auth_result = s.authenticate("foo", "bAdPaSsWoRd123!")
        self.assertEqual(auth_result["Status"], "Failure")
        self.assertEqual(auth_result["Message"], "Email or password is incorrect.")
        self.assertEqual(len(cookies), 0)

        # test successful login
        auth_result = s.authenticate(ATHLETIC_NET_EMAIL, ATHLETIC_NET_PW)
        self.assertEqual(auth_result["Status"], "Success")
        self.assertEqual(auth_result["Message"], "")

        cookies = s.get_cookies()
        self.assertEqual(len(cookies), 1)
        self.assertTrue(".AspNet.SharedCookie" in cookies.keys())
