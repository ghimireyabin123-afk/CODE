"""
DAY 6: String Creation, Indexing, Slicing & Immutability
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
text = "PythonProgramming"
print("Length of text:", len(text))

# Positive & Negative Indexing
print("First char [0]: ", text[0])
print("Seventh char [6]:", text[6])
print("Last char [-1]: ", text[-1])
print("Second last [-2]:", text[-2])

# Slicing: string[start:stop:step]
print("First 6 [0:6]:   ", text[0:6])
print("From 6 onward:   ", text[6:])
print("Every 2nd char:  ", text[::2])
print("Reversed [::-1]: ", text[::-1])

# Immutability demonstration
greeting = "hello"
new_greeting = "H" + greeting[1:]
print("Original:", greeting, "| Modified copy:", new_greeting)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Palindrome Checker (ignoring case and spaces)
print("\n--- PRACTICE 1: PALINDROME CHECKER ---")
phrases = ["Madam", "Racecar", "Python", "Nurses Run"]
for p in phrases:
    normalized = p.replace(" ", "").lower()
    print(f"'{p}' -> Palindrome? {normalized == normalized[::-1]}")

# Practice 2: Sensitive Data Masking (Phone & Citizenship/ID)
print("\n--- PRACTICE 2: DATA MASKING ---")
phone_number = "9841556677"
id_number = "28-01-75-04321"
masked_phone = phone_number[:2] + "*" * 6 + phone_number[-2:]
masked_id = "XX-XX-XX-" + id_number[-5:]
print(f"Phone: {masked_phone} | ID: {masked_id}")

# Practice 3: URL Protocol & Path Extractor
print("\n--- PRACTICE 3: URL PARSER ---")
url = "https://github.com/yabin-dev/python-30-days"
protocol = url[:url.index("://")]
rest = url[url.index("://") + 3:]
host = rest[:rest.index("/")]
repo_path = rest[rest.index("/"):]
print(f"Protocol: {protocol} | Host: {host} | Path: {repo_path}")
