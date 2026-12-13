"""
DAY 27: Exception Handling (try-except-else-finally), raise & Custom Exceptions
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
def safe_divide(a: float, b: float) -> float | None:
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return None
    except TypeError as err:
        print(f"Type Error: {err}")
        return None
    else:
        print(f"Success: {a} / {b} = {result:.2f}")
        return result
    finally:
        print("  [finally] Division attempt logged.")

safe_divide(20, 4)
safe_divide(20, 0)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Domain-Specific Custom Exceptions
print("\n--- PRACTICE 1: CUSTOM BANKING EXCEPTIONS ---")
class BankingError(Exception):
    """Base exception for banking operations."""

class InsufficientFundsError(BankingError):
    pass

class InvalidAmountError(BankingError):
    pass

def process_withdrawal(balance: float, amount: float) -> float:
    if amount <= 0:
        raise InvalidAmountError(f"Amount Rs.{amount} must be greater than zero.")
    if amount > balance:
        raise InsufficientFundsError(f"Cannot withdraw Rs.{amount}; available balance is Rs.{balance}.")
    return balance - amount

for amt in [500, -50, 3000]:
    try:
        new_bal = process_withdrawal(1500.0, amt)
        print(f"Withdrew Rs.{amt} -> New Balance: Rs.{new_bal}")
    except BankingError as e:
        print(f"Transaction Declined ({type(e).__name__}): {e}")

# Practice 2: Resilient Batch Data Parser
print("\n--- PRACTICE 2: RESILIENT BATCH PARSER ---")
raw_records = ["100", "250.5", "corrupted_data", "400", None, "75"]
valid_numbers = []
error_count = 0

for entry in raw_records:
    try:
        valid_numbers.append(float(entry))
    except (ValueError, TypeError):
        error_count += 1

print(f"Valid Numbers: {valid_numbers} | Sum: {sum(valid_numbers)} | Skipped Errors: {error_count}")
