"""FakeSensor classes (SWC-9): run all firmware modules on a PC without hardware."""
import config as C
from usage import Usage
from temp_ui import TempUI
from drain import Drain
from app import App


class FakeToF:
    def __init__(self, mm=900):
        self.mm, self.broken = mm, False

    def read_mm(self):
        if self.broken:
            raise OSError("I2C NACK")
        return self.mm


class FakePIR:
    def __init__(self):
        self.v = 0

    def value(self):
        return self.v


class FakeGesture:
    def __init__(self):
        self.queue, self.broken = [], False

    def read_gesture(self):
        if self.broken:
            raise OSError("APDS missing")
        return self.queue.pop(0) if self.queue else None


class FakeLeds:
    def __init__(self):
        self.on = None
        self.history = []

    def show(self, idx):
        if idx != self.on:
            self.history.append(idx)
        self.on = idx


class FakeUltrasonic:
    """Simulates the bottle: set .level (0..100 %)."""
    def __init__(self, level=0):
        self.level, self.broken = level, False

    def read_echo_us(self):
        if self.broken:
            raise OSError("echo timeout")
        d = C.EMPTY_MM - self.level / 100 * (C.EMPTY_MM - C.FULL_MM)
        return round(d * 2 / 0.343)


class Bench:
    """Software-in-the-loop bench: real modules + fakes + simulated clock."""
    def __init__(self):
        self.tof, self.pir, self.ges, self.leds, self.us = FakeToF(), FakePIR(), FakeGesture(), FakeLeds(), FakeUltrasonic()
        self.ui = TempUI(self.ges, self.leds)
        self.lines = []
        self.app = App(Usage(self.tof, self.pir), self.ui, Drain(self.us), self.lines.append)
        self.now = 0

    def run(self, ms):
        for _ in range(ms // C.LOOP_MS):
            self.now += C.LOOP_MS
            self.app.tick(self.now)

    def gesture(self, g):
        self.ges.queue.append(g)
        self.ui.irq()

    def events(self, name, mod=None):
        out = []
        for line in self.lines:
            m, seq, ev, val = line.rstrip("\n").split(";")
            if ev == name and (mod is None or m == mod):
                out.append((int(seq), val))
        return out
