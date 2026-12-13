"""
DAY 23: Encapsulation, @property (Getters/Setters), @classmethod & @staticmethod
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
class Product:
    tax_rate = 0.13

    def __init__(self, name: str, price: float):
        self.name = name
        self._price = 0.0
        self.price = price

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value

    @property
    def price_with_tax(self) -> float:
        return round(self._price * (1 + self.tax_rate), 2)

    @classmethod
    def update_tax_rate(cls, new_rate: float) -> None:
        cls.tax_rate = new_rate

    @staticmethod
    def format_npr(amount: float) -> str:
        return f"NPR {amount:,.2f}"

item = Product("Monitor", 25000)
print(item.name, "-> With Tax:", Product.format_npr(item.price_with_tax))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Secure Digital Wallet with Alternate Constructor (@classmethod)
print("\n--- PRACTICE 1: DIGITAL WALLET ---")
class DigitalWallet:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.__balance = 0.0
        self.balance = balance

    @property
    def balance(self) -> float:
        return self.__balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("Wallet balance cannot drop below 0!")
        self.__balance = value

    @classmethod
    def from_csv_record(cls, record: str) -> "DigitalWallet":
        name, bal = record.split(",")
        return cls(name.strip(), float(bal.strip()))

    @staticmethod
    def is_valid_amount(amt: float) -> bool:
        return amt > 0

w = DigitalWallet.from_csv_record("Yabin, 3500.0")
if DigitalWallet.is_valid_amount(1200):
    w.balance += 1200
print(f"Owner: {w.owner} | Protected Balance: Rs.{w.balance:.2f}")

# Practice 2: Temperature Class with Two-Way Sync (Celsius <-> Fahrenheit)
print("\n--- PRACTICE 2: TEMPERATURE SYNC ---")
class Temperature:
    def __init__(self, celsius: float = 0.0):
        self.celsius = celsius

    @property
    def fahrenheit(self) -> float:
        return round((self.celsius * 9 / 5) + 32, 2)

    @fahrenheit.setter
    def fahrenheit(self, f_val: float) -> None:
        self.celsius = round((f_val - 32) * 5 / 9, 2)

temp = Temperature(25)
print(f"25°C -> {temp.fahrenheit}°F")
temp.fahrenheit = 98.6
print(f"98.6°F -> {temp.celsius}°C")
