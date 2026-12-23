"""Module B - temperature selection by gesture.

Requirements: SWB-1..SWB-7 -> SYS-4..SYS-7, SYS-13
"""
import config as C
from compat import ticks_diff


class TempUI:
    def __init__(self, sensor, leds, cfg=C):
        self.sensor = sensor    # .read_gesture() -> "LEFT"/"RIGHT"/"UP"/"DOWN"/"NEAR"/"FAR"/None, raises OSError
        self.leds = leds        # .show(index_or_None)
        self.c = cfg
        self.level = cfg.DEFAULT_LEVEL   # SWB-2
        self.pending = None
        self.since = 0
        self.err = 0
        self.faulted = False
        self.flag = True        # set by IRQ on INT falling edge (SWB-1); True = read once at start

    def irq(self, _pin=None):
        self.flag = True        # never touch I2C inside the IRQ handler

    @property
    def state(self):
        return "FAULT" if self.faulted else ("PENDING" if self.pending is not None else "CONFIRMED")

    def poll(self, now):
        ev = []
        g = None
        if self.flag:
            self.flag = False
            try:
                g = self.sensor.read_gesture()
                self.err = 0
                if self.faulted:
                    self.faulted = False
            except OSError:      # SWB-7
                self.err += 1
                self.flag = True
                if self.err >= self.c.FAULT_COUNT and not self.faulted:
                    self.faulted = True
                    ev.append(("SENSOR_FAULT", 1))
        if g in ("LEFT", "RIGHT"):                      # SYS-4, NEAR/FAR ignored (SWB-6)
            base = self.level if self.pending is None else self.pending
            step = 1 if g == "RIGHT" else -1
            self.pending = max(0, min(len(self.c.LEVELS) - 1, base + step))
            self.since = now
        elif g == "UP" and self.pending is not None:    # SYS-5, SWB-5
            self.level, self.pending = self.pending, None
            ev.append(("TEMP_SET", self.c.LEVELS[self.level]))
        if self.pending is not None and ticks_diff(now, self.since) >= self.c.GESTURE_TIMEOUT_MS:
            self.pending = None                          # SYS-6
        self._leds(now)
        return ev

    def _leds(self, now):                                # SYS-7, SWB-4
        if self.faulted:
            self.leds.show(None)
        elif self.pending is None:
            self.leds.show(self.level)
        else:
            on = (now // self.c.BLINK_HALF_PERIOD_MS) % 2 == 0
            self.leds.show(self.pending if on else None)
