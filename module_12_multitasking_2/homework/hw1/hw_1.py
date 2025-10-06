import requests
import sqlite3
import time
import os
from multiprocessing import Pool
from multiprocessing.pool import ThreadPool


def create_table():
    """Создает таблицу characters в базе данных."""
    conn = sqlite3.connect('star_wars.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age TEXT,
            gender TEXT
        )
    ''')
    conn.commit()
    conn.close()


def fetch_character(character_id):
    """Получает данные персонажа по его ID."""
    url = f'https://swapi.dev/api/people/{character_id}/'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return (
            data['name'],
            data.get('birth_year', 'неизвестно'),
            data.get('gender', 'неизвестно')
        )
    return None


def process_pool_download():
    """Загрузка данных с использованием пула процессов."""
    create_table()
    start_time = time.time()

    # Используем количество ядер системы
    with Pool(processes=os.cpu_count()) as pool:
        results = pool.map(fetch_character, range(1, 21))

    valid_results = [result for result in results if result]

    conn = sqlite3.connect('star_wars.db')
    conn.executemany(
        'INSERT INTO characters (name, age, gender) VALUES (?, ?, ?)',
        valid_results
    )
    conn.commit()
    conn.close()

    print(f"Пул процессов ({os.cpu_count()} ядер): {time.time() - start_time:.2f} сек")


def thread_pool_download():
    """Загрузка данных с использованием пула потоков."""
    create_table()
    start_time = time.time()

    # Для потоков можно использовать больше worker'ов, чем ядер
    with ThreadPool(processes=os.cpu_count() * 2) as pool:
        results = pool.map(fetch_character, range(1, 21))

    valid_results = [result for result in results if result]

    conn = sqlite3.connect('star_wars.db')
    conn.executemany(
        'INSERT INTO characters (name, age, gender) VALUES (?, ?, ?)',
        valid_results
    )
    conn.commit()
    conn.close()

    print(f"Пул потоков ({os.cpu_count() * 2} воркеров): {time.time() - start_time:.2f} сек")


if __name__ == "__main__":
    process_pool_download()
    thread_pool_download()