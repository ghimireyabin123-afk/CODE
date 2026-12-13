"""
DAY 15: Dictionaries, Methods (.get, .items, .setdefault), Merging & Comprehensions
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
student = {
    "name": "Yabin",
    "track": "Python 30-Day",
    "completed_days": 15,
}
print("Name:", student["name"])
print("Safe .get():", student.get("github", "Not linked yet"))

student["city"] = "Kathmandu"
for key, val in student.items():
    print(f"  {key}: {val}")

# Dictionary Merging (Python 3.9+ | operator)
defaults = {"theme": "dark", "autosave": True}
user_prefs = {"theme": "monokai", "font_size": 14}
active_config = defaults | user_prefs
print("Merged Config:", active_config)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Class Topper & Subject Average Finder
print("\n--- PRACTICE 1: STUDENT SCOREBOARD ---")
scoreboard = {"Aarav": 84, "Sita": 96, "Bikash": 78, "Priya": 92, "Rohan": 88}
top_student = max(scoreboard, key=scoreboard.get)
class_avg = sum(scoreboard.values()) / len(scoreboard)
passed_dict = {name: mark for name, mark in scoreboard.items() if mark >= 85}
print(f"Topper: {top_student} ({scoreboard[top_student]}) | Class Avg: {class_avg:.2f}")
print("High Performers (>=85):", passed_dict)

# Practice 2: Word Frequency Counter using .get()
print("\n--- PRACTICE 2: WORD FREQUENCY DICT ---")
sentence = "python is simple and python is powerful and clean"
freq_map = {}
for word in sentence.split():
    freq_map[word] = freq_map.get(word, 0) + 1
print("Word Counts:", freq_map)

# Practice 3: Nested Dictionary (Employee Directory)
print("\n--- PRACTICE 3: NESTED EMPLOYEE DIRECTORY ---")
employees = {
    "EMP01": {"name": "Nabin", "role": "Backend Dev", "salary": 90000},
    "EMP02": {"name": "Anjali", "role": "Data Analyst", "salary": 85000},
}
for emp_id, info in employees.items():
    print(f"{emp_id} -> {info['name']} ({info['role']}) : Rs.{info['salary']}")
