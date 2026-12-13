"""
DAY 21: Object-Oriented Programming (OOP) - Classes, Objects, __init__, self & Attributes
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
class Developer:
    community = "Python Nepal"

    def __init__(self, name: str, primary_lang: str):
        self.name = name
        self.primary_lang = primary_lang

    def profile(self) -> str:
        return f"{self.name} codes in {self.primary_lang} ({Developer.community})"

dev1 = Developer("Yabin", "Python")
dev2 = Developer("Sita", "TypeScript")
print(dev1.profile())
print(dev2.profile())


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: BankAccount Class with Transaction History
print("\n--- PRACTICE 1: BANK ACCOUNT OOP ---")
class BankAccount:
    bank_name = "Himalayan Digital Bank"

    def __init__(self, account_holder: str, initial_balance: float = 0.0):
        self.account_holder = account_holder
        self.balance = initial_balance
        self.history: list[str] = [f"Opened with Rs.{initial_balance:.2f}"]

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            self.history.append(f"Deposited +Rs.{amount:.2f}")

    def withdraw(self, amount: float) -> bool:
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrew -Rs.{amount:.2f}")
            return True
        self.history.append(f"Failed withdrawal Rs.{amount:.2f}")
        return False

    def statement(self) -> None:
        print(f"Account: {self.account_holder} | Balance: Rs.{self.balance:.2f}")
        for entry in self.history:
            print("  -", entry)

acc = BankAccount("Yabin Ghimire", 5000)
acc.deposit(2500)
acc.withdraw(1800)
acc.withdraw(9000)
acc.statement()

# Practice 2: Library Book Inventory Class
print("\n--- PRACTICE 2: LIBRARY BOOK CLASS ---")
class Book:
    def __init__(self, title: str, author: str, copies: int):
        self.title = title
        self.author = author
        self.copies = copies

    def borrow(self) -> str:
        if self.copies > 0:
            self.copies -= 1
            return f"Borrowed '{self.title}'. Remaining copies: {self.copies}"
        return f"'{self.title}' is currently out of stock."

b1 = Book("Fluent Python", "Luciano Ramalho", 2)
print(b1.borrow())
print(b1.borrow())
print(b1.borrow())
