"""Integration (SWC-5..SWC-8): cooperative scheduler, protocol, heartbeat, commands.
Hardware-free, so the same class runs on the board and in pytest."""
import config as C
from compat import ticks_diff
from proto import Encoder, parse_command


class App:
    def __init__(self, usage, temp_ui, drain, write, cfg=C):
        self.mods = (("A", usage), ("B", temp_ui), ("C", drain))
        self.usage, self.temp_ui, self.drain = usage, temp_ui, drain
        self.write = write      # callable(str)
        self.enc = Encoder()
        self.c = cfg
        self.hb = None

    def emit(self, mod, event, value):
        self.write(self.enc.line(mod, event, value))

    def tick(self, now):
        for name, m in self.mods:
            for event, value in m.poll(now):
                self.emit(name, event, value)
        if self.hb is None:
            self.hb = now
        elif ticks_diff(now, self.hb) >= self.c.HEARTBEAT_MS:   # SYS-12
            self.hb = now
            self.emit("C", "HEARTBEAT", now // 1000)

    def command(self, text):
        cmd = parse_command(text)
        if cmd is None:
            self.emit("C", "ERR", "BAD_CMD")
        elif cmd[0] == "PING":
            self.emit("C", "PONG", 0)
        elif cmd[0] == "STATUS":
            self.emit("C", "STATUS", "A=%s,B=%s,C=%s" % (self.usage.state, self.temp_ui.state, self.drain.state))
        elif cmd[0] == "SIM" and cmd[1] == "C":
            self.drain.override = cmd[2] if cmd[2] >= 0 else None
            self.emit("C", "SIM", cmd[2])
        else:
            self.emit("C", "ERR", "UNSUPPORTED")
