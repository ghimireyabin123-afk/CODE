"""
DAY 1: Python Overview, Execution Flow, Comments, Indentation & print()
Duration: 1.5 Hours Class Session
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. Python is interpreted top-to-bottom. Comments start with '#' and are ignored.
print("Hello, World!")
print("Welcome to Day 1 of the 30-Day Python Bootcamp!")

# 2. print() parameters: sep (separator) and end (line ending)
print("Python", "3.x", "is", "beginner-friendly", sep=" | ")
print("Loading module", end="... ")
print("Done!")

# 3. Escape characters (\n for newline, \t for tab)
print("Course Roadmap:\n\t1. Core Syntax\n\t2. Data Structures\n\t3. OOP & Async")

# 4. Indentation defines code blocks in Python (4 spaces standard)
if True:
    print("Indentation is working properly!")
    print("Both lines belong to the same block.")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Personal Profile Banner
print("\n--- PRACTICE 1: PROFILE BANNER ---")
print("========================================")
print("   STUDENT: Yabin | TRACK: Python 30D   ")
print("========================================")

# Practice 2: Formatted Receipt / Schedule Table using \t and sep
print("\n--- PRACTICE 2: STUDY SCHEDULE ---")
print("Day", "Topic", "Hours", sep="\t\t")
print("-" * 40)
print("Day 01", "Print & Syntax", "1.5 hrs", sep="\t\t")
print("Day 02", "Variables", "1.5 hrs", sep="\t\t")
print("Day 03", "Data Types", "1.5 hrs", sep="\t\t")

# Practice 3: ASCII Art & Multi-line Statement
print("\n--- PRACTICE 3: GOAL SUMMARY ---")
print("Goal 1: Master Python fundamentals")
print("Goal 2: Build clean CLI & file-based apps")
print("Goal 3: Write production-style OOP & Async code")
