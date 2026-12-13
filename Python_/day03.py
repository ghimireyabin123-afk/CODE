"""
DAY 3: Core Data Types (int, float, complex, str, bool, None) & Type Casting
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. Numeric types: int, float, complex
count = 42
pi_approx = 3.14159
impedance = 4 + 3j

# 2. Text, Boolean, and NoneType
language = "Python 3"
is_compiled = False
not_assigned = None

for item in (count, pi_approx, impedance, language, is_compiled, not_assigned):
    print(f"Value: {item!r:15} -> Type: {type(item).__name__}")

# 3. Explicit Type Conversion (Type Casting)
str_num = "150"
str_decimal = "49.95"
converted_sum = int(str_num) + float(str_decimal)
print("Converted Sum:", converted_sum)

# 4. Mutability check via id() (Memory address)
num = 10
print("id(num) before:", id(num))
num = num + 5
print("id(num) after: ", id(num), "(New int object created because int is immutable)")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: E-Commerce Cart Type Conversion & Bill
print("\n--- PRACTICE 1: SHOPPING CART BILL ---")
item_price_str = "1299.50"
quantity_str = "2"
discount_str = "150"

subtotal = float(item_price_str) * int(quantity_str)
final_payable = subtotal - float(discount_str)
print(f"Subtotal: Rs.{subtotal:.2f} | Final Payable: Rs.{final_payable:.2f}")

# Practice 2: Complex Number Magnitude & Real/Imaginary Parts
print("\n--- PRACTICE 2: COMPLEX NUMBERS ---")
z1 = 3 + 4j
z2 = 1 - 2j
z_sum = z1 + z2
print(f"z1={z1}, z2={z2} -> Sum={z_sum}, Real={z_sum.real}, Imag={z_sum.imag}, Magnitude={abs(z1)}")

# Practice 3: Truthiness & Boolean Casting Table
print("\n--- PRACTICE 3: BOOLEAN CASTING ---")
test_values = [0, 1, -5, 0.0, "", "Nepal", None, [], [0]]
for val in test_values:
    print(f"bool({val!r:8}) -> {bool(val)}")
