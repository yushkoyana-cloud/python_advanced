import logging
import json


class JsonAdapter(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        # Сериализуем сообщение в JSON-валидный формат
        new_message = json.dumps({"message": msg})
        return new_message, kwargs


if __name__ == '__main__':
    # Создаем базовый логгер
    base_logger = logging.getLogger(__name__)
    base_logger.setLevel(logging.DEBUG)

    # Настройка обработчика для записи логов в файл
    handler = logging.FileHandler('skillbox_json_messages.log')
    formatter = logging.Formatter('{"time": "%(asctime)s", "level": "%(levelname)s", "message": %(message)s}',
                                  datefmt='%H:%M:%S')
    handler.setFormatter(formatter)
    base_logger.addHandler(handler)

    # Создаем адаптер для логгера
    logger = JsonAdapter(base_logger)

    logger.info('Сообщение')
    logger.error('Кавычка)"')
    logger.debug("Еще одно сообщение")
