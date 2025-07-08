import logging
import os

class LevelFileHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        if not os.path.exists('logs'):
            os.makedirs('logs')

    def emit(self, record):
        level = record.levelname.lower()
        log_file = f'logs/calc_{level}.log'
        log_message = self.format(record)

        with open(log_file, 'a') as f:
            f.write(log_message + '\n')

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    level_handler = LevelFileHandler()
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    level_handler.setFormatter(formatter)
    logger.addHandler(level_handler)

    return logger

# Пример использования
if __name__ == "__main__":
    from utils import add, subtract

    logger = get_logger('app_logger')
    logger.info('Запуск приложения')

    result_add = add(5, 3)
    logger.info(f'Результат сложения: {result_add}')

    result_subtract = subtract(10, 4)
    logger.info(f'Результат вычитания: {result_subtract}')
