"""
DAY 19: Recursion, Closures, LEGB Scope Rule, global & nonlocal
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. LEGB Scope: Local -> Enclosing -> Global -> Built-in
app_mode = "GLOBAL_MODE"

def outer_scope():
    app_mode = "ENCLOSING_MODE"
    def inner_scope():
        app_mode = "LOCAL_MODE"
        print("Inside inner (Local wins):", app_mode)
    inner_scope()
    print("Inside outer (Enclosing):", app_mode)

outer_scope()
print("At module level (Global):", app_mode)

# 2. Recursion with base case
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("Factorial(6):", factorial(6))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Recursive Binary Search
print("\n--- PRACTICE 1: RECURSIVE BINARY SEARCH ---")
def binary_search(arr: list[int], target: int, low: int, high: int) -> int:
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)

sorted_data = [5, 12, 19, 27, 34, 48, 59, 73]
print("Index of 34:", binary_search(sorted_data, 34, 0, len(sorted_data) - 1))
print("Index of 99:", binary_search(sorted_data, 99, 0, len(sorted_data) - 1))

# Practice 2: Closure-based Rate Limiter / Call Counter
print("\n--- PRACTICE 2: CLOSURE CALL COUNTER ---")
def make_limited_runner(max_calls: int):
    calls = 0
    def run(task_name: str):
        nonlocal calls
        if calls >= max_calls:
            return f"Blocked '{task_name}': Limit ({max_calls}) reached!"
        calls += 1
        return f"Executed '{task_name}' (Call {calls}/{max_calls})"
    return run

runner = make_limited_runner(2)
print(runner("Sync Data"))
print(runner("Send Email"))
print(runner("Backup DB"))

# Practice 3: Recursive Sum of Nested Lists
print("\n--- PRACTICE 3: RECURSIVE NESTED SUM ---")
def deep_sum(items) -> int:
    total = 0
    for el in items:
        if isinstance(el, list):
            total += deep_sum(el)
        else:
            total += el
    return total

print("Deep sum of [1, [2, 3], [4, [5, 6]]]:", deep_sum([1, [2, 3], [4, [5, 6]]]))
