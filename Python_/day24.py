"""
DAY 24: Abstract Base Classes (ABC), Mixins & @dataclass (order, frozen)
"""

import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
class NotificationChannel(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> str:
        pass

class EmailChannel(NotificationChannel):
    def send(self, recipient: str, message: str) -> str:
        return f"[EMAIL to {recipient}]: {message}"

class SMSChannel(NotificationChannel):
    def send(self, recipient: str, message: str) -> str:
        return f"[SMS to {recipient}]: {message}"

for ch in [EmailChannel(), SMSChannel()]:
    print(ch.send("yabin@example.com", "Your Day 24 build passed!"))


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Mixin + Inheritance Composition
print("\n--- PRACTICE 1: JSON SERIALIZABLE MIXIN ---")
class JsonMixin:
    def to_json(self) -> str:
        return json.dumps(self.__dict__)

class User(JsonMixin):
    def __init__(self, username: str, role: str):
        self.username = username
        self.role = role

u = User("yabin_dev", "admin")
print("User as JSON:", u.to_json())

# Practice 2: Ranked Leaderboard using @dataclass(order=True)
print("\n--- PRACTICE 2: DATACLASS LEADERBOARD ---")
@dataclass(order=True)
class PlayerScore:
    points: int
    player_name: str
    badges: list[str] = field(default_factory=list, compare=False)

board = [
    PlayerScore(420, "Kiran", ["Fast"]),
    PlayerScore(590, "Sita", ["Pro", "Streak"]),
    PlayerScore(510, "Aarav", ["CleanCode"]),
]
for rank, entry in enumerate(sorted(board, reverse=True), start=1):
    print(f"#{rank} {entry.player_name:<10} -> {entry.points} pts | Badges: {entry.badges}")

# Practice 3: Immutable AppConfig using @dataclass(frozen=True)
print("\n--- PRACTICE 3: FROZEN DATACLASS ---")
@dataclass(frozen=True)
class DatabaseConfig:
    host: str
    port: int
    db_name: str

db_cfg = DatabaseConfig("localhost", 5432, "bootcamp_db")
print("Immutable DB Config:", db_cfg)
