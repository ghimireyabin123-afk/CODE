"""
DAY 30: Capstone Project - Complete Personal Finance & Task Manager (Full Course Proof)
Combines: OOP, Dataclasses, Type Hints, JSON Persistence, Exception Handling,
"""

import json
from dataclasses import asdict, dataclass
from datetime import date
from functools import wraps
from pathlib import Path


# ==============================================================================
# PART 1: ARCHITECTURE & DECORATORS (CORE SYSTEM DESIGN)
# ==============================================================================
class LedgerError(Exception):
    """Custom exception for invalid ledger operations."""


def audit_action(func):
    """Decorator to log state-changing operations."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[AUDIT] Executed '{func.__name__}' successfully.")
        return result
    return wrapper


@dataclass
class LedgerEntry:
    entry_id: int
    entry_type: str  # "INCOME" or "EXPENSE"
    title: str
    category: str
    amount: float
    created_on: str


# ==============================================================================
# PART 2: CAPSTONE APPLICATION (FULL PROOF OF 30-DAY PYTHON MASTERY)
# ==============================================================================
class PersonalLedger:
    def __init__(self, storage_path: str = "day30_capstone_ledger.json"):
        self.filepath = Path(storage_path)
        self.entries: list[LedgerEntry] = self._load()

    def _load(self) -> list[LedgerEntry]:
        if not self.filepath.exists():
            return []
        try:
            raw_list = json.loads(self.filepath.read_text(encoding="utf-8"))
            return [LedgerEntry(**item) for item in raw_list]
        except (json.JSONDecodeError, TypeError):
            return []

    def _save(self) -> None:
        serialized = [asdict(entry) for entry in self.entries]
        self.filepath.write_text(json.dumps(serialized, indent=2), encoding="utf-8")

    @audit_action
    def add_entry(self, entry_type: str, title: str, category: str, amount: float) -> LedgerEntry:
        normalized_type = entry_type.strip().upper()
        if normalized_type not in {"INCOME", "EXPENSE"}:
            raise LedgerError("entry_type must be 'INCOME' or 'EXPENSE'.")
        if not title.strip():
            raise LedgerError("Title cannot be empty.")
        if amount <= 0:
            raise LedgerError("Amount must be greater than 0.")

        next_id = max((e.entry_id for e in self.entries), default=0) + 1
        record = LedgerEntry(
            entry_id=next_id,
            entry_type=normalized_type,
            title=title.strip(),
            category=category.strip().title() or "General",
            amount=round(float(amount), 2),
            created_on=str(date.today()),
        )
        self.entries.append(record)
        self._save()
        return record

    @property
    def total_income(self) -> float:
        return sum(e.amount for e in self.entries if e.entry_type == "INCOME")

    @property
    def total_expense(self) -> float:
        return sum(e.amount for e in self.entries if e.entry_type == "EXPENSE")

    @property
    def net_balance(self) -> float:
        return round(self.total_income - self.total_expense, 2)

    def category_breakdown(self) -> dict[str, float]:
        breakdown: dict[str, float] = {}
        for e in self.entries:
            if e.entry_type == "EXPENSE":
                breakdown[e.category] = breakdown.get(e.category, 0.0) + e.amount
        return breakdown

    def print_dashboard(self) -> None:
        print("\n" + "=" * 62)
        print("        30-DAY PYTHON CAPSTONE: PERSONAL LEDGER REPORT        ")
        print("=" * 62)
        print(f"{'ID':<4}{'DATE':<12}{'TYPE':<9}{'CATEGORY':<13}{'TITLE':<14}{'AMOUNT':>10}")
        print("-" * 62)
        for e in self.entries:
            sign = "+" if e.entry_type == "INCOME" else "-"
            print(
                f"{e.entry_id:<4}{e.created_on:<12}{e.entry_type:<9}"
                f"{e.category:<13}{e.title:<14}{sign}{e.amount:>9,.2f}"
            )
        print("-" * 62)
        print(f"Total Income:  Rs.{self.total_income:,.2f}")
        print(f"Total Expense: Rs.{self.total_expense:,.2f}")
        print(f"Net Balance:   Rs.{self.net_balance:,.2f}")
        print("Expense Breakdown by Category:", self.category_breakdown())
        print("=" * 62)


if __name__ == "__main__":
    ledger = PersonalLedger()

    if not ledger.entries:
        ledger.add_entry("INCOME", "Freelance API", "Work", 25000)
        ledger.add_entry("EXPENSE", "Python Books", "Education", 1850)
        ledger.add_entry("EXPENSE", "Bike Fuel", "Travel", 1400)
        ledger.add_entry("EXPENSE", "Team Lunch", "Food", 950)

    try:
        ledger.add_entry("EXPENSE", "Invalid Test", "Misc", -100)
    except LedgerError as err:
        print(f"[VALIDATION CAUGHT] {err}")

    ledger.print_dashboard()
