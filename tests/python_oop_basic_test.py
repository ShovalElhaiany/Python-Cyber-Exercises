import math
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import pytest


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

##############################################################

@pytest.fixture
def machine():
    machine = Machine(id=1, type=1)
    machine.start()
    return machine

def test_start(machine):
    assert machine.start_time is not None
    assert machine.is_running is True

def test_stop(machine):
    machine.stop()
    assert machine.accumulated_minutes > 0
    assert machine.is_running is False
    assert machine.start_time is None

def test_cost(machine):
    machine.stop()
    assert machine.cost() > 0
