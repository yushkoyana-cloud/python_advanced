import sys


def decrypt(encryption: str) -> str:
    """
    Дешифрует строку, удаляя символы согласно определенным правилам:
    1. Все точки ('.') удаляются, кроме тех, которые образуют двойную точку ('..')
    2. При встрече двойной точки ('..') удаляется предыдущий символ

    Параметры:
        encryption (str): Зашифрованная строка для обработки

    Возвращает:
        str: Расшифрованная строка
    """
    result: list = []
    dots: int = 0

    for symbol in encryption:
        if symbol != '.':
            result.append(symbol)
            dots = 0
            continue

        dots += 1
        if dots == 2 and result:
            result.pop()
            dots = 0

    return ''.join(result)


if __name__ == '__main__':
    data: str = sys.stdin.read()
    decryption: str = decrypt(data)
    print(decryption)