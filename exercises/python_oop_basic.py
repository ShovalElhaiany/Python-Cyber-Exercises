# Exercise 1
################################################################################
import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        if (isinstance(x, (int, float)) and isinstance(y, (int, float))):
            self.x = x
            self.y = y
        else:
            print("Error: Both x and y must be numbers (int or float).")

    def distance_from_origin(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

print("\nExercise 1")
print("#######################")

p = Point(3, 4)
print(f"x value: {p.x}") # 3
print(f"y value: {p.y}") # 4
print(f"Distance from origin: {p.distance_from_origin()}") # 5.0

# Exercise 2
################################################################################
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class Node:
    value: Any
    next: Optional['Node'] = None

class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None
        self.size: int = 0

    def push(self, value: Any) -> None:
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node
        self.size += 1

    def pop(self) -> Optional[Any]:
        if not self.head:
            return None
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        return value

    def head_value(self) -> Optional[Any]:
        return self.head.value if self.head else None

    def __len__(self) -> int:
        return self.size

    def is_empty(self) -> bool:
        return self.size == 0

print("\nExercise 2")
print("#######################")

ll = LinkedList()
ll.push(1)
ll.push(2)
print(ll.head_value())  # 1
print(len(ll))          # 2
print(ll.pop())         # 1
print(ll.is_empty())    # False

# Exercise 3
################################################################################
import math
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Optional


@dataclass
class Machine:
    id: str
    type: int  # 1 or 2
    start_time: Optional[datetime] = None
    accumulated_minutes: int = 0
    is_running: bool = False

    PRICES = {1: 2, 2: 5}

    def start(self):
        if not self.is_running:
            self.start_time = datetime.now()
            self.is_running = True

    def stop(self):
        if self.is_running:
            self.accumulated_minutes += math.ceil((datetime.now() - self.start_time).total_seconds() / 60)
            self.is_running = False
            self.start_time = None

    def cost(self) -> int:
        minutes = self.accumulated_minutes
        if self.is_running and self.start_time:
            minutes += math.ceil((datetime.now() - self.start_time).total_seconds() / 60)
        return minutes * self.PRICES[self.type]

class CloudCostManager:
    def __init__(self):
        self.machines: Dict[str, Machine] = {}

    def start_machine(self, id: str, type: int):
        if id not in self.machines:
            self.machines[id] = Machine(id, type)
        self.machines[id].start()

    def stop_machine(self, id: str):
        if id in self.machines:
            self.machines[id].stop()

    def machine_cost(self, id: str) -> int:
        return self.machines[id].cost() if id in self.machines else 0

    def total_cost(self) -> int:
        return sum(machine.cost() for machine in self.machines.values())

print("\nExercise 3")
print("#######################")

mgr = CloudCostManager()
mgr.start_machine("a", 1)
mgr.start_machine("b", 2)
print(mgr.total_cost()) #7

