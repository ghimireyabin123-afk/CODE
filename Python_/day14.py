"""
DAY 14: Tuples, Packing/Unpacking, NamedTuples & Shallow vs Deep Copy
"""

import copy
import math
from collections import namedtuple

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
# 1. Tuple creation & immutability
single_item_tuple = (50,)  # Trailing comma is mandatory
rgb = (255, 128, 0)
r, g, b = rgb
print(f"Single: {single_item_tuple} | RGB: R={r}, G={g}, B={b}")

# Extended unpacking with *
first, *middle, last = (10, 20, 30, 40, 50)
print("First:", first, "| Middle:", middle, "| Last:", last)

# 2. Shallow vs Deep Copy
original_grid = [[1, 2], [3, 4]]
shallow_grid = copy.copy(original_grid)
deep_grid = copy.deepcopy(original_grid)
deep_grid[0][0] = 999
print("Original Grid:", original_grid, "| Deep Grid:", deep_grid)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: GPS Route Distance Calculator
print("\n--- PRACTICE 1: WAYPOINT DISTANCE ---")
waypoints = [(0, 0), (3, 4), (6, 8), (10, 11)]
total_distance = 0.0
for i in range(len(waypoints) - 1):
    segment = math.dist(waypoints[i], waypoints[i + 1])
    total_distance += segment
    print(f"Leg {i+1}: {waypoints[i]} -> {waypoints[i+1]} = {segment:.2f} km")
print(f"Total Route Distance: {total_distance:.2f} km")

# Practice 2: Structured Records with namedtuple
print("\n--- PRACTICE 2: NAMEDTUPLE INVENTORY ---")
Product = namedtuple("Product", ["sku", "name", "price", "stock"])
catalog = [
    Product("LP-01", "Laptop Stand", 2200, 15),
    Product("MS-02", "Wireless Mouse", 1450, 30),
    Product("KB-03", "Mechanical Keyboard", 5500, 8),
]
for item in catalog:
    print(f"[{item.sku}] {item.name:<22} Rs.{item.price} (Stock: {item.stock})")

# Practice 3: Function Returning Multiple Values as Tuple
print("\n--- PRACTICE 3: MIN-MAX-SUM UNPACKING ---")
def summarize(values):
    return min(values), max(values), sum(values)

lo, hi, total = summarize([14, 88, 32, 5, 67])
print(f"Lowest: {lo} | Highest: {hi} | Total: {total}")
