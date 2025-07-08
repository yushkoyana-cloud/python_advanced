import logging
from utils import AsciiFilter


def configure_logging():
    """Настройка системы логирования с фильтром ASCII"""
    logger = logging.getLogger('ascii_logger')
    logger.setLevel(logging.DEBUG)

    # Очистка существующих обработчиков
    logger.handlers = []

    # Создание обработчика для вывода в консоль
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)

    # Добавление фильтра
    console_handler.addFilter(AsciiFilter())

    # Настройка формата вывода
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)

    # Добавление обработчика к логгеру
    logger.addHandler(console_handler)

    return logger


def main():
    logger = configure_logging()

    # Тестовые сообщения
    logger.debug("Это сообщение с ASCII символами.")  # Будет показано
    logger.debug("Это сообщение с не ASCII символами: ÎŒØ∏‡°⁄·°€йцукен")  # Будет отфильтровано
    logger.info("Информационное сообщение.")  # Будет показано
    logger.warning("Предупреждение с ASCII.")  # Будет показано
    logger.error("Ошибка с не ASCII: café")  # Будет отфильтровано
    logger.critical("Критическое сообщение!")  # Будет показано


if __name__ == "__main__":
    # Включаем логирование на уровне всего приложения
    logging.basicConfig(level=logging.DEBUG)
    main()
