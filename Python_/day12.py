"""
DAY 12: while Loops, break, continue, pass, Loop-else & Iterators
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. while loop with else (else runs ONLY if loop wasn't exited via break)
attempts = 3
while attempts > 0:
    print(f"Checking connection... attempts left: {attempts}")
    attempts -= 1
else:
    print("All checks completed cleanly without break.")

# 2. Iterator protocol: iter() and next()
nums = [100, 200, 300]
it = iter(nums)
print("Manual next():", next(it), next(it), next(it))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Number Reverser & Digit Sum using while loop
print("\n--- PRACTICE 1: REVERSE NUMBER & SUM DIGITS ---")
original_num = 58294
temp = original_num
reversed_num = 0
digit_sum = 0

while temp > 0:
    digit = temp % 10
    reversed_num = reversed_num * 10 + digit
    digit_sum += digit
    temp //= 10

print(f"Original: {original_num} -> Reversed: {reversed_num} | Digit Sum: {digit_sum}")

# Practice 2: Command Stream Processor (continue & break)
print("\n--- PRACTICE 2: COMMAND STREAM PROCESSOR ---")
commands = ["  ", "ping", "#comment", "status", "exit", "deploy"]
executed = []
for cmd in commands:
    clean = cmd.strip()
    if not clean or clean.startswith("#"):
        continue
    if clean == "exit":
        print("Exit signal received. Stopping loop.")
        break
    executed.append(clean)
print("Executed Commands:", executed)

# Practice 3: Prime Search with while-else
print("\n--- PRACTICE 3: PRIME CHECK WITH WHILE-ELSE ---")
target = 29
divisor = 2
while divisor * divisor <= target:
    if target % divisor == 0:
        print(f"{target} is NOT prime (divisible by {divisor})")
        break
    divisor += 1
else:
    print(f"{target} IS a prime number!")
