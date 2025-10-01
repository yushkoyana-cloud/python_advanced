import threading
import time
import requests
from queue import PriorityQueue


class ThreadSafeLogger:
    """
    Потокобезопасный логгер, который гарантирует сортировку логов по timestamp
    """

    def __init__(self, filename):
        self.filename = filename
        self.log_queue = PriorityQueue()  # Автоматически сортирует по первому элементу кортежа
        self.running = True
        self.writer_thread = threading.Thread(target=self._write_worker, daemon=True)
        self.writer_thread.start()

    def add_log(self, timestamp, date_string):
        """Добавляет лог в очередь для записи"""
        self.log_queue.put((timestamp, date_string))

    def _write_worker(self):
        """Рабочий поток, который записывает логи в файл в отсортированном порядке"""
        with open(self.filename, 'w', encoding='utf-8') as file:
            while self.running or not self.log_queue.empty():
                try:
                    # Получаем лог с наименьшим timestamp (благодаря PriorityQueue)
                    timestamp, date_string = self.log_queue.get(timeout=1)
                    file.write(f"{timestamp} {date_string}\n")
                    file.flush()  # Немедленно записываем на диск
                except:
                    continue

    def stop(self):
        """Останавливает логгер"""
        self.running = False
        self.writer_thread.join()


def worker(worker_id, logger, duration=20):
    """
    Рабочий поток, который работает заданное время
    и каждую секунду добавляет запись в лог
    """
    start_time = time.time()
    end_time = start_time + duration

    print(f"Поток {worker_id} запущен, работает {duration} секунд")

    while time.time() < end_time:
        # Получаем текущий timestamp НЕПОСРЕДСТВЕННО перед запросом к серверу
        current_timestamp = int(time.time())

        try:
            # Запрашиваем дату с сервера
            response = requests.get(
                f"http://127.0.0.1:8080/timestamp/{current_timestamp}",
                timeout=5
            )

            if response.status_code == 200:
                date_string = response.text.strip()
                # Добавляем лог в логгер
                logger.add_log(current_timestamp, date_string)
                print(f"Поток {worker_id}: {current_timestamp} {date_string}")
            else:
                print(f"Поток {worker_id}: Ошибка HTTP {response.status_code}")

        except requests.exceptions.RequestException as e:
            print(f"Поток {worker_id}: Ошибка соединения - {e}")
        except Exception as e:
            print(f"Поток {worker_id}: Неожиданная ошибка - {e}")

        # Ждем 1 секунду до следующей записи
        time.sleep(1)

    print(f"Поток {worker_id} завершил работу")


def main():
    print("Запуск программы сортировки логов...")
    print("Убедитесь, что сервер запущен на http://127.0.0.1:8080")

    # Создаем логгер
    logger = ThreadSafeLogger("logs.txt")

    try:
        # Создаем и запускаем потоки с интервалом 1 секунда
        threads = []
        for i in range(10):
            thread = threading.Thread(
                target=worker,
                args=(i, logger, 20)  # 20 секунд работы
            )
            thread.start()
            threads.append(thread)

            # Интервал 1 секунда между запуском потоков
            time.sleep(1)

        # Ожидаем завершения всех потоков
        print("Ожидание завершения рабочих потоков...")
        for thread in threads:
            thread.join()

        # Даем время на запись оставшихся логов
        time.sleep(2)

    finally:
        # Всегда останавливаем логгер
        logger.stop()

    print("Программа завершена. Логи сохранены в 'logs.txt'")

    # Проверяем результат
    try:
        with open("logs.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"Записано {len(lines)} строк логов")

            # Проверяем сортировку
            timestamps = [int(line.split()[0]) for line in lines]
            is_sorted = all(timestamps[i] <= timestamps[i + 1] for i in range(len(timestamps) - 1))
            print(f"Логи отсортированы по timestamp: {is_sorted}")
    except Exception as e:
        print(f"Ошибка при проверке файла: {e}")


if __name__ == "__main__":
    main()