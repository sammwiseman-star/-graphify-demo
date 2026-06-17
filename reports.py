from models import Expense, Report


def build_report(expenses: list[Expense]) -> Report:
    by_category: dict[str, float] = {}
    total = 0.0
    for e in expenses:
        by_category[e.category] = by_category.get(e.category, 0.0) + e.amount
        total += e.amount
    return Report(total=total, by_category=by_category, count=len(expenses))


def format_report(report: Report) -> str:
    lines = [f"Всего записей: {report.count}", f"Итого: {report.total:.2f} руб.", ""]
    for cat, amt in sorted(report.by_category.items(), key=lambda x: -x[1]):
        pct = (amt / report.total * 100) if report.total else 0
        lines.append(f"  {cat}: {amt:.2f} руб. ({pct:.1f}%)")
    return "\n".join(lines)


def top_category(report: Report) -> str | None:
    if not report.by_category:
        return None
    return max(report.by_category, key=lambda c: report.by_category[c])
