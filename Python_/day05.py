"""
DAY 5: Comparison, Logical, Membership & Identity Operators
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
x, y = 15, 25
# 1. Comparison Operators
print("x == y:", x == y, "| x != y:", x != y, "| x < y:", x < y)
# Chained comparison (Pythonic!)
print("10 < x <= 20:", 10 < x <= 20)

# 2. Logical Operators (and, or, not) + Short-circuiting
is_logged_in = True
is_admin = False
print("AND:", is_logged_in and is_admin)
print("OR: ", is_logged_in or is_admin)
print("NOT:", not is_admin)

# 3. Membership Operators (in, not in)
supported_langs = ["Python", "Go", "Rust"]
print("'Python' in supported_langs:", "Python" in supported_langs)
print("'Java' not in supported_langs:", "Java" not in supported_langs)

# 4. Identity Operators (is, is not)
p = [1, 2, 3]
q = p
r = [1, 2, 3]
print("p is q (same object):", p is q)
print("p is r (diff object):", p is r)
print("p == r (equal value):", p == r)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: University Scholarship Eligibility Checker
print("\n--- PRACTICE 1: SCHOLARSHIP ELIGIBILITY ---")
gpa = 3.75
attendance_pct = 88.0
has_disciplinary_record = False

eligible = (gpa >= 3.6) and (attendance_pct >= 80.0) and (not has_disciplinary_record)
print(f"GPA: {gpa}, Attendance: {attendance_pct}% -> Eligible: {eligible}")

# Practice 2: Safe None Checking using 'is' and 'is not'
print("\n--- PRACTICE 2: NONE CHECK ---")
api_token = None
fallback_token = api_token if api_token is not None else "DEFAULT_DEV_TOKEN"
print("Resolved Token:", fallback_token)

# Practice 3: Restricted Domain Check using 'in'
print("\n--- PRACTICE 3: EMAIL DOMAIN FILTER ---")
blocked_domains = ["spam.com", "temp-mail.org", "fake.net"]
user_email = "yabin@gmail.com"
domain = user_email.split("@")[1]
is_allowed = domain not in blocked_domains
print(f"Email: {user_email} | Domain: {domain} | Allowed: {is_allowed}")
