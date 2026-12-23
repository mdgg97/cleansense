"""Lets the same module code run on MicroPython and on CPython (pytest)."""
try:
    from time import ticks_diff  # MicroPython: handles tick wrap-around
except ImportError:  # CPython
    def ticks_diff(a, b):
        return a - b


def median(values):
    s = sorted(values)
    return s[len(s) // 2]
