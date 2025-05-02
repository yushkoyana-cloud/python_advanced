import unittest
import random
from accounting import app, finance_data
from datetime import datetime, timedelta

def generate_random_expenses(num_expenses):

    # Определяем диапазон дат

    start_date = datetime(2022, 1, 1)  # Начальная дата

    end_date = datetime(2025, 12, 31)  # Конечная дата
    count = 0
    total_mount = 0
    while count < num_expenses:
        # Генерируем случайное количество дней от начальной даты
        days = (end_date - start_date).days

        random_days = random.randint(0, int(days))

        random_date = start_date + timedelta(days=random_days)
        year  = random_date.year
        month = random_date.month
        # Генерируем случайную сумму траты

        random_amount = random.randint(100, 10000)  # Сумма от 100 до 10000 рублей

        # Добавляем сгенерированные данные в словарь
        finance_data.setdefault(year, {}).setdefault(month, 0)
        finance_data[year][month] = random_amount
        finance_data[year]['total'] = finance_data[year].get('total', 0) + random_amount
        total_mount += finance_data[year]['total']
        count += 1
    finance_data['total'] = total_mount

class AccountingTestCase(unittest.TestCase):
    @classmethod
    def setUp(self):
        app.config["TESTING"] = True
        self.app = app.test_client()
        self.base_url = "/"


    generate_random_expenses(5)
    finance_data.setdefault(2001, {}).setdefault(5, 0)
    finance_data[2001][5]= 5918
    finance_data[2001].setdefault('total', 5918)

    def test_add_expense_success(self):
        date = '/add/20230101/1000'
        self.base_url = date
        response = self.app.get(self.base_url)
        print(response.json)
        print(finance_data)
        self.assertEqual(response.status_code, 200)

        date = '/add/2023a201/1000'
        self.base_url = date
        response = self.app.get(self.base_url)
        print(response.json)
        self.assertEqual(response.status_code, 200)

    def test_calculate_year(self):
        base_url = 'calculate/2001'
        self.base_url = base_url
        response = self.app.get(base_url)
        print(response.json)
        self.assertEqual(response.status_code, 200)

        date = 'calculate/'
        for i in range(2022,2023):
            base_url = date + str(i)
            self.base_url = base_url
            response = self.app.get(base_url)
            print(response.json)
            self.assertEqual(response.status_code, 200)


    def test_calculate_month(self):
        base_url = 'calculate/2001/5'
        self.base_url = base_url
        response = self.app.get(base_url)
        print(response.json)
        self.assertEqual(response.status_code, 200)

        date = 'calculate/'
        for i in range(2022, 2023):
            base_url = date + str(i) + random.randint(1, int(12))
            response = self.app.get(base_url)
            print(response.json)
            self.assertEqual(response.status_code, 200)




