import logging
import requests
from logging import Handler

class HTTPHandler(Handler):
    def __init__(self, host, url, method='POST'):
        super().__init__()
        self.host = host
        self.url = url
        self.method = method

    def emit(self, record):
        log_entry = self.format(record)
        try:
            response = requests.post(f'http://{self.host}{self.url}', json={'message': log_entry})
            response.raise_for_status()
        except Exception as e:
            print(f"Не удалось отправить лог: {e}")
