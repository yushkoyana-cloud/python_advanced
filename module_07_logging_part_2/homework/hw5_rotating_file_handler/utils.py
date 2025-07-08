import logging
from logging.handlers import TimedRotatingFileHandler
import os

def setup_logger(log_file="utils.log"):
    # Удаляем старый лог-файл, если он существует
    if os.path.exists(log_file):
        os.remove(log_file)

    # Создаем логгер
    logger = logging.getLogger("utils")
    logger.setLevel(logging.INFO)  # Устанавливаем уровень логирования

    # Создаем обработчик для ротации логов
    handler = TimedRotatingFileHandler(log_file, when="S", interval=10, backupCount=10)
    handler.setLevel(logging.INFO)  # Устанавливаем уровень логирования для обработчика

    # Форматирование логов
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)

    # Добавляем обработчик к логгеру
    logger.addHandler(handler)

    return logger
