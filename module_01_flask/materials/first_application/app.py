import os
import re
import datetime
from flask import Flask
import random
from datetime import datetime, timedelta

app = Flask(__name__)


@app.route('/hello_world')
def hello_world():
    return f'Привет, мир!'

@app.route('/cars')
def cars():
    global cars
    cars = ['Chevrolet', 'Renault', 'Ford', 'Lada']
    car_1 = ""
    for car in cars:
        car_1 += f'{car}, '
    return car_1


@app.route('/cats')
def cats():
    global cars
    cats = ["корниш-рекс", "русская голубая"," шотландская вислоухая", "мейн-кун", "манчкин"]
    elem = random.choice(cats)
    return f'Выбранный кот: {elem}'


@app.route('/get_time/now')
def get_time_now():
    now_utc = datetime.utcnow()
    moscow_time = now_utc + timedelta(hours=5)
    current_time = moscow_time.strftime('%Y-%m-%d %H:%M:%S')
    return f'Точное время: {current_time}'


@app.route('/get_time/future')
def get_time_future():
    current_time_after_hour = (datetime.now() + timedelta(hours=1)).time()
    return (f'Точное время через час будет {current_time_after_hour}')


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')
def get_words_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()

    words = re.findall(r'\b\w+\b', text)
    return words

words = get_words_from_file(BOOK_FILE)

@app.route('/get_random_word')
def get_random_word():

    random_word = random.choice(words)
    return f"Случайное слово из 'Войны и мира': {random_word}"




@app.route('/test')
def test_function():
    now = datetime.datetime.now().utcnow()
    return f'Это тестовая страничка, ответ сгенерирован в {now}'

