from utils import setup_logging, save_logging_tree


def main():
    # Настройка логирования
    logger1, logger2, logger3, logger4 = setup_logging()

    # Пример использования логгеров
    logger1.debug("Test message from logger1")
    logger2.info("Test message from logger1.sublogger1")
    logger3.warning("Test message from logger1.sublogger2")
    logger4.error("Test message from logger2")

    # Сохранение структуры логгеров
    save_logging_tree()


if __name__ == "__main__":
    main()

