import logging
from utils import setup_logging


def main():
    """Основная функция приложения"""
    setup_logging()
    logger = logging.getLogger('my_logger')

    # Примеры логов разных уровней
    logger.debug('Отладочное сообщение')
    logger.info('Информационное сообщение')
    logger.warning('Предупреждение')
    logger.error('Ошибка')
    logger.critical('Критическая ошибка')


if __name__ == "__main__":
    main()

