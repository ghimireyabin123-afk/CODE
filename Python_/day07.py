"""
DAY 7: String Methods, Formatting (f-strings, format), Raw Strings & Repetition
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
messy = "   python programming is FUN!   "
print("strip():     ", repr(messy.strip()))
print("lower():     ", messy.strip().lower())
print("upper():     ", messy.strip().upper())
print("title():     ", messy.strip().title())
print("replace():   ", messy.strip().replace("FUN", "POWERFUL"))
print("startswith():", messy.strip().startswith("python"))
print("find('is'):  ", messy.strip().find("is"))

# Splitting & Joining
tags_str = "python,backend,cli,automation"
tags_list = tags_str.split(",")
print("Split list:", tags_list)
print("Joined:    ", " -> ".join(tags_list))

# Raw Strings (ignores escape sequences like \n, \t)
win_path = r"C:\Users\Yabin\Documents\notes\test.py"
print("Raw Path:", win_path)

# String Alignment & Formatting
item = "Keyboard"
price = 4500.5
print(f"{item:<15} | Rs.{price:>10,.2f}")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Normalizing Messy User Input
print("\n--- PRACTICE 1: INPUT SANITIZER ---")
raw_name = "   yABin    gHiMiRe   "
clean_name = " ".join(raw_name.strip().split()).title()
username = clean_name.lower().replace(" ", "_")
print(f"Clean Name: '{clean_name}' | Generated Username: '{username}'")

# Practice 2: Log Line Parser
print("\n--- PRACTICE 2: SERVER LOG PARSER ---")
log_entry = "2026-12-10 18:15:00 | ERROR | Database connection timed out"
parts = [part.strip() for part in log_entry.split("|")]
print(f"Timestamp: {parts[0]} | Level: {parts[1]} | Message: {parts[2]}")

# Practice 3: Formatted Invoice Generator
print("\n--- PRACTICE 3: INVOICE TABLE ---")
print("=" * 42)
print(f"{'ITEM':<20}{'QTY':>6}{'TOTAL':>16}")
print("-" * 42)
print(f"{'Python Handbook':<20}{2:>6}{2400.0:>16,.2f}")
print(f"{'USB-C Cable':<20}{1:>6}{650.0:>16,.2f}")
print("=" * 42)
