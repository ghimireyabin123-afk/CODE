"""
DAY 22: Inheritance, super(), Method Overriding, Polymorphism & Dunder Methods
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
class Employee:
    def __init__(self, name: str, base_salary: float):
        self.name = name
        self.base_salary = base_salary

    def calculate_pay(self) -> float:
        return self.base_salary

    def __str__(self) -> str:
        return f"Employee({self.name}, Pay=Rs.{self.calculate_pay():,.2f})"

class Manager(Employee):
    def __init__(self, name: str, base_salary: float, bonus: float):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def calculate_pay(self) -> float:
        return super().calculate_pay() + self.bonus

staff = [Employee("Ramesh", 50000), Manager("Anjali", 75000, 15000)]
for person in staff:
    print(person)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Vehicle -> Motorcycle & ElectricCar Hierarchy
print("\n--- PRACTICE 1: VEHICLE FLEET ---")
class Vehicle:
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model

    def start_engine(self) -> str:
        return f"{self.brand} {self.model} ready."

class Motorcycle(Vehicle):
    def __init__(self, brand: str, model: str, cc: int):
        super().__init__(brand, model)
        self.cc = cc

    def start_engine(self) -> str:
        return f"{self.brand} {self.model} ({self.cc}cc) roars to life!"

class ElectricCar(Vehicle):
    def __init__(self, brand: str, model: str, battery_kwh: int):
        super().__init__(brand, model)
        self.battery_kwh = battery_kwh

    def start_engine(self) -> str:
        return f"{self.brand} {self.model} ({self.battery_kwh}kWh) powers on silently."

for v in [Motorcycle("Yamaha", "MT-15", 155), ElectricCar("BYD", "Atto 3", 60)]:
    print(v.start_engine())

# Practice 2: Custom Vector2D with Magic/Dunder Methods (__add__, __eq__, __repr__)
print("\n--- PRACTICE 2: VECTOR2D DUNDER METHODS ---")
class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __repr__(self) -> str:
        return f"Vector2D({self.x}, {self.y})"

v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)
v3 = v1 + v2
print(f"{v1} + {v2} = {v3} | Equal to Vector2D(4, 6)? {v3 == Vector2D(4, 6)}")
