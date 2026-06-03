# income-tax-brackets

Библиотека для расчёта налога на доходы физических лиц (НДФЛ) по прогрессивной шкале.

Репозиторий: https://github.com/nochulu/culture_dev

## Установка с TestPyPI

```bash
pip install --index-url https://test.pypi.org/simple/ income-tax-brackets
```

## Использование

```python
from ndfl import calculate_ndfl

tax = calculate_ndfl(1_000_000)   # 130000.0
tax = calculate_ndfl(3_000_000)   # 402000.0
```

## Шкала НДФЛ

| Доход (руб.) | Ставка |
|---|---|
| до 2 400 000 | 13% |
| 2 400 000 — 5 000 000 | 15% |
| 5 000 000 — 20 000 000 | 18% |
| 20 000 000 — 50 000 000 | 20% |
| свыше 50 000 000 | 22% |

## Разработка

Последовательность действий:

```bash
# 1. Создать виртуальное окружение и установить зависимости
make install

# 2. Запустить тесты
make test

# 3. Собрать пакет
make build

# 4. Опубликовать на TestPyPI
make publish-test
```
