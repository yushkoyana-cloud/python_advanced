import threading
import time
import requests
from queue import PriorityQueue
from datetime import datetime
import sys


class LogWorker(threading.Thread):
    def __init__(self, thread_id, log_queue):
        super().__init__()
        self.thread_id = thread_id
        self.log_queue = log_queue
        self.running = True

    def run(self):
        start_time = time.time()

        while self.running and time.time() - start_time < 20:
            # Получаем timestamp непосредственно перед запросом
            current_timestamp = int(time.time())

            try:
                # Делаем запрос к серверу
                url = f"http://127.0.0.1:8080/timestamp/{current_timestamp}"
                response = requests.get(url)

                if response.status_code == 200:
                    date_str = response.text.strip()
                    log_entry = f"{current_timestamp} {date_str}"

                    # Добавляем в очередь с приоритетом по timestamp
                    self.log_queue.put((current_timestamp, log_entry))
                    print(f"Поток {self.thread_id}: {log_entry}")
                else:
                    print(f"Ошибка HTTP {response.status_code} в потоке {self.thread_id}")

            except requests.exceptions.RequestException as e:
                print(f"Ошибка соединения в потоке {self.thread_id}: {e}")

            # Ждем 1 секунду до следующей записи
            time.sleep(1)

        print(f"Поток {self.thread_id} завершил работу")


class LogWriter(threading.Thread):
    def __init__(self, log_queue, total_threads):
        super().__init__()
        self.log_queue = log_queue
        self.total_threads = total_threads
        self.completed_threads = 0
        self.daemon = True

    def run(self):
        with open("logs.txt", "w", encoding="utf-8") as log_file:
            while self.completed_threads < self.total_threads:
                try:
                    # Получаем лог из очереди с таймаутом
                    timestamp, log_entry = self.log_queue.get(timeout=1)
                    log_file.write(log_entry + "\n")
                    log_file.flush()  # Обеспечиваем немедленную запись
                    self.log_queue.task_done()
                except:
                    # Таймаут - проверяем завершение потоков
                    pass


def main():
    # Создаем очередь для логов
    log_queue = PriorityQueue()

    # Создаем и запускаем поток для записи логов
    log_writer = LogWriter(log_queue, 10)
    log_writer.start()

    # Запускаем рабочие потоки с интервалом 1 секунда
    threads = []
    for i in range(10):
        thread = LogWorker(i, log_queue)
        threads.append(thread)
        thread.start()
        time.sleep(1)  # Интервал между запуском потоков

    # Ждем завершения всех потоков
    for thread in threads:
        thread.join()

    # Даем время на запись оставшихся логов
    time.sleep(2)

    print("Все потоки завершены. Логи записаны в файл 'logs.txt'")


if __name__ == "__main__":
    main()