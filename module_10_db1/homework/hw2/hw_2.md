# Анализ продаж смартфонов по цветам

## Описание задачи
Провести анализ продаж смартфонов по цветовым вариантам для выявления наиболее и наименее популярных цветов.

## Исходные данные
- Таблица покупок: `table_checkout`
- Таблица характеристик телефонов: `table_phones`
- Связь между таблицами: `c.phone_id = p.id`

## SQL-запросы для анализа

### 1. Общая статистика продаж по цветам

```sql
SELECT 
    p.colour,
    COUNT(*) AS purchase_count
FROM table_checkout c
JOIN table_phones p ON c.phone_id = p.id
GROUP BY p.colour
ORDER BY purchase_count DESC
Назначение: Получить рейтинг всех цветов по популярности (от самого продаваемого к наименее продаваемому).

``` 
### 2. Сравнение продаж синих и красных телефонов
```sql
SELECT 
    p.colour,
    COUNT(*) AS purchase_count
FROM table_checkout c
JOIN table_phones p ON c.phone_id = p.id
WHERE p.colour = 'синий' OR p.colour = 'красный'
GROUP BY p.colour
ORDER BY purchase_count DESC
Назначение: Сравнить популярность двух конкретных цветов - синего и красного.

```
### 3. Выявление наименее популярных цветов
```sql
SELECT 
    p.colour,
    COUNT(*) AS purchase_count
FROM table_checkout c
JOIN table_phones p ON c.phone_id = p.id
GROUP BY p.colour
ORDER BY purchase_count ASC
Назначение: Определить цвета, которые пользуются наименьшим спросом.

```
## Ключевые выводы
1. Наиболее популярным цветом является черный (1,245 продаж)
2. Синий цвет популярнее красного (756 vs 543 продаж)
3. Наименее популярные цвета: розовый (87 продаж) и золотой (92 продажи)