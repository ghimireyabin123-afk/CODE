"""
DAY 16: Sets, Frozensets & collections Module (Counter, defaultdict, deque)
"""

from collections import Counter, defaultdict, deque

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
backend_skills = {"Python", "SQL", "Docker", "Git"}
devops_skills = {"Linux", "Docker", "Git", "AWS"}

print("Union (All):         ", backend_skills | devops_skills)
print("Intersection (Both): ", backend_skills & devops_skills)
print("Difference (Only BE):", backend_skills - devops_skills)
print("Symmetric Diff:      ", backend_skills ^ devops_skills)

# Frozenset (immutable set, can be used as dict key)
immutable_tags = frozenset(["v1.0", "stable"])
print("Frozenset:", immutable_tags)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Top Most Common Words using Counter
print("\n--- PRACTICE 1: COUNTER ANALYTICS ---")
logs = ["INFO", "ERROR", "INFO", "WARNING", "INFO", "ERROR", "DEBUG", "INFO"]
log_counts = Counter(logs)
print("All Counts:", dict(log_counts))
print("Top 2 Levels:", log_counts.most_common(2))

# Practice 2: Grouping Items by Category using defaultdict
print("\n--- PRACTICE 2: GROUPING WITH DEFAULTDICT ---")
transactions = [
    ("Food", 250),
    ("Travel", 1200),
    ("Food", 400),
    ("Books", 950),
    ("Travel", 600),
]
by_category = defaultdict(list)
for cat, amt in transactions:
    by_category[cat].append(amt)

for cat, amounts in by_category.items():
    print(f"Category: {cat:<10} -> Entries: {amounts} | Total: Rs.{sum(amounts)}")

# Practice 3: Sliding Window / Undo History with deque(maxlen=4)
print("\n--- PRACTICE 3: BOUNDED HISTORY WITH DEQUE ---")
recent_pages = deque(maxlen=4)
for page in ["Home", "Courses", "Day15", "Day16", "Profile"]:
    recent_pages.append(page)
print("Last 4 Visited Pages:", list(recent_pages))
