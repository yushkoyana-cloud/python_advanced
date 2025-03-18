import os
import re
from flask import Flask
import random
from datetime import datetime, timedelta

app = Flask(__name__)


@app.route('/hello_world')
def hello_world():
    return f'Привет, мир!'


@app.route('/cars')
def cars():
    cars_list = ['Chevrolet', 'Renault', 'Ford', 'Lada']
    auto = ', '.join(cars_list)
    return auto


@app.route('/cats')
def cats():
    cats_list = ["корне-рекс", "русская голубая", " шотландская вислоухая", "майн-кун", "манакин"]
    elem = random.choice(cats_list)
    return f'Выбранный кот: {elem}'


@app.route('/get_time/now')
def get_time_now():
    return f'Точное время: {datetime.now()}'


@app.route('/get_time/future')
def get_time_future():
    current_time_after_hour = (datetime.now() + timedelta(hours=1)).time()
    return f'Точное время через час будет {current_time_after_hour}'


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')


def get_words_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()

    final_result = re.findall(r'\b\w+\b', text)
    return final_result


words = get_words_from_file(BOOK_FILE)


@app.route('/get_random_word')
def get_random_word():
    random_word = random.choice(words)
    return f"Случайное слово из 'Войны и мира': {random_word}"


@app.route('/test')
def test_function():
    now = datetime.now()
    return f'Это тестовая страничка, ответ сгенерирован в {now}'


counter: int = int(0)


@app.route('/counter')
def counter_1():
    global counter

    counter += 1
    return f"Страница была открыта {counter} раз(а)."


if __name__ == '__main__':
    app.run(debug=True, port=8080)
