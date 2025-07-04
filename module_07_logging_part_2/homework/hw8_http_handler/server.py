import logging
from flask import Flask, request

app = Flask(__name__)

class AsciiFilter(logging.Filter):
    def filter(self, record):
        return all(c.isascii() for c in record.getMessage())

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.addFilter(AsciiFilter())

@app.route('/log', methods=['POST'])
def log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы
    """
    data = request.json
    message = data.get('message', '')
    logger.info(message)
    return "Лог записан", 200

@app.route('/logs', methods=['GET'])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """
    # Здесь можно реализовать логику для получения и отображения логов
    return "<pre>Логи</pre>", 200

if __name__ == '__main__':
    app.run(debug=True)



