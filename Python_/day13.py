"""
DAY 13: Lists, List Methods, Slicing, Sorting & List Comprehensions
"""

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")
fruits.insert(1, "orange")
removed = fruits.pop()
print("Fruits:", fruits, "| Popped:", removed)

numbers = [42, 12, 89, 5, 33]
print("Sorted copy:", sorted(numbers))
numbers.sort(reverse=True)
print("In-place descending:", numbers)

# List Comprehension
squares = [n ** 2 for n in range(1, 8)]
even_squares = [n ** 2 for n in range(1, 11) if n % 2 == 0]
print("Squares:", squares)
print("Even Squares:", even_squares)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Deduplicate Preserving Order + Min/Max/Average
print("\n--- PRACTICE 1: CLEAN & ANALYZE SCORES ---")
raw_scores = [78, 92, 65, 92, 84, 78, 99, 71]
unique_scores = list(dict.fromkeys(raw_scores))
avg_score = sum(unique_scores) / len(unique_scores)
print("Unique Scores:", unique_scores)
print(f"Min: {min(unique_scores)} | Max: {max(unique_scores)} | Avg: {avg_score:.2f}")

# Practice 2: Nested List (Matrix) Transpose using Comprehension
print("\n--- PRACTICE 2: MATRIX TRANSPOSE ---")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
transposed = [[row[col] for row in matrix] for col in range(len(matrix[0]))]
print("Original:  ", matrix)
print("Transposed:", transposed)

# Practice 3: Conditional Transformation with List Comprehension
print("\n--- PRACTICE 3: GRADE LABELS ---")
exam_marks = [91, 34, 67, 45, 29, 82]
labels = [f"{m}:Pass" if m >= 40 else f"{m}:Fail" for m in exam_marks]
print("Results:", labels)
