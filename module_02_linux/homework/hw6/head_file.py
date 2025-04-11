import os
from flask import Flask

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str) -> tuple[str, int] | str:
    """
    Возвращает превью файла с указанным количеством символов.

    Параметры:
        size (int): Количество символов для чтения из файла
        relative_path (str): Относительный путь к файлу от директории приложения

    Возвращает:
        str: HTML-страницу с двумя строками:
            1. Абсолютный путь и размер прочитанного текста
            2. Первые SIZE символов файла


    """
    try:
        # Формируем абсолютный путь к файлу
        abs_path = os.path.join(BASE_DIR, relative_path)

        # Читаем указанное количество символов
        with open(abs_path, 'r', encoding='utf-8') as file:
            result_text = file.read(size)
            result_size = len(result_text)

        # Формируем ответ согласно требованиям задания
        return f'<b>{abs_path}</b> {result_size}<br>{result_text}'

    except FileNotFoundError:
        return "Файл не найден", 404
    except IsADirectoryError:
        return "Указанный путь является директорией", 400
    except Exception as e:
        return f"Произошла ошибка: {str(e)}", 500


if __name__ == "__main__":
    app.run(debug=True)