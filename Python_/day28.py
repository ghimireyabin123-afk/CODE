"""
DAY 28: Decorators (@wraps), Generators (yield), Context Managers & Regex (re)
"""

import re
import time
from contextlib import contextmanager
from functools import wraps

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
def fibonacci_stream(count: int):
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b

print("Fibonacci Generator:", list(fibonacci_stream(8)))

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"[LOG] {func.__name__} executed in {elapsed:.3f} ms")
        return result
    return wrapper

@log_execution
def compute_total(n: int) -> int:
    return sum(range(1, n + 1))

print("Computed Total:", compute_total(50000))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Retry Decorator for Unreliable Operations
print("\n--- PRACTICE 1: RETRY DECORATOR ---")
def retry(max_attempts: int = 3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except RuntimeError as err:
                    print(f"  Attempt {attempt} failed: {err}")
                    if attempt == max_attempts:
                        raise
        return wrapper
    return decorator

state = {"tries": 0}

@retry(max_attempts=3)
def unstable_fetch():
    state["tries"] += 1
    if state["tries"] < 3:
        raise RuntimeError("Temporary network glitch")
    return "Payload received on attempt 3!"

print("Result:", unstable_fetch())

# Practice 2: Custom Context Manager for Step Timing
print("\n--- PRACTICE 2: CONTEXT MANAGER ---")
@contextmanager
def timed_section(label: str):
    t0 = time.perf_counter()
    print(f">> Entering [{label}]")
    try:
        yield
    finally:
        print(f"<< Exiting [{label}] ({(time.perf_counter() - t0) * 1000:.2f} ms)")

# Practice 3: Regex Data Extractor (Emails, Phones, Order IDs)
with timed_section("Regex Extraction"):
    raw_text = (
        "Customer Yabin (9841234567, yabin.dev@gmail.com) placed order ORD-2026-884 "
        "and backup contact 9801122334 / support@python-nepal.org."
    )
    phones = re.findall(r"\b9[78]\d{8}\b", raw_text)
    emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", raw_text)
    orders = re.findall(r"\bORD-\d{4}-\d+\b", raw_text)
    print("Phones:", phones)
    print("Emails:", emails)
    print("Orders:", orders)
