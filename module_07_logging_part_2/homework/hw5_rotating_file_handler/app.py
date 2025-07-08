import time
from utils import setup_logger

# Настраиваем логгер
logger = setup_logger()

# Пример логирования
if __name__ == "__main__":
    try:
        while True:
            logger.info("Это информационное сообщение.")
            time.sleep(10)  # Ждем 10 секунд перед следующим логированием
    except KeyboardInterrupt:
        print("Логирование остановлено.")
