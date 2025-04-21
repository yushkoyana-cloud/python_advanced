import unittest
from flask import Flask
from accounting import app, finance_data

class AccountingTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = app.test_client()
        cls.app.testing = True
        # Изначальные данные для тестов
        finance_data.clear()  # Очищаем данные перед тестами

    def test_add_expense_success(self):
        response = self.app.get('/add/20230101/1000')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Трата 1000 руб. успешно добавлена за 1.1.2023', response.data)

    def test_add_expense_negative(self):
        response = self.app.get('/add/20230101/-500')
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'Сумма траты не может быть отрицательной', response.data)

    def test_calculate_year_success(self):
        self.app.get('/add/20230101/1000')  # Добавляем данные для теста
        response = self.app.get('/calculate/2023')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'{"year":2023,"total_expenses":1000}', response.data)

    def test_calculate_year_not_found(self):
        response = self.app.get('/calculate/2022')
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'Данные за указанный год отсутствуют', response.data)

    def test_calculate_month_success(self):
        self.app.get('/add/20230101/1000')  # Добавляем данные для теста
        response = self.app.get('/calculate/2023/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'{"year":2023,"month":1,"total_expenses":1000}', response.data)

    def test_calculate_month_not_found(self):
        response = self.app.get('/calculate/2023/2')
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'Данные за указанный месяц отсутствуют', response.data)

    def test_add_expense_invalid_date_format(self):
        with self.assertRaises(ValueError):
            self.app.get('/add/2023-01-01/1000')  # Неверный формат даты

    def test_calculate_no_data(self):
        response = self.app.get('/calculate/2023')
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'Данные за указанный год отсутствуют', response.data)

