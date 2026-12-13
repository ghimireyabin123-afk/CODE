"""
DAY 17: Functions, Positional/Keyword Args, Default Params, *args, **kwargs & Docstrings
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
def calculate_total(price: float, quantity: int = 1, tax_rate: float = 0.13) -> float:
    """Calculate final price including tax."""
    subtotal = price * quantity
    return round(subtotal * (1 + tax_rate), 2)

print("Default args:", calculate_total(1000))
print("Keyword args:", calculate_total(price=1000, quantity=2, tax_rate=0.0))

# Parameter order rule: positional -> default -> *args -> **kwargs
def flexible_logger(level: str, *messages: str, **context) -> None:
    joined_msg = " | ".join(messages)
    print(f"[{level.upper()}] {joined_msg} -- Context: {context}")

flexible_logger("info", "Server started", "Port 8080", env="prod", region="ap-south-1")


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Statistical Summary Function using *args
print("\n--- PRACTICE 1: STATS FUNCTION (*args) ---")
def analyze_numbers(*nums: float) -> dict:
    if not nums:
        return {"count": 0}
    return {
        "count": len(nums),
        "min": min(nums),
        "max": max(nums),
        "sum": sum(nums),
        "average": round(sum(nums) / len(nums), 2),
    }

print("Stats:", analyze_numbers(12, 45, 67, 23, 89, 34))

# Practice 2: Dynamic HTML/Markdown Tag Builder using **kwargs
print("\n--- PRACTICE 2: TAG ATTRIBUTE BUILDER (**kwargs) ---")
def build_tag(tag_name: str, content: str, **attrs) -> str:
    attr_str = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    opening = f"<{tag_name} {attr_str}>" if attr_str else f"<{tag_name}>"
    return f"{opening}{content}</{tag_name}>"

print(build_tag("a", "Visit GitHub", href="https://github.com", target="_blank"))
print(build_tag("button", "Submit", type="submit", id="btn-save"))

# Practice 3: Deterministic Slug Generator Function
print("\n--- PRACTICE 3: DETERMINISTIC SLUG GENERATOR ---")
def slugify(title: str, separator: str = "-") -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() or ch.isspace() else "" for ch in title)
    return separator.join(cleaned.split())

print("Slug:", slugify("Day 17: Python Functions & *args!"))
