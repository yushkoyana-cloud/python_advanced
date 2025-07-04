import logging
import logging.config
from logging_config import dict_config  # Импорт конфигурацию


def setup_logging():

    logging.config.dictConfig(dict_config)  #  конфигурацию из словаря


def main():
    setup_logging()
    logger = logging.getLogger('my_logger')
    logger.debug('Это отладочное сообщение')
    logger.info('Это информационное сообщение')


if __name__ == "__main__":
    main()
