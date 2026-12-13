"""
DAY 4: Arithmetic, Assignment, Bitwise Operators & Operator Precedence
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
a, b = 23, 5
print(f"a = {a}, b = {b}")
print("Addition (+):       ", a + b)
print("Subtraction (-):    ", a - b)
print("Multiplication (*): ", a * b)
print("True Division (/):  ", a / b)
print("Floor Division (//):", a // b)
print("Modulus (%):        ", a % b)
print("Exponentiation (**):", 2 ** 8)

# Compound Assignment Operators
balance = 1000
balance += 500
balance -= 200
balance *= 2
balance //= 3
print("Updated Balance after compound ops:", balance)

# Operator Precedence (PEMDAS: () -> ** -> *,/,//,% -> +,-)
expr = 10 + 3 * 2 ** 3 - 4 // 2
print("Precedence result (10 + 3 * 8 - 2):", expr)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Seconds into Hours, Minutes, and Seconds
print("\n--- PRACTICE 1: TIME CONVERTER ---")
total_seconds = 7385
hours = total_seconds // 3600
remaining_after_hours = total_seconds % 3600
minutes = remaining_after_hours // 60
seconds = remaining_after_hours % 60
print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s")

# Practice 2: Compound Interest Calculator
print("\n--- PRACTICE 2: COMPOUND INTEREST ---")
principal = 50000.0
rate_percent = 8.5
years = 3
amount = principal * ((1 + rate_percent / 100) ** years)
interest = amount - principal
print(f"Principal: Rs.{principal:.2f} | Total: Rs.{amount:.2f} | Interest: Rs.{interest:.2f}")

# Practice 3: ATM Note Breakdown (Rs. 1000, 500, 100, 50)
print("\n--- PRACTICE 3: ATM CASH DISPENSER ---")
withdraw_amt = 4850
n1000 = withdraw_amt // 1000
rem = withdraw_amt % 1000
n500 = rem // 500
rem %= 500
n100 = rem // 100
rem %= 100
n50 = rem // 50
print(f"Amount Rs.{withdraw_amt} -> 1000x{n1000}, 500x{n500}, 100x{n100}, 50x{n50}")
