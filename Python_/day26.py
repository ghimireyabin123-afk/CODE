"""
DAY 26: Working with Structured Data - JSON, CSV & XML
"""

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
data_dir = Path("day26_data")
data_dir.mkdir(exist_ok=True)

course_info = {
    "title": "30-Day Python Bootcamp",
    "modules": ["Basics", "OOP", "Files", "Async"],
    "active": True,
}
json_path = data_dir / "course.json"
json_path.write_text(json.dumps(course_info, indent=2), encoding="utf-8")
loaded_course = json.loads(json_path.read_text(encoding="utf-8"))
print("Loaded JSON Title:", loaded_course["title"])


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Expense Tracker JSON Read/Write & Aggregation
print("\n--- PRACTICE 1: JSON EXPENSE AGGREGATOR ---")
expenses_json = data_dir / "expenses.json"
expense_records = [
    {"date": "2026-12-08", "category": "Food", "amount": 350},
    {"date": "2026-12-09", "category": "Travel", "amount": 1200},
    {"date": "2026-12-10", "category": "Food", "amount": 280},
]
expenses_json.write_text(json.dumps(expense_records, indent=2), encoding="utf-8")

loaded_expenses = json.loads(expenses_json.read_text(encoding="utf-8"))
food_total = sum(e["amount"] for e in loaded_expenses if e["category"] == "Food")
grand_total = sum(e["amount"] for e in loaded_expenses)
print(f"Food Spend: Rs.{food_total} | Total Spend: Rs.{grand_total}")

# Practice 2: Export to CSV & Parse Back with csv.DictReader
print("\n--- PRACTICE 2: CSV EXPORT & IMPORT ---")
expenses_csv = data_dir / "expenses.csv"
with open(expenses_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "category", "amount"])
    writer.writeheader()
    writer.writerows(loaded_expenses)

with open(expenses_csv, "r", encoding="utf-8") as f:
    csv_rows = list(csv.DictReader(f))
    print("CSV Row Count:", len(csv_rows), "| First Row:", csv_rows[0])

# Practice 3: Parse XML Snippet using ElementTree
print("\n--- PRACTICE 3: XML PARSING ---")
xml_data = """<catalog>
    <book id="1"><title>Python Basics</title><price>850</price></book>
    <book id="2"><title>Advanced Python</title><price>1250</price></book>
</catalog>"""
root = ET.fromstring(xml_data)
for book in root.findall("book"):
    title = book.find("title").text
    price = book.find("price").text
    print(f"Book #{book.attrib['id']}: {title} - Rs.{price}")
