import requests
import sqlite3
import time
import threading
from queue import Queue, Empty


def create_table():
    conn = sqlite3.connect('star_wars.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS characters (id INTEGER PRIMARY KEY, name TEXT, age TEXT, gender TEXT)')
    conn.commit()
    conn.close()


def sequential_download():
    create_table()
    start = time.time()
    data = []
    for i in range(1, 21):
        response = requests.get(f'https://swapi.dev/api/people/{i}/')
        if response.status_code == 200:
            json_data = response.json()
            data.append(
                (json_data['name'], json_data.get('birth_year', 'неизвестно'), json_data.get('gender', 'неизвестно')))

    conn = sqlite3.connect('star_wars.db')
    conn.executemany('INSERT INTO characters (name, age, gender) VALUES (?, ?, ?)', data)
    conn.commit()
    conn.close()
    print(f"Последовательно: {time.time() - start:.2f} сек")


def threaded_download():
    create_table()
    start = time.time()
    data = []
    lock = threading.Lock()
    queue = Queue()

    for i in range(1, 21):
        queue.put(i)

    def worker():
        while True:
            try:
                i = queue.get_nowait()
            except Empty:
                break
            response = requests.get(f'https://swapi.dev/api/people/{i}/')
            if response.status_code == 200:
                json_data = response.json()
                with lock:
                    data.append((json_data['name'], json_data.get('birth_year', 'неизвестно'),
                                 json_data.get('gender', 'неизвестно')))
            queue.task_done()

    threads = [threading.Thread(target=worker) for _ in range(5)]
    for t in threads: t.start()
    queue.join()
    for t in threads: t.join()

    conn = sqlite3.connect('star_wars.db')
    conn.executemany('INSERT INTO characters (name, age, gender) VALUES (?, ?, ?)', data)
    conn.commit()
    conn.close()
    print(f"Многопоточность: {time.time() - start:.2f} сек")


if __name__ == "__main__":
    sequential_download()
    threaded_download()