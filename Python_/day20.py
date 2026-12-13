"""
DAY 20: Modules, Standard Library, __name__ == "__main__" & CLI Task Manager
"""

import datetime
import math
import statistics

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
today = datetime.date.today()
dataset = [72, 85, 90, 88, 95]
print(f"Today: {today} | Mean: {statistics.mean(dataset)} | Median: {statistics.median(dataset)}")
print("Hypotenuse (3, 4):", math.hypot(3, 4))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Reusable Task Manager Module Functions
def add_task(board: list[dict], title: str, priority: str = "Medium") -> dict:
    task = {
        "id": len(board) + 1,
        "title": title,
        "priority": priority,
        "done": False,
    }
    board.append(task)
    return task

def mark_done(board: list[dict], task_id: int) -> bool:
    for task in board:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False

def display_board(board: list[dict]) -> None:
    print("\n--- PROJECT TASK BOARD ---")
    for t in board:
        status = "DONE" if t["done"] else "TODO"
        print(f"[{status}] #{t['id']} {t['title']} (Priority: {t['priority']})")

# Practice 2: Date Countdown Utility
def days_until(target_year: int, target_month: int, target_day: int) -> int:
    target = datetime.date(target_year, target_month, target_day)
    return (target - datetime.date.today()).days

# Practice 3: Entry Point Guard (__name__ == "__main__")
if __name__ == "__main__":
    sprint_tasks: list[dict] = []
    add_task(sprint_tasks, "Complete Day 20 Module Architecture", "High")
    add_task(sprint_tasks, "Review OOP Concepts for Day 21", "Medium")
    add_task(sprint_tasks, "Update README.md", "Low")
    mark_done(sprint_tasks, 1)
    display_board(sprint_tasks)
    print(f"\nDays until New Year 2027: {days_until(2027, 1, 1)} days")
