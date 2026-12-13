"""
DAY 11: for Loops, range(), enumerate(), zip() & Nested Loops
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. range(start, stop, step)
print("Range step 2:", list(range(2, 11, 2)))

# 2. enumerate() for index + value
languages = ["Python", "JavaScript", "SQL"]
for index, lang in enumerate(languages, start=1):
    print(f"{index}. {lang}")

# 3. zip() for parallel iteration
students = ["Aarav", "Sita", "Bikash"]
marks = [88, 94, 79]
for name, mark in zip(students, marks):
    print(f"{name} scored {mark}")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Multiplication Table Generator
print("\n--- PRACTICE 1: MULTIPLICATION TABLE (7) ---")
num = 7
for i in range(1, 11):
    print(f"{num} x {i:2} = {num * i:2}")

# Practice 2: FizzBuzz (1 to 20)
print("\n--- PRACTICE 2: FIZZBUZZ (1-20) ---")
fizzbuzz_out = []
for n in range(1, 21):
    if n % 3 == 0 and n % 5 == 0:
        fizzbuzz_out.append("FizzBuzz")
    elif n % 3 == 0:
        fizzbuzz_out.append("Fizz")
    elif n % 5 == 0:
        fizzbuzz_out.append("Buzz")
    else:
        fizzbuzz_out.append(str(n))
print(", ".join(fizzbuzz_out))

# Practice 3: Nested Loop Pattern (Pyramid)
print("\n--- PRACTICE 3: STAR PYRAMID ---")
rows = 5
for r in range(1, rows + 1):
    spaces = " " * (rows - r)
    stars = "*" * (2 * r - 1)
    print(spaces + stars)
