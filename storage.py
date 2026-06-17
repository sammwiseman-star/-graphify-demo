from pathlib import Path
from models import Expense


STORAGE_FILE = Path("expenses.txt")


def load_expenses() -> list[Expense]:
    if not STORAGE_FILE.exists():
        return []
    lines = STORAGE_FILE.read_text(encoding="utf-8-sig").splitlines()
    return [Expense.from_line(l) for l in lines if l.strip()]


def save_expense(expense: Expense) -> None:
    with STORAGE_FILE.open("a", encoding="utf-8") as f:
        f.write(expense.to_line())


def delete_expense(index: int) -> bool:
    expenses = load_expenses()
    if index < 0 or index >= len(expenses):
        return False
    del expenses[index]
    STORAGE_FILE.write_text(
        "".join(e.to_line() for e in expenses), encoding="utf-8"
    )
    return True
