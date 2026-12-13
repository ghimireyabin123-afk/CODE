"""
DAY 9: Structural Pattern Matching (match-case) & Truthy/Falsy Values
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. match-case (Python 3.10+)
http_status = 404

match http_status:
    case 200 | 201:
        print("HTTP: Success")
    case 400:
        print("HTTP: Bad Request")
    case 401 | 403:
        print("HTTP: Unauthorized / Forbidden")
    case 404:
        print("HTTP: Not Found")
    case code if 500 <= code < 600:
        print(f"HTTP: Server Error ({code})")
    case _:
        print("HTTP: Other Status")

# 2. Truthy and Falsy Values
# Falsy values in Python: False, None, 0, 0.0, "", [], (), {}, set()
user_bio = ""
bio_to_show = user_bio if user_bio else "No bio added yet."
print("Bio:", bio_to_show)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Multi-Operation Calculator with match-case
print("\n--- PRACTICE 1: MATCH-CASE CALCULATOR ---")
operations = [("+", 15, 7), ("-", 20, 8), ("*", 6, 9), ("/", 25, 0), ("%", 17, 5)]
for op, a, b in operations:
    match op:
        case "+":
            out = a + b
        case "-":
            out = a - b
        case "*":
            out = a * b
        case "/":
            out = "Error: Divide by Zero" if b == 0 else round(a / b, 2)
        case "%":
            out = a % b
        case _:
            out = "Unsupported"
    print(f"{a} {op} {b} => {out}")

# Practice 2: Tuple Pattern Matching for Coordinates
print("\n--- PRACTICE 2: COORDINATE CLASSIFIER ---")
points = [(0, 0), (0, 12), (9, 0), (4, -7)]
for pt in points:
    match pt:
        case (0, 0):
            loc = "Origin"
        case (0, y):
            loc = f"On Y-axis at y={y}"
        case (x, 0):
            loc = f"On X-axis at x={x}"
        case (x, y):
            loc = f"Quadrant point ({x}, {y})"
    print(f"{pt} -> {loc}")

# Practice 3: Config Fallback Chain using Truthiness
print("\n--- PRACTICE 3: CONFIG FALLBACK ---")
env_port = ""
cli_port = None
default_port = 8000
active_port = env_port or cli_port or default_port
print("Active Server Port:", active_port)
