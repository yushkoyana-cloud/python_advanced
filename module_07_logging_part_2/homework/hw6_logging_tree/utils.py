import logging
import logging_tree


def setup_logging():
    """Настройка базовой конфигурации логирования"""
    logging.basicConfig(level=logging.DEBUG)

    # Создание логгеров
    logger1 = logging.getLogger('logger1')
    logger2 = logging.getLogger('logger1.sublogger1')
    logger3 = logging.getLogger('logger1.sublogger2')
    logger4 = logging.getLogger('logger2')

    return logger1, logger2, logger3, logger4


def save_logging_tree():
    """Получение и сохранение структуры логгеров в файл"""
    tree_description = logging_tree.format.build_description()
    with open('logging_tree.txt', 'w', encoding='utf-8') as f:
        f.write(tree_description)

