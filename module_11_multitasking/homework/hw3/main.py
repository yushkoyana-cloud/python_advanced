import logging
import random
import threading
import time

MAX_SEATS = 100
TOTAL_TICKETS = 10
PRINT_THRESHOLD = 4  # Порог, при котором директор добавляет билеты

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Seller(threading.Thread):
    def __init__(self, semaphore: threading.Semaphore, director_event: threading.Event):
        super().__init__()
        self.sem = semaphore
        self.director_event = director_event
        self.tickets_sold = 0
        logger.info('Продавец начал работу')

    def run(self):
        global TOTAL_TICKETS
        is_running = True
        while is_running:
            self.random_sleep()

            # Проверяем, не печатает ли директор
            if self.director_event.is_set():
                logger.info(f'{self.getName()} ждет, пока директор закончит печатать')
                time.sleep(1)
                continue

            with self.sem:
                # Двойная проверка после получения семафора
                if self.director_event.is_set():
                    continue

                if TOTAL_TICKETS <= 0:
                    break

                self.tickets_sold += 1
                TOTAL_TICKETS -= 1
                logger.info(f'{self.getName()} продал один билет; осталось {TOTAL_TICKETS}')

                # Если билетов осталось мало, уведомляем директора
                if TOTAL_TICKETS <= PRINT_THRESHOLD:
                    self.director_event.set()

        logger.info(f'Продавец {self.getName()} продал {self.tickets_sold} билетов')

    def random_sleep(self):
        time.sleep(random.randint(0, 1))


class Director(threading.Thread):
    def __init__(self, semaphore: threading.Semaphore, director_event: threading.Event):
        super().__init__()
        self.sem = semaphore
        self.director_event = director_event
        logger.info('Директор начал работу')

    def run(self):
        global TOTAL_TICKETS

        while True:
            # Ждем сигнала от продавцов
            self.director_event.wait()

            # Блокируем все кассы на время печати
            with self.sem:
                # Проверяем, нужно ли еще печатать
                if TOTAL_TICKETS > MAX_SEATS:
                    logger.info("Достигнуто максимальное количество мест, директор завершает работу")
                    break

                if TOTAL_TICKETS <= PRINT_THRESHOLD:
                    tickets_to_add = min(6, MAX_SEATS - TOTAL_TICKETS)
                    if tickets_to_add > 0:
                        logger.info(f'Директор начинает печатать {tickets_to_add} билетов')
                        time.sleep(2)  # Имитация времени печати
                        TOTAL_TICKETS += tickets_to_add
                        logger.info(f'Директор добавил {tickets_to_add} билетов; теперь всего {TOTAL_TICKETS}')
                    else:
                        logger.info("Нет свободных мест для печати билетов")
                        break
                else:
                    logger.info("Билеты уже пополнены другим продавцом")

            # Сбрасываем событие после печати
            self.director_event.clear()

            # Проверяем условие выхода
            if TOTAL_TICKETS >= MAX_SEATS:
                logger.info("Достигнута максимальная вместимость, директор завершает работу")
                break

            time.sleep(0.5)


def main():
    # Семафор на 3 кассы
    semaphore = threading.Semaphore(3)
    # Событие для синхронизации с директором
    director_event = threading.Event()

    # Создаем директора первым, чтобы он был готов
    director = Director(semaphore, director_event)
    director.start()

    # Создаем продавцов (3 кассы)
    sellers = []
    for i in range(3):
        seller = Seller(semaphore, director_event)
        seller.start()
        sellers.append(seller)

    # Ждем завершения всех продавцов
    for seller in sellers:
        seller.join()

    # Завершаем директора
    director_event.set()
    director.join(timeout=5)

    logger.info(f"Все билеты проданы. Финальное количество: {TOTAL_TICKETS}")


if __name__ == '__main__':
    main()