import configparser
import logging
import logging.config
import sys


def ini_to_dict(ini_file):
    # Создаем ConfigParser без интерполяции
    config = configparser.ConfigParser(interpolation=None)
    config.read(ini_file)

    logging_config = {
        'version': 1,
        'loggers': {},
        'handlers': {},
        'formatters': {}
    }

    # Обработка логгеров
    for logger in config['loggers']['keys'].split(','):
        logger_name = logger.strip()
        logging_config['loggers'][logger_name] = {
            'level': config[f'logger_{logger_name}']['level'],
            'handlers': config[f'logger_{logger_name}']['handlers'].split(','),
            'qualname': config[f'logger_{logger_name}'].get('qualname', None),
            'propagate': config[f'logger_{logger_name}'].getboolean('propagate', True)
        }

    # Обработка обработчиков
    for handler in config['handlers']['keys'].split(','):
        handler_name = handler.strip()
        # args = config[f'handler_{handler_name}']['args']
        #
        # # Преобразование аргументов в список
        # if args.startswith('(') and args.endswith(')'):
        #     args = args[1:-1]  # Удаляем скобки
        #     args = [arg.strip().strip("'") for arg in
        #             args.split(',')]  # Разделяем по запятой и убираем пробелы и кавычки
        # else:
        #     args = []

        # Указываем полный путь к классам обработчиков
        class_name = f'logging.{config[f"handler_{handler_name}"]["class"]}'
        if class_name == 'logging.StreamHandler':
            logging_config['handlers'][handler_name] = {
                'class': class_name,
                'level': config[f'handler_{handler_name}']['level'],
                'formatter': config[f'handler_{handler_name}']['formatter']
            }
        else:
            logging_config['handlers'][handler_name] = {
                'class': class_name,
                'level': config[f'handler_{handler_name}']['level'],
                'formatter': config[f'handler_{handler_name}']['formatter'],
                'filename': config[f'handler_{handler_name}']['filename'],
                'mode': config[f'handler_{handler_name}']['mode']
            }


    # Обработка форматтеров
    for formatter in config['formatters']['keys'].split(','):
        formatter_name = formatter.strip()
        logging_config['formatters'][formatter_name] = {
            'format': config[f'formatter_{formatter_name}']['format'],
            'datefmt': config[f'formatter_{formatter_name}']['datefmt']
        }

    return logging_config


if __name__ == "__main__":
    # Укажите путь к вашему ini-файлу
    ini_file_path = 'logging_conf.ini'  # Замените на путь к вашему ini-файлу
    config_dict = ini_to_dict(ini_file_path)
    print(config_dict)
    # Применение конфигурации логирования
    logging.config.dictConfig(config_dict)

    # Пример логирования
    logger = logging.getLogger('appLogger')
    logger.debug('Это отладочное сообщение.')
    logger.warning('Это предупреждающее сообщение.')
