from dataclasses import dataclass
from datetime import datetime


@dataclass
class Expense:
    timestamp: datetime
    category: str
    amount: float

    @classmethod
    def from_line(cls, line: str) -> "Expense":
        parts = line.strip().split("|")
        return cls(
            timestamp=datetime.strptime(parts[0].strip(), "%Y-%m-%d %H:%M:%S"),
            category=parts[1].strip(),
            amount=float(parts[2].strip()),
        )

    def to_line(self) -> str:
        ts = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        return f"{ts} | {self.category} | {self.amount}\n"


@dataclass
class Report:
    total: float
    by_category: dict[str, float]
    count: int
