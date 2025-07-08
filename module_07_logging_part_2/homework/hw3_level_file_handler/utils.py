import logging

# Импортируем функцию для получения логгера
from app import get_logger

# Получаем логгер
logger = get_logger('utils_logger')

def add(a, b):
    logger.debug(f'Вызвана функция add с аргументами: {a}, {b}')
    return a + b

def subtract(a, b):
    logger.debug(f'Вызвана функция subtract с аргументами: {a}, {b}')
    return a - b
