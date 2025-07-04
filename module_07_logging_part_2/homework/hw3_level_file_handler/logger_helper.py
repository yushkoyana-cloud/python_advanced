import logging
import os


class LevelFileHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        # Создаем директорию для логов, если она не существует
        if not os.path.exists('logs'):
            os.makedirs('logs')

    def emit(self, record):
        # Получаем уровень логирования
        level = record.levelname.lower()
        # Формируем имя файла в зависимости от уровня
        log_file = f'logs/calc_{level}.log'
        # Получаем сообщение лога
        log_message = self.format(record)

        # Записываем сообщение в соответствующий файл
        with open(log_file, 'a') as f:
            f.write(log_message + '\n')


def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)  # Устанавливаем уровень логирования

    # Создаем и добавляем наш обработчик
    level_handler = LevelFileHandler()
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    level_handler.setFormatter(formatter)
    logger.addHandler(level_handler)

    return logger


# Пример использования
if __name__ == "__main__":
    logger = get_logger('calc_logger')
    logger.debug('Это сообщение уровня DEBUG')
    logger.info('Это сообщение уровня INFO')
    logger.warning('Это сообщение уровня WARNING')
    logger.error('Это сообщение уровня ERROR')
    logger.critical('Это сообщение уровня CRITICAL')

