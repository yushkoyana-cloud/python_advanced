import sys


def get_mean_size(ls_output: list) -> float:
    """
    Вычисляет средний размер файлов на основе вывода команды ls.

    Параметры:
        ls_output (list): Список строк вывода команды ls, где каждая строка содержит информацию о файле.

    Возвращает:
        float: Средний размер файлов в байтах.
    """
    summ_file = 0
    count = 0
    for line in ls_output:
        count += 1  # считаем число строк (файлов)
        summ_file += int(line.split()[4])  # суммируем значения из 5-го столбца (размер файла)
    return summ_file / count


if __name__ == '__main__':
    # Принимаем данные из стандартного потока ввода, начиная со 2 строки (пропускаем заголовок)
    data: list = sys.stdin.readlines()[1:]

    if not data:
        print('Данная директория пуста или к ней нет доступа.')
    else:
        mean_size: float = get_mean_size(data)  # отправляем данные для обработки в функцию
        print(f'Средний размер файлов в данной директории: {mean_size} байт')