"""Module C - drain blockage detection with an ultrasonic sensor.

Requirements: SWC-1..SWC-4 -> SYS-8, SYS-9, SYS-13
State machine: OK -> RISING -> BLOCKED -> OK, plus FAULT.
"""
import config as C
from compat import ticks_diff


def echo_to_mm(t_us):
    return t_us * 0.343 / 2                      # SWC-2


def level_pct(d_mm, cfg=C):                      # SYS-8
    p = (cfg.EMPTY_MM - d_mm) * 100 / (cfg.EMPTY_MM - cfg.FULL_MM)
    return max(0, min(100, round(p)))


class Drain:
    def __init__(self, us, cfg=C):
        self.us = us            # .read_echo_us() -> int, raises OSError on timeout
        self.c = cfg
        self.state = "OK"
        self.since = 0
        self.last = None
        self.err = 0
        self.level = 0
        self.override = None    # set by "SIM C <pct>" test hook (SYS-14)

    def poll(self, now):
        ev = []
        if self.last is not None and ticks_diff(now, self.last) < self.c.DRAIN_PERIOD_MS:
            return ev
        self.last = now
        if self.override is not None:
            lvl = self.override
        else:
            try:
                lvl = level_pct(echo_to_mm(self.us.read_echo_us()), self.c)
            except OSError:
                self.err += 1
                if self.err >= self.c.FAULT_COUNT and self.state != "FAULT":
                    self.state = "FAULT"
                    ev.append(("SENSOR_FAULT", 1))
                return ev
        self.err = 0
        if self.state == "FAULT":
            self.state = "OK"
        self.level = lvl
        s = self.state
        if s == "OK" and lvl >= self.c.BLOCK_PCT:
            self.state, self.since = "RISING", now
        elif s == "RISING":
            if lvl < self.c.BLOCK_PCT:
                self.state = "OK"
            elif ticks_diff(now, self.since) >= self.c.T_BLOCK_MS:
                self.state = "BLOCKED"
                ev.append(("BLOCKAGE", lvl))
        elif s == "BLOCKED" and lvl <= self.c.CLEAR_PCT:
            self.state = "OK"
            ev.append(("BLOCKAGE_CLEAR", lvl))
        return ev
