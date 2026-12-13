"""
DAY 25: File Handling (open, read, write, append), with Statement & pathlib
"""

from pathlib import Path

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
workspace = Path("day25_output")
workspace.mkdir(exist_ok=True)

notes_file = workspace / "lesson_notes.txt"
with open(notes_file, "w", encoding="utf-8") as f:
    f.write("Day 25: File Handling & pathlib\n")
    f.write("Always specify encoding='utf-8'.\n")

print("--- Lesson Notes Content ---")
print(notes_file.read_text(encoding="utf-8").strip())


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Append Study Journal Entries & Line-by-Line Numbered Reader
print("\n--- PRACTICE 1: STUDY JOURNAL ---")
journal_file = workspace / "study_journal.txt"
entries = [
    "Completed Core Syntax & Loops",
    "Mastered OOP & Dataclasses",
    "Practicing File I/O with pathlib",
]
with open(journal_file, "w", encoding="utf-8") as f:
    for item in entries:
        f.write(item + "\n")

with open(journal_file, "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):
        print(f"Line {line_no}: {line.strip()}")

# Practice 2: Directory Scanner & File Metadata Inspector
print("\n--- PRACTICE 2: DIRECTORY INSPECTOR ---")
for path_obj in sorted(workspace.iterdir()):
    if path_obj.is_file():
        print(f"File: {path_obj.name:<22} | Size: {path_obj.stat().st_size} bytes")

# Practice 3: Copy & Transform File Content (Uppercase Backup)
print("\n--- PRACTICE 3: BACKUP TRANSFORM ---")
backup_file = workspace / "study_journal_backup.txt"
backup_file.write_text(journal_file.read_text(encoding="utf-8").upper(), encoding="utf-8")
print("Backup created:", backup_file.name, "| Exists?", backup_file.exists())
