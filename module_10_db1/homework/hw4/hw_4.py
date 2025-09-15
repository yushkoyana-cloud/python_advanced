import sqlite3


def analyze_income_data():
    # Подключаемся к базе данных
    conn = sqlite3.connect('hw_4_database.db')
    cursor = conn.cursor()

    # Создаем сложный SQL-запрос для получения всех необходимых данных
    query = """
    WITH total_count AS (SELECT COUNT(*) AS n FROM salaries),
    total_sum AS (SELECT SUM(salary) AS total FROM salaries),
    sorted_salaries AS (
        SELECT salary, ROW_NUMBER() OVER (ORDER BY salary) AS row_asc
        FROM salaries
    ),
    median_salary AS (
        SELECT AVG(salary) AS median
        FROM sorted_salaries
        WHERE row_asc BETWEEN (SELECT (n + 1) / 2 FROM total_count) 
                          AND (SELECT (n + 2) / 2 FROM total_count)
    ),
    top_10_percent AS (
        SELECT SUM(salary) AS top_sum
        FROM (
            SELECT salary
            FROM salaries
            ORDER BY salary DESC
            LIMIT (SELECT (n + 9) / 10 FROM total_count)
        )
    )
    SELECT 
        (SELECT COUNT(*) FROM salaries WHERE salary < 5000) AS poor_count,
        (SELECT AVG(salary) FROM salaries) AS average_salary,
        (SELECT median FROM median_salary) AS median_salary,
        ROUND(
            100.0 * (SELECT top_sum FROM top_10_percent) / 
            (SELECT total - (SELECT top_sum FROM top_10_percent) FROM total_sum),
            2
        ) AS F_percentage
    """

    # Выполняем запрос
    cursor.execute(query)
    result = cursor.fetchone()

    # Закрываем соединение
    conn.close()

    # Выводим результаты
    print(f"Количество людей за чертой бедности: {result[0]}")
    print(f"Средняя зарплата по острову: {result[1]:.2f} гульденов")
    print(f"Медианная зарплата по острову: {result[2]:.2f} гульденов")
    print(f"Коэффициент социального неравенства F: {result[3]:.2f}%")


if __name__ == "__main__":
    analyze_income_data()