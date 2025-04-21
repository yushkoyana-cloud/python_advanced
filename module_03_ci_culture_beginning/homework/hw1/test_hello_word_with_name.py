import datetime
import unittest

from module_03_ci_culture_beginning.homework.hw1 import (app,)

day_to_word_map = {
            0: "Хорошего понедельника",
            1: "Хорошего вторника",
            2: "Хорошей среды",
            3: "Хорошего четверга",
            4: "Хорошей пятницы",
            5: "Хорошей субботы",
            6: "Хорошего воскресенья",
        }


def _get_weekday():
    current_day = datetime.datetime.today().weekday()
    return day_to_word_map[current_day]


class TestMaxNumberApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        self.app = app.test_client()
        self.base_url = "/hello-world/"

    def test_can_get_correct_weekday(self):
        username = "some"
        weekday = _get_weekday()
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertTrue(weekday in response_text)



