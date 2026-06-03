# Спецификация

## Формат входных данных

CSV строка: `name,category,price,quantity`

## Функции

- `_row(line)` — разбирает строку в словарь
- `total(data, discount)` — считает итоговую сумму
- `find_big(data, threshold)` — крупные продажи
- `by_category(data, category)` — фильтр по категории
