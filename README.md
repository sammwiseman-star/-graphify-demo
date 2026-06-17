# graphify-demo

Учебный трекер расходов на Python. Создан как демонстрационный проект для изучения работы с [Claude Code](https://claude.ai/code) и [Graphify](https://github.com/safishamsi/graphify).

## Возможности

- Добавление расходов по категориям
- Отчёт с разбивкой по категориям и процентами
- Удаление записей

## Запуск

```bash
python main.py
```

```
1 — добавить расход
2 — показать отчёт
3 — удалить расход
```

Данные сохраняются в `expenses.txt` в формате:
```
2026-06-17 12:00:00 | Продукты | 1200.0
```

## Структура

```
├── models.py    # Dataclasses: Expense, Report
├── storage.py   # Чтение/запись/удаление из expenses.txt
├── reports.py   # Подсчёт итогов и форматирование отчёта
└── main.py      # CLI меню
```

## Graphify — граф знаний проекта

Проект включает граф знаний построенный инструментом [Graphify](https://github.com/safishamsi/graphify):

```bash
# Установить Graphify
pip install graphifyy

# Построить граф
graphify .

# Задать вопрос о коде
graphify query "как работает удаление расхода"

# Визуальный граф в браузере
start graphify-out/graph.html
```

Граф: 29 узлов · 60 рёбер · 5 сообществ

## Требования

- Python 3.12+
- Сторонних зависимостей нет
