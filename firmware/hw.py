"""Thin hardware adapters for the ESP32-C3 SuperMini (MicroPython only).

NOT tested on hardware yet - first task of sprint S1 (TC-18).
The ToF and gesture drivers are third-party MicroPython libraries that must be
copied to the board's /lib folder (see docs/HARDWARE.md).
"""
from machine import Pin, I2C, time_pulse_us
import time
import config as C


class ToF:
    def __init__(self, i2c):
        from vl53l0x import VL53L0X      # third-party driver, put in /lib
        self.dev = VL53L0X(i2c)
        self.dev.start()

    def read_mm(self):
        return self.dev.read()           # raises OSError on bus error


class PIR:
    def __init__(self):
        self.p = Pin(C.PIN_PIR, Pin.IN)

    def value(self):
        return self.p.value()


class Gesture:
    NAMES = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT", 5: "NEAR", 6: "FAR"}

    def __init__(self, i2c):
        from APDS9960LITE import APDS9960LITE   # third-party driver, put in /lib (check its API)
        self.dev = APDS9960LITE(i2c)
        self.dev.gesture.enableSensor()

    def read_gesture(self):
        g = self.dev.gesture.readGesture()
        return self.NAMES.get(g)


class Ultrasonic:
    def __init__(self):
        self.trig = Pin(C.PIN_TRIG, Pin.OUT, value=0)
        self.echo = Pin(C.PIN_ECHO, Pin.IN)

    def read_echo_us(self):
        self.trig.value(1)
        time.sleep_us(10)
        self.trig.value(0)
        t = time_pulse_us(self.echo, 1, C.ECHO_TIMEOUT_US)
        if t < 0:
            raise OSError("echo timeout")
        return t


class Leds:
    def __init__(self):
        self.pins = [Pin(n, Pin.OUT, value=0) for n in C.PIN_LEDS]

    def show(self, idx):
        for i, p in enumerate(self.pins):
            p.value(1 if i == idx else 0)


def i2c_bus():
    return I2C(0, sda=Pin(C.PIN_SDA), scl=Pin(C.PIN_SCL), freq=100000)
