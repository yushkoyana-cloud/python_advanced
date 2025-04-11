def get_summary_rss(file_path: str) -> str:
    """Вычисляет суммарный объём потребляемой памяти из файла с выводом команды ps aux.

    Читает файл, парсит значения RSS (память в байтах) для каждого процесса,
    суммирует их и конвертирует в человеко читаемый формат (Б, Кб, Мб, Гб).

    Args:
        file_path: Путь к файлу с выводом команды ps aux.

    Returns:
        Строка с суммарным объёмом памяти в человеко читаемом формате.
    """
    total_bytes = 0

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            # Пропускаем заголовок и читаем остальные строки
            for line in file.readlines()[1:]:
                columns = line.split()
                # RSS находится в 5-м столбце (индекс 5, если считать с 0)
                rss_kb = int(columns[5])
                total_bytes += rss_kb // 1024  # Переводим килобайты в байты
    except FileNotFoundError:
        return "Файл не найден"
    except (IndexError, ValueError):
        return "Ошибка при обработке файла"

    # Конвертируем байты в человеко читаемый формат
    for unit in ['Б', 'Кб', 'Мб', 'Гб', 'Тб']:
        if total_bytes < 1024:
            return f"{total_bytes} {unit}"
        total_bytes /= 1024
    return f"{total_bytes} Пб"


if __name__ == '__main__':
    # Путь к файлу с выводом команды ps aux
    output_file_path = 'output_file.txt'
    result = get_summary_rss(output_file_path)
    print(f"Суммарный объём потребляемой памяти: {result}")