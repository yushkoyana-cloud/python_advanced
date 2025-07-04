import logging
from logging.handlers import TimedRotatingFileHandler
import os
import time

# Удаляем старый лог-файл, если он существует
if os.path.exists("utils.log"):
    os.remove("utils.log")

# Создаем логгер
logger = logging.getLogger("utils")
logger.setLevel(logging.INFO)  # Устанавливаем уровень логирования

# Создаем обработчик для ротации логов
handler = TimedRotatingFileHandler("utils.log", when="S", interval=10, backupCount=10)
handler.setLevel(logging.INFO)  # Устанавливаем уровень логирования для обработчика

# Форматирование логов
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)

# Добавляем обработчик к логгеру
logger.addHandler(handler)

# Пример логирования
if __name__ == "__main__":
    try:
        while True:
            logger.info("Это информационное сообщение.")
            time.sleep(10)  # Ждем 10 секунд перед следующим логированием
    except KeyboardInterrupt:
        print("Логирование остановлено.")
