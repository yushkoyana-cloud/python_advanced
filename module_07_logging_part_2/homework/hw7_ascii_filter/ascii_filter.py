import logging
import string

class AsciiFilter(logging.Filter):
    def filter(self, record):
        # Проверяем, является ли сообщение ASCII
        return is_ascii(record.getMessage())

def is_ascii(s):
    # Проверяем, все ли символы в строке ASCII
    return all(c in string.printable[:128] for c in s)

# Конфигурация логирования
def setup_logging():
    logger = logging.getLogger("my_logger")
    logger.setLevel(logging.DEBUG)

    # Создаем обработчик
    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)

    # Добавляем фильтр
    handler.addFilter(AsciiFilter())

    # Создаем форматтер и добавляем его в обработчик
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)

    # Добавляем обработчик к логгеру
    logger.addHandler(handler)

    return logger

if __name__ == "__main__":
    logger = setup_logging()

    # Тестовые сообщения
    logger.debug("Это сообщение с ASCII символами.")
    logger.debug("Это сообщение с не ASCII символами: ÎŒØ∏‡°⁄·°€йцукен")
