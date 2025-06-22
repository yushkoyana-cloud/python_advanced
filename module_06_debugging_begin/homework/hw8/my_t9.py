from typing import List
from itertools import product

# Сопоставление цифр с буквами
digit_to_letters = {
    '2': ['a', 'b', 'c'],
    '3': ['d', 'e', 'f'],
    '4': ['g', 'h', 'i'],
    '5': ['j', 'k', 'l'],
    '6': ['m', 'n', 'o'],
    '7': ['p', 'q', 'r', 's'],
    '8': ['t', 'u', 'v'],
    '9': ['w', 'x', 'y', 'z']
}


def my_t9(input_numbers: str) -> List[str]:
    # Проверка на пустой ввод
    if not input_numbers:
        return []

    # Проверка на максимальную длину (8 цифр)
    if len(input_numbers) > 8:
        raise ValueError("Максимальная длина ввода - 8 цифр")

    # Проверка на допустимые символы (только цифры 2-9)
    for digit in input_numbers:
        if digit not in digit_to_letters:
            raise ValueError(f"Недопустимая цифра: {digit}. Используйте только цифры 2-9")

    # Получаем все возможные буквы для каждой цифры
    letter_groups = [digit_to_letters[digit] for digit in input_numbers]

    # Генерируем все возможные комбинации букв
    possible_words = [''.join(letters) for letters in product(*letter_groups)]

    return possible_words


def main():
    print("T9 Клавиатурный помощник")
    print("Введите последовательность цифр (2-9), максимум 8 цифр")
    print("Пример: 22736368 (для слова 'basement')")
    print("Введите 'exit' для выхода\n")

    while True:
        user_input = input("Введите цифры: ").strip()

        if user_input.lower() == 'exit':
            print("Выход из программы")
            break

        try:
            # Получаем слова
            words = my_t9(user_input)

            # Выводим результат
            print(f"\nНайдено {len(words)} комбинаций:")
            if words:
                # Выводим только первые 20 комбинаций, чтобы не перегружать консоль
                for word in words[:20]:
                    print(word)
                if len(words) > 20:
                    print(f"... и еще {len(words) - 20} комбинаций")
            else:
                print("Нет возможных комбинаций")

            print()  # Пустая строка для разделения

        except ValueError as e:
            print(f"Ошибка: {e}\n")


if __name__ == "__main__":
    main()
