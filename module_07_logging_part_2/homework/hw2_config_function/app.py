import logging
from logger import configure_logging
from utils import string_to_operator

def calc(args):
    logger = logging.getLogger('calc')
    logger.info(f"Starting calculation with args: {args}")

    if len(args) != 1:
        error_msg = "Пожалуйста, укажите одно выражение в формате «num1 оператор num2»'"
        logger.error(error_msg)
        return

    expression = args[0]
    logger.debug(f"Processing expression: {expression}")

    for op in ['+', '-', '*', '/']:
        if op in expression:
            num_1, num_2 = expression.split(op)
            operator = op
            break
    else:
        error_msg = "В выражении не найдено допустимого оператора."
        logger.error(error_msg)
        return

    try:
        num_1 = float(num_1)
        logger.debug(f"Converted num1: {num_1}")
    except ValueError as e:
        error_msg = "Error converting number 1"
        logger.error(f"{error_msg}: {e}")
        return

    try:
        num_2 = float(num_2)
        logger.debug(f"Converted num2: {num_2}")
    except ValueError as e:
        error_msg = "Ошибка преобразования числа 2"
        logger.error(f"{error_msg}: {e}")
        return

    try:
        operator_func = string_to_operator(operator)
        result = operator_func(num_1, num_2)

        output = f"{num_1} {operator} {num_2} = {result}"
        logger.info(f"Calculation result: {output}")
        print("Result:", output)
    except Exception as e:
        logger.error(f"Calculation error: {e}")
        print(f"Error: {e}")

if __name__ == '__main__':
    # Ведение журнала перед любыми операциями
    configure_logging()

    # Пример вызова функции с аргументами
    calc(['2+3'])  # Передали список с одним элементом
