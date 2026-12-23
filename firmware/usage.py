"""Module A - usage detection with ToF + PIR plausibility.

Requirements: SWA-1..SWA-7 -> SYS-1, SYS-2, SYS-3, SYS-13, SYS-15
State machine: IDLE -> CANDIDATE -> IN_USE -> LEAVING -> IDLE, plus FAULT.
"""
import config as C
from compat import ticks_diff, median


class Usage:
    def __init__(self, tof, pir, cfg=C):
        self.tof = tof          # .read_mm() -> int, raises OSError on bus error
        self.pir = pir          # .value() -> 0/1
        self.c = cfg
        self.state = "IDLE"
        self.since = 0
        self.start = 0
        self.buf = []
        self.err = 0
        self.last_motion = None
        self._pir_prev = 0
        self.distance = None

    def _motion_recent(self, now):
        return self.last_motion is not None and ticks_diff(now, self.last_motion) <= self.c.PIR_WINDOW_MS

    def poll(self, now):
        """Called every LOOP_MS. Never blocks (SWA-7). Returns list of (event, value)."""
        ev = []
        p = self.pir.value()
        if p and not self._pir_prev:            # SWA-5 rising edge
            self.last_motion = now
        if p:
            self.last_motion = now
        self._pir_prev = p

        try:
            raw = self.tof.read_mm()
        except OSError:                          # SWA-6
            self.err += 1
            if self.err >= self.c.FAULT_COUNT and self.state != "FAULT":
                self.state = "FAULT"
                ev.append(("SENSOR_FAULT", 1))
            return ev
        self.err = 0
        if self.state == "FAULT":                # recovered
            self.state = "IDLE"
            self.buf = []

        if raw >= self.c.TOF_OUT_OF_RANGE_MM:     # SWA-4 out of range = far
            raw = 9999
        self.buf.append(raw)
        if len(self.buf) > self.c.MEDIAN_N:
            self.buf.pop(0)
        d = median(self.buf)                     # SWA-2
        self.distance = d

        s = self.state
        if s == "IDLE":
            if d < self.c.TOF_NEAR_MM:
                self.state, self.since = "CANDIDATE", now
        elif s == "CANDIDATE":
            if d >= self.c.TOF_NEAR_MM:
                self.state = "IDLE"
            elif ticks_diff(now, self.since) >= self.c.T_CONFIRM_MS and self._motion_recent(now):
                self.state, self.start = "IN_USE", now
                ev.append(("USE_START", d))
        elif s == "IN_USE":
            if d > self.c.TOF_FAR_MM:
                self.state, self.since = "LEAVING", now
        elif s == "LEAVING":
            if d <= self.c.TOF_FAR_MM:
                self.state = "IN_USE"
            elif ticks_diff(now, self.since) >= self.c.T_LEAVE_MS:
                self.state = "IDLE"
                ev.append(("USE_END", "%.1f" % (ticks_diff(now, self.start) / 1000)))
        return ev
