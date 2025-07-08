import logging
from http_handler import HTTPHandler

def main():
    logger = logging.getLogger(__name__)
    http_handler = HTTPHandler('127.0.0.1:3000', '/log')
    logger.addHandler(http_handler)
    logger.setLevel(logging.INFO)

    # Пример отправки логов
    logger.info("Лог от клиента: первое сообщение.")
    logger.info("Лог от клиента: второе сообщение.")

if __name__ == '__main__':
    main()
