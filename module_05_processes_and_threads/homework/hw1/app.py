
from typing import List
import subprocess
import os
import signal
from flask import Flask

app = Flask(__name__)


def get_pids(port: int) -> List[int]:
    """
    Возвращает список PID процессов, занимающих переданный порт
    @param port: порт
    @return: список PID процессов, занимающих порт
    """
    if not isinstance(port, int):
        raise ValueError

    pids: List[int] = []
    try:
        # Выполняем команду lsof для получения информации о порте
        output = subprocess.check_output(['lsof', '-i', f':{port}']).decode('utf-8')
        # Разбиваем вывод на строки
        lines = output.strip().split('\n')
        # Если есть строки, кроме заголовка, то извлекаем PID
        if len(lines) > 1:
            for line in lines[1:]:
                # Разделяем строку и берем второй элемент (PID)
                pid = int(line.split()[1])
                pids.append(pid)
    except subprocess.CalledProcessError:
        # Если lsof не нашел процессы, возвращаем пустой список
        return pids
    return pids


def free_port(port: int) -> None:
    """
    Завершает процессы, занимающие переданный порт
    @param port: порт
    """
    pids: List[int] = get_pids(port)
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)  # Отправляем сигнал завершения
            print(f"Процесс с PID {pid} завершен.")
        except ProcessLookupError:
            print(f"Процесс с PID {pid} не найден.")
        except Exception as e:
            print(f"Ошибка при завершении процесса с PID {pid}: {e}")


def run(port: int) -> None:
    """
    Запускает flask-приложение по переданному порту.
    Если порт занят каким-либо процессом, завершает его.
    @param port: порт
    """
    free_port(port)
    app.run(port=port)


if __name__ == '__main__':
    run(8080)
