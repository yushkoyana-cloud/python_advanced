import logging
import threading
import random
import time
from contextlib import contextmanager

logging.basicConfig(level='INFO')
logger = logging.getLogger(__name__)


class Philosopher(threading.Thread):
    running = True

    def __init__(self, left_fork: threading.Lock, right_fork: threading.Lock):
        super().__init__()
        self.left_fork = left_fork
        self.right_fork = right_fork

    @contextmanager
    def acquire_forks(self):
        acquired_left = False
        acquired_right = False
        try:
            self.left_fork.acquire()
            acquired_left = True
            logger.info(f'Философ {self.name} взял левую вилку')

            if self.right_fork.acquire(blocking=False):
                acquired_right = True
                logger.info(f'Философ {self.name} взял правую вилку')
                yield True
            else:
                yield False
        finally:
            if acquired_right:
                self.right_fork.release()
            if acquired_left:
                self.left_fork.release()

    def run(self):
        while self.running:
            logger.info(f'Философ {self.name} начинает размышлять')
            time.sleep(random.randint(1, 10))
            logger.info(f'Философ {self.name} проголодался')

            with self.acquire_forks() as acquired:
                if acquired:
                    self.dining()
                else:
                    logger.info(f'Философ {self.name} не смог взять обе вилки. Пытается снова...')

    def dining(self):
        logger.info(f'Философ {self.name} начинает есть')
        time.sleep(random.randint(1, 10))
        logger.info(f'Философ {self.name} заканчивает есть и возвращается к размышлениям')


def main():
    forks = [threading.Lock() for _ in range(5)]
    philosophers = [
        Philosopher(forks[i % 5], forks[(i + 1) % 5])
        for i in range(5)
    ]
    Philosopher.running = True
    for p in philosophers:
        p.start()
    time.sleep(200)
    Philosopher.running = False
    logger.info("Завершаем работу")


if __name__ == "__main__":
    main()