from threading import Semaphore, Thread
import time
import sys

sem: Semaphore = Semaphore()


def fun1():
    while True:
        sem.acquire()
        print(1)
        sem.release()
        time.sleep(0.25)


def fun2():
    while True:
        sem.acquire()
        print(2)
        sem.release()
        time.sleep(0.25)


t1: Thread = Thread(target=fun1, daemon=True)
t2: Thread = Thread(target=fun2, daemon=True)

try:

    t1.start()
    t2.start()


    # Главный поток должен продолжать работать и ждать прерывания
    while True:
        time.sleep(0.1)  # Короткие интервалы для быстрой реакции

except KeyboardInterrupt:
    print('\nReceived keyboard interrupt, exiting.')
    # Демон-потоки автоматически завершатся при выходе из программы
    sys.exit(0)