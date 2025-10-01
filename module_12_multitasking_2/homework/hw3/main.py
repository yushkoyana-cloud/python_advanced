import threading
import time

# Флаг для завершения потоков
running = True


def fun1():
    while running:  # Проверяем флаг running
        # ... остальной код функции ...
        if not running:  # Дополнительная проверка на всякий случай
            break
        sem.acquire()
        print(1)
        sem.release()
        time.sleep(0.25)


def fun2():
    while running:  # Проверяем флаг running
        # ... остальной код функции ...
        if not running:
            break
        sem.acquire()
        print(2)
        sem.release()
        time.sleep(0.25)


    try:
        t1.start()
        t2.start()
        # Основной поток продолжает работу, ожидая прерывания
        while True:
            time.sleep(0.1) # Ожидаем, пока не произойдет прерывание
    except KeyboardInterrupt:
        print('\nПолучено прерывание клавиатуры, завершаем потоки...')
        global running
        running = False # Устанавливаем флаг для завершения потоков
        t1.join() # Ждем завершения потока t1
        t2.join() # Ждем завершения потока t2
        print('Потоки корректно завершены.')