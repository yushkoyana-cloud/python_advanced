from flask import Flask, request, Response
from utils import log_storage, save_log

app = Flask(__name__)


@app.route('/log', methods=['POST'])
def log():
    """
    Эндпоинт для записи логов
    Принимает JSON с полем 'message'
    """
    if not request.is_json:
        return Response("Неверный формат данных", status=400)

    data = request.get_json()
    if 'message' not in data:
        return Response("Отсутствует поле 'message'", status=400)

    save_log(data['message'])
    return Response("Лог записан", status=200, mimetype='text/plain')


@app.route('/logs', methods=['GET'])
def logs():
    """
    Эндпоинт для получения логов
    Возвращает текстовый список логов
    """
    logs_text = "\n".join(log_storage) if log_storage else "Логов нет"
    return Response(logs_text, mimetype='text/plain')


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, debug=True)
