import logging

class AsciiFilter(logging.Filter):
    def filter(self, record):
        return all(c.isascii() for c in record.getMessage())

# Настройка логгера
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.addFilter(AsciiFilter())

# Хранилище логов
log_storage = []

def save_log(message):
    """
    Сохраняет лог в хранилище и выводит в консоль
    :param message: текст лога
    """
    log_storage.append(message)
    logger.info(message)
