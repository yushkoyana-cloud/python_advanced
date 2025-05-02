import datetime
import unittest
from datetime import timedelta
from freezegun import freeze_time

from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app, GREETINGS


def _get_weekday():
    current_day = datetime.datetime.today().weekday()
    return GREETINGS[current_day]


class TestMaxNumberApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        self.app = app.test_client()
        self.base_url: str = "/hello-world/"


    @staticmethod

    def now_with_offset(offset: int, now: datetime.datetime) -> datetime:
        return now + timedelta(days=offset)


    def test_can_get_correct_username_with_weekdate(self):
        username: str = "username"
        response = self.app.get(self.base_url + username)
        response_text: str = response.data.decode()
        self.assertIn(username, response_text)


    def test_can_get_correct_weekdate(self):
        username: str = "username"
        for i in range(0, 7):
            date: datetime = self.now_with_offset(i, datetime.datetime.now())
            weekday: int = date.weekday()
            with self.subTest(i=i), freeze_time(date):
                response = self.app.get(self.base_url + username)
                response_text: str = response.data.decode()
                self.assertIn(GREETINGS[weekday], response_text)




