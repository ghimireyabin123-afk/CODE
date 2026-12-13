"""
DAY 10: Mini Project 1 - Text, Password & Ride Cost Analyzer (Consolidation)"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# Combining variables, operators, string methods, slicing, and conditionals
article = "Python is an interpreted, high-level programming language created by Guido van Rossum."
word_count = len(article.split())
char_count = len(article)
print(f"Sample Article -> Words: {word_count}, Characters: {char_count}")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Complete Text Statistics Analyzer
print("\n--- PRACTICE 1: TEXT ANALYZER ---")
sample_text = "Learning Python in 30 days builds strong problem-solving skills!"
vowels = sum(1 for ch in sample_text.lower() if ch in "aeiou")
consonants = sum(1 for ch in sample_text.lower() if ch.isalpha() and ch not in "aeiou")
digits = sum(1 for ch in sample_text if ch.isdigit())
spaces = sample_text.count(" ")

print(f"Text: {sample_text}")
print(f"Words: {len(sample_text.split())} | Vowels: {vowels} | Consonants: {consonants} | Digits: {digits} | Spaces: {spaces}")

# Practice 2: Password Strength Evaluator
print("\n--- PRACTICE 2: PASSWORD STRENGTH CHECKER ---")
passwords = ["pass123", "Python2026", "Strong@Pass99"]
for pwd in passwords:
    score = 0
    if len(pwd) >= 8:
        score += 1
    if any(c.isupper() for c in pwd):
        score += 1
    if any(c.islower() for c in pwd):
        score += 1
    if any(c.isdigit() for c in pwd):
        score += 1
    if any(c in "!@#$%^&*" for c in pwd):
        score += 1

    rating = "Strong" if score == 5 else ("Medium" if score >= 3 else "Weak")
    print(f"Password: {pwd:<15} -> Score: {score}/5 ({rating})")

# Practice 3: Smart Delivery Fee Estimator
print("\n--- PRACTICE 3: DELIVERY FEE ESTIMATOR ---")
order_total = 1450.0
distance_km = 7.5
is_member = True

if is_member and order_total >= 1000:
    delivery_fee = 0.0
elif distance_km <= 5:
    delivery_fee = 60.0
else:
    delivery_fee = 60.0 + (distance_km - 5) * 15.0

print(f"Order: Rs.{order_total} | Distance: {distance_km}km | Member: {is_member} -> Delivery Fee: Rs.{delivery_fee}")
