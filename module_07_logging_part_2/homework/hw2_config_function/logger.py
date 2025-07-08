import sys
import logging
from logging import Formatter, StreamHandler

def configure_logging():
    """Настройка журнала с помощью пользовательского форматировщика и обработчика stdout"""
    formatter = Formatter(
        fmt='%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    handler = StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    logging.basicConfig(
        level=logging.INFO,
        handlers=[handler]
    )
