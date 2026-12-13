"""
DAY 18: First-Class Functions, lambda, map(), filter(), reduce() & Higher-Order Functions
"""

from functools import reduce

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. Functions as first-class objects
def shout(text: str) -> str:
    return text.upper() + "!"

formatter = shout
print("First-class call:", formatter("python rocks"))

# 2. lambda, map, filter, reduce
nums = [1, 2, 3, 4, 5, 6]
squared = list(map(lambda x: x ** 2, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
product = reduce(lambda acc, x: acc * x, nums)

print("Map (squared):", squared)
print("Filter (evens):", evens)
print("Reduce (product):", product)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Data Pipeline with map + filter + reduce
print("\n--- PRACTICE 1: SALES DATA PIPELINE ---")
raw_orders = [450, 1200, 3200, 800, 5400, 1500]
qualifying = list(filter(lambda amt: amt >= 1000, raw_orders))
discounted = list(map(lambda amt: round(amt * 0.90, 2), qualifying))
total_revenue = reduce(lambda a, b: a + b, discounted, 0.0)
print(f"Qualifying: {qualifying} -> Discounted: {discounted} -> Total: Rs.{total_revenue}")

# Practice 2: Custom Higher-Order Function (apply_steps)
print("\n--- PRACTICE 2: HIGHER-ORDER PIPELINE ---")
def apply_steps(value, *funcs):
    for fn in funcs:
        value = fn(value)
    return value

result = apply_steps(
    "   python_30_days   ",
    str.strip,
    lambda s: s.replace("_", " "),
    str.title,
)
print("Pipeline Output:", result)

# Practice 3: Multi-Key Sorting with lambda
print("\n--- PRACTICE 3: MULTI-KEY SORTING ---")
tasks = [
    {"title": "Write tests", "priority": 2, "hours": 3},
    {"title": "Fix login bug", "priority": 1, "hours": 2},
    {"title": "Update docs", "priority": 2, "hours": 1},
]
ordered_tasks = sorted(tasks, key=lambda t: (t["priority"], t["hours"]))
for t in ordered_tasks:
    print(f"P{t['priority']} ({t['hours']}h) -> {t['title']}")
