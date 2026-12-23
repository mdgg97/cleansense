"""Entry point on the board. Wires hardware into the App and runs the 50 ms loop."""
import sys
import time
import select
import config as C
import hw
from usage import Usage
from temp_ui import TempUI
from drain import Drain
from app import App


def build():
    i2c = hw.i2c_bus()
    ui = TempUI(hw.Gesture(i2c), hw.Leds())
    from machine import Pin
    Pin(C.PIN_APDS_INT, Pin.IN, Pin.PULL_UP).irq(trigger=Pin.IRQ_FALLING, handler=ui.irq)
    return App(Usage(hw.ToF(i2c), hw.PIR()), ui, Drain(hw.Ultrasonic()), sys.stdout.write)


def run():
    app = build()
    poller = select.poll()
    poller.register(sys.stdin, select.POLLIN)
    buf = ""
    while True:
        t0 = time.ticks_ms()
        app.tick(t0)
        while poller.poll(0):                 # non-blocking command input (SWC-8)
            ch = sys.stdin.read(1)
            if ch in "\r\n":
                if buf:
                    app.command(buf)
                buf = ""
            else:
                buf += ch
        spent = time.ticks_diff(time.ticks_ms(), t0)
        time.sleep_ms(max(0, C.LOOP_MS - spent))


run()
