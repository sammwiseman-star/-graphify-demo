import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")

from models import Expense
from storage import load_expenses, save_expense, delete_expense
from reports import build_report, format_report, top_category


def add_expense() -> None:
    category = input("Категория: ")
    amount = float(input("Сумма: "))
    expense = Expense(timestamp=datetime.now(), category=category, amount=amount)
    save_expense(expense)
    print(f"Записано: {expense.to_line().strip()}")


def show_report() -> None:
    expenses = load_expenses()
    if not expenses:
        print("Нет записей.")
        return
    report = build_report(expenses)
    print(format_report(report))
    top = top_category(report)
    if top:
        print(f"\nБольше всего тратите на: {top}")


def remove_expense() -> None:
    expenses = load_expenses()
    if not expenses:
        print("Нет записей.")
        return
    for i, e in enumerate(expenses):
        print(f"  {i + 1}. {e.timestamp.strftime('%Y-%m-%d %H:%M')} | {e.category} | {e.amount} руб.")
    raw = input("Номер для удаления (0 — отмена): ").strip()
    if not raw.isdigit():
        print("Неверный ввод.")
        return
    n = int(raw)
    if n == 0:
        return
    if delete_expense(n - 1):
        print(f"Запись #{n} удалена.")
    else:
        print("Запись не найдена.")


def main() -> None:
    print("1 — добавить расход")
    print("2 — показать отчёт")
    print("3 — удалить расход")
    choice = input("Выбор: ").strip()
    if choice == "1":
        add_expense()
    elif choice == "2":
        show_report()
    elif choice == "3":
        remove_expense()
    else:
        print("Неверный выбор.")


if __name__ == "__main__":
    main()
