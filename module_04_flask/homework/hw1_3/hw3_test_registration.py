"""
Тесты для эндпоинта /registration, проверяющие валидацию полей формы регистрации.
"""

import unittest
from module_04_flask.homework.hw1_3.hw1_registration import app

class TestApp(unittest.TestCase):

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config["WTF_CSRF_ENABLED"] = False
        self.app = app.test_client()
        self.base_url = '/registration'
        # Корректные данные для регистрации
        self.correct_fields = {
            'email': 'mail@mail.ru',
            'phone': 9506006000,
            'name': 'Artem',
            'address': 'My City',
            'index': 603600,
            'comment': 'Ok',
        }

    def test_path_registration(self):
        response = self.app.post(self.base_url, data=self.correct_fields)
        self.assertEqual(response.request.path, '/registration')

    def test_correct_registration(self):
        response = self.app.post(self.base_url, data=self.correct_fields)
        response_text = response.data.decode('utf-8')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Hello Artem welcome to our site!', response_text)

    def test_invalid_email(self):
        test_cases = [
            ('', 'This field is required.'),
            ('asasas.ru', 'Invalid email address.'),
            ('noatsign', 'Invalid email address.'),
            ('user@', 'Invalid email address.')
        ]

        for item, expected_msg in test_cases:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['email'] = item
                response = self.app.post(self.base_url, data=test_fields)
                response_text = response.data.decode('utf-8')
                self.assertNotEqual(response.status_code, 200)
                self.assertIn(expected_msg, response_text)

    def test_invalid_phone(self):
        test_cases = [
            ('', 'This field is required.'),
            (112, 'Number must be between 1000000000 and 99999999999.'),
            ('notanumber', 'Not a valid integer value'),
            (123456789012345, 'Number must be between 1000000000 and 99999999999.')
        ]

        for item, expected_msg in test_cases:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['phone'] = item
                response = self.app.post(self.base_url, data=test_fields)
                response_text = response.data.decode('utf-8')
                self.assertNotEqual(response.status_code, 200)
                self.assertIn(expected_msg, response_text)

    def test_valid_phone_formats(self):
        valid_numbers = [
            9503330455,
            89500770744,
            '9503330455'  # Строковое представление числа
        ]

        for item in valid_numbers:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['phone'] = item
                response = self.app.post(self.base_url, data=test_fields)
                self.assertEqual(response.status_code, 200)
                response_text = response.data.decode('utf-8')
                self.assertIn('Hello Artem welcome to our site!', response_text)

    def test_invalid_name(self):
        test_fields = self.correct_fields.copy()
        test_fields['name'] = ''
        response = self.app.post(self.base_url, data=test_fields)
        response_text = response.data.decode('utf-8')
        self.assertNotEqual(response.status_code, 200)
        self.assertIn('This field is required.', response_text)

    def test_invalid_address(self):
        test_fields = self.correct_fields.copy()
        test_fields['address'] = ''
        response = self.app.post(self.base_url, data=test_fields)
        response_text = response.data.decode('utf-8')
        self.assertNotEqual(response.status_code, 200)
        self.assertIn('This field is required.', response_text)

    def test_invalid_index(self):
        test_cases = [
            ('', 'This field is required.'),
            ('123abc', 'Not a valid integer value'),
            ('notanumber', 'Not a valid integer value')
        ]

        for item, expected_msg in test_cases:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['index'] = item
                response = self.app.post(self.base_url, data=test_fields)
                response_text = response.data.decode('utf-8')
                self.assertNotEqual(response.status_code, 200)
                self.assertIn(expected_msg, response_text)

    def test_valid_index(self):
        test_values = [
            123456,
            1234567,
            '603600'  # Строковое представление числа
        ]

        for item in test_values:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['index'] = item
                response = self.app.post(self.base_url, data=test_fields)
                self.assertEqual(response.status_code, 200)
                response_text = response.data.decode('utf-8')
                self.assertIn('Hello Artem welcome to our site!', response_text)

    def test_comment_optional(self):
        test_values = ('', '123', 333, None, 'Some comment')
        for item in test_values:
            with self.subTest(item=item):
                test_fields = self.correct_fields.copy()
                test_fields['comment'] = item
                response = self.app.post(self.base_url, data=test_fields)
                self.assertEqual(response.status_code, 200)
                response_text = response.data.decode('utf-8')
                self.assertIn('Hello Artem welcome to our site!', response_text)

if __name__ == '__main__':
    unittest.main()