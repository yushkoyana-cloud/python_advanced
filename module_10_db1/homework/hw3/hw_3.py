import sqlite3

with sqlite3.connect("hw_3_database.db") as conn:
    cursor = conn.cursor()

    # Вопрос 1: Количество записей в каждой таблице
    tables = ['table_1', 'table_2', 'table_3']
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"В таблице {table} содержится {count} записей")

    # Вопрос 2: Количество уникальных записей в table_1
    cursor.execute("SELECT COUNT(DISTINCT value) FROM table_1")
    unique_count = cursor.fetchone()[0]
    print(f"В таблице table_1 содержится {unique_count} уникальных записей")

    # Вопрос 3: Записи из table_1, которые встречаются в table_2
    cursor.execute("""
        SELECT COUNT(*) 
        FROM table_1 
        WHERE value IN (SELECT value FROM table_2)
    """)
    common_with_table_2 = cursor.fetchone()[0]
    print(f"Записей из table_1, которые встречаются в table_2: {common_with_table_2}")

    # Вопрос 4: Записи из table_1, которые встречаются и в table_2, и в table_3
    cursor.execute("""
        SELECT COUNT(*) 
        FROM table_1 
        WHERE value IN (SELECT value FROM table_2) 
        AND value IN (SELECT value FROM table_3)
    """)
    common_with_both = cursor.fetchone()[0]
    print(f"Записей из table_1, которые встречаются и в table_2, и в table_3: {common_with_both}")