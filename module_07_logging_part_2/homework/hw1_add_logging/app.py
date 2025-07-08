from utils import string_to_operator
import logging

# Настройка логгера
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)  # Уровень логирования

# Создание обработчика для вывода логов в консоль
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

# Создание форматировщика и добавление его к обработчику
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
ch.setFormatter(formatter)

# Добавление обработчика к логгеру
logger.addHandler(ch)


def string_to_operator(operator):
    if operator == '+':
        return lambda x, y: x + y
    elif operator == '-':
        return lambda x, y: x - y
    elif operator == '*':
        return lambda x, y: x * y
    elif operator == '/':
        return lambda x, y: x / y
    else:
        logger.error(f"Unknown operator: {operator}")
        raise ValueError(f"Unknown operator: {operator}")


def calc(args):
    logger.info("Arguments: %s", args)

    # Извлекаем числа и оператор из строки
    if len(args) != 1:
        logger.warning("Пожалуйста, укажите одно выражение в формате 'num1 оператор num2'")
        return

    expression = args[0]

    # Разделяем строку на числа и оператор
    num_1, operator, num_2 = expression[0], expression[1], expression[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        logger.error("Ошибка при преобразовании числа 1: %s", e)
        return

    try:
        num_2 = float(num_2)
    except ValueError as e:
        logger.error("Ошибка при преобразовании числа 2: %s", e)
        return

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    logger.info("Result: %s", result)
    logger.info("%s %s %s = %s", num_1, operator, num_2, result)


if __name__ == '__main__':
    # Пример вызова функции с аргументами
    calc(['2+3'])  # Передаем список с одним элементом
