"""
DAY 8: Control Flow (if, elif, else), Nested Conditionals & Ternary Operator
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
temperature = 28

if temperature > 35:
    print("Weather: Very Hot")
elif temperature >= 20:
    print("Weather: Pleasant")
elif temperature >= 10:
    print("Weather: Cool")
else:
    print("Weather: Cold")

# Nested Conditionals
has_ticket = True
has_id = True
if has_ticket:
    if has_id:
        print("Gate Check: Entry Approved!")
    else:
        print("Gate Check: ID required.")
else:
    print("Gate Check: Please buy a ticket first.")

# Ternary Conditional Expression
score = 68
result_label = "Passed" if score >= 40 else "Failed"
print(f"Score {score}: {result_label}")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Academic Division & GPA Evaluator
print("\n--- PRACTICE 1: GRADE EVALUATOR ---")
marks_obtained = 83.5
if marks_obtained < 0 or marks_obtained > 100:
    grade = "Invalid Marks"
elif marks_obtained >= 80:
    grade = "Distinction (A)"
elif marks_obtained >= 60:
    grade = "First Division (B)"
elif marks_obtained >= 50:
    grade = "Second Division (C)"
elif marks_obtained >= 40:
    grade = "Pass (D)"
else:
    grade = "Fail (F)"
print(f"Percentage: {marks_obtained}% -> {grade}")

# Practice 2: Leap Year Checker
print("\n--- PRACTICE 2: LEAP YEAR CHECKER ---")
year = 2028
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Year {year} is Leap Year? {is_leap}")

# Practice 3: Progressive Electricity Tariff Calculator
print("\n--- PRACTICE 3: ELECTRICITY BILL ---")
units_used = 165
if units_used <= 50:
    bill_amount = units_used * 5
elif units_used <= 150:
    bill_amount = (50 * 5) + (units_used - 50) * 8
else:
    bill_amount = (50 * 5) + (100 * 8) + (units_used - 150) * 12
print(f"Units Consumed: {units_used} -> Total Bill: Rs.{bill_amount}")
