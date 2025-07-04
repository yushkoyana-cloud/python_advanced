from utils import string_to_operator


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
        raise ValueError(f"Unknown operator: {operator}")


def calc(args):
    print("Arguments: ", args)

    # Извлекаем числа и оператор из строки
    if len(args) != 1:
        print("Пожалуйста, укажите одно выражение в формате 'num1 оператор num2'")
        return

    expression = args[0]

    # Разделяем строку на числа и оператор
    num_1, operator, num_2 = expression[0], expression[1], expression[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        print("Ошибка при преобразовании числа 1")
        print(e)
        return

    try:
        num_2 = float(num_2)
    except ValueError as e:
        print("Ошибка при преобразовании числа 2")
        print(e)
        return

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    print("Result: ", result)
    print(f"{num_1} {operator} {num_2} = {result}")


if __name__ == '__main__':
    # Пример вызова функции с аргументами
    calc(['2+3'])  # Передаем список с одним элементом
