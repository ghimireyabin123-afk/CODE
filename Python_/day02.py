"""
DAY 2: Variables, Naming Rules (snake_case), Dynamic Typing & input()
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. Variables store references to values in memory (no type declaration needed)
instructor_name = "Nishchal"
session_duration_hrs = 1.5
is_live_class = True

print("Instructor:", instructor_name)
print("Duration:", session_duration_hrs, "hours")

# 2. Dynamic typing: a variable can be reassigned to a different data type
dynamic_box = 100
print("Initial value:", dynamic_box, "| Type:", type(dynamic_box))
dynamic_box = "Now I am a string!"
print("Updated value:", dynamic_box, "| Type:", type(dynamic_box))

# 3. Multiple assignment & unpacking
x, y, z = 10, 20, 30
a = b = c = 0
print("Unpacked:", x, y, z, "| Same value:", a, b, c)

# 4. Formatted strings (f-strings)
print(f"Class with {instructor_name} runs for {session_duration_hrs} hrs.")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Trip & Bike Fuel Estimator
print("\n--- PRACTICE 1: TRIP ESTIMATOR ---")
rider_name = "Yabin"
start_city = "Pokhara"
end_city = "Rampur"
distance_km = 115.5
mileage_kmpl = 42.0
fuel_price_npr = 172.0

liters_needed = distance_km / mileage_kmpl
estimated_cost = liters_needed * fuel_price_npr
print(f"Rider: {rider_name} | Route: {start_city} -> {end_city}")
print(f"Distance: {distance_km} km | Fuel Needed: {liters_needed:.2f} L | Cost: Rs.{estimated_cost:.2f}")

# Practice 2: Variable Swapping without Temporary Variable
print("\n--- PRACTICE 2: VARIABLE SWAP ---")
first_shift = "Morning"
second_shift = "Evening"
print(f"Before Swap: first={first_shift}, second={second_shift}")
first_shift, second_shift = second_shift, first_shift
print(f"After Swap:  first={first_shift}, second={second_shift}")

# Practice 3: Interactive Input Demo (Uncomment to run interactively in terminal)
# user_name = input("\nEnter your name: ")
# birth_year = int(input("Enter your birth year: "))
# print(f"Namaste {user_name}, your age in 2026 is {2026 - birth_year}.")
