import logging
import string

class AsciiFilter(logging.Filter):
    def filter(self, record):
        """Фильтр для сообщений, содержащих только ASCII символы"""
        message = record.getMessage()
        return self.is_ascii(message)

    def is_ascii(self, s):
        """Проверка, все ли символы в строке ASCII"""
        return all(ord(c) < 128 for c in s)
