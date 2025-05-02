from flask import Flask, jsonify
from typing import Dict, Union

app = Flask(__name__)

# Словарь для хранения данных о тратах
# Формат: {год: {месяц: сумма, 'total': сумма}, 'total': общая_сумма}
finance_data: Dict[int, Dict[Union[int, str], int]] = {}


class Response:
    pass


@app.route('/add/<date>/<int:number>', methods=['GET'])
def add_expense(date: str, number: int) -> tuple[Response, int]:
    """
    Добавляет информацию о трате за указанный день.

    Args:
        date (str): Дата в формате YYYYMMDD.
        number (int): Сумма траты в рублях.

    Returns:
        str: Сообщение о результате операции.
    """

    try:
        year = int(date[:4])
        month = int(date[4:6])
        day = int(date[6:8])

        # Проверка на отрицательную сумму
        if number < 0:
            return jsonify({"error": "Сумма траты не может быть отрицательной"}), 400

        # Добавляем данные в словарь
        finance_data.setdefault(year, {}).setdefault(month, 0)
        finance_data[year][month] += number

        # Обновляем общую сумму за год
        finance_data[year]['total'] = finance_data[year].get('total', 0) + number

        # return jsonify({"message": f"Трата {number} руб. успешно добавлена за {day}.{month}.{year}"}), 200
        return jsonify({"message": f"Трата успешно добавлена"}), 200
    except (ValueError, IndexError):
        return jsonify({"error": "Неверный формат даты. Используйте YYYYMMDD"}), 400


@app.route('/calculate/<int:year>', methods=['GET'])
def calculate_year(year: int) -> tuple[Response, int]:
    """
    Возвращает суммарные траты за указанный год.

    Args:
        year (int): Год для расчёта.

    Returns:
        Dict[str, int]: Словарь с суммарными тратами за год или сообщение об ошибке.
    """
    if year not in finance_data:
        return jsonify({"error": "Данные за указанный год отсутствуют"}), 404

    total = finance_data[year].get('total', 0)
    return jsonify({"year": year, "total_expenses": total}), 200


@app.route('/calculate/<int:year>/<int:month>', methods=['GET'])
def calculate_month(year: int, month: int) -> tuple[Response, int]:
    """
    Возвращает суммарные траты за указанные год и месяц.

    Args:
        year (int): Год для расчёта.
        month (int): Месяц для расчёта (1-12).

    Returns:
        Dict[str, int]: Словарь с суммарными тратами за месяц или сообщение об ошибке.
    """
    if year not in finance_data:
        return jsonify({"error": "Данные за указанный год отсутствуют"}), 404


    if month not in finance_data[year] or month == 'total':
        return jsonify({"error": "Данные за указанный месяц отсутствуют"}), 404

    total = finance_data[year][month]
    return jsonify({"year": year, "month": month, "total_expenses": total}), 200


if __name__ == '__main__':
    app.run(debug=True)