from flask import Flask

app = Flask(__name__)


@app.route("/max_number/<path:numbers>")
def max_number(numbers: str) -> str:
    """
    Находит максимальное число из переданных в URL чисел, разделенных слешами.

    Параметры:
        numbers (str): Строка с числами, разделенными слешами (например, '10/25/5')

    Возвращает:
        str: Сообщение с максимальным числом или сообщение об ошибке,
             если переданы нечисловые значения
    """
    numbers_list = numbers.split('/')
    
    try:
        nums_int = [int(num) for num in numbers_list]
    except ValueError:
        return 'Ошибка: должны быть только числа!'
    
    return f'Максимальное число: {max(nums_int)}'


if __name__ == "__main__":
    app.run(debug=True)