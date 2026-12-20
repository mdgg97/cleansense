"""Line protocol (SYS-10, SYS-11, SYS-14).

Device -> PC:  <mod>;<seq>;<event>;<value>\n     e.g.  A;17;USE_START;312
PC -> device:  PING | STATUS | SIM <A|C> <value>
"""


class Encoder:
    def __init__(self):
        self.seq = 0

    def line(self, mod, event, value):
        s = "%s;%d;%s;%s\n" % (mod, self.seq, event, value)
        self.seq = (self.seq + 1) & 0xFFFF       # wrap 65535 -> 0
        return s


def parse_command(text):
    p = text.strip().split()
    if not p:
        return None
    cmd = p[0].upper()
    if cmd in ("PING", "STATUS"):
        return (cmd,)
    if cmd == "SIM" and len(p) == 3 and p[1].upper() in ("A", "C"):
        try:
            return ("SIM", p[1].upper(), int(p[2]))
        except ValueError:
            return None
    return None
