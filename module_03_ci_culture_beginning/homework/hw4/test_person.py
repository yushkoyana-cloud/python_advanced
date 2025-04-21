import unittest
import datetime
from module_03_ci_culture_beginning.homework.hw4.person import Person

class TestPerson(unittest.TestCase):
    def setUp(self):
        self.person = Person(name="John Doe", year_of_birth=1990, address="123 Main St")

    def test_get_age(self):
        current_year = datetime.datetime.now().year
        expected_age = current_year - self.person.yob
        self.assertEqual(self.person.get_age(), expected_age)

    def test_get_name(self):
        self.assertEqual(self.person.get_name(), "John Doe")

    def test_set_name(self):
        self.person.set_name("Jane Doe")
        self.assertEqual(self.person.get_name(), "Jane Doe")

    def test_set_address(self):
        self.person.set_address("456 Elm St")
        self.assertEqual(self.person.get_address(), "456 Elm St")

    def test_get_address(self):
        self.assertEqual(self.person.get_address(), "123 Main St")

    def test_is_homeless(self):
        self.assertFalse(self.person.is_homeless())
        homeless_person = Person(name="Homeless", year_of_birth=2000)
        self.assertTrue(homeless_person.is_homeless())

