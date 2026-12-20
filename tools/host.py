"""PC host script for hardware-in-the-loop runs.
Reads event lines from the board, checks format and seq gaps (SYS-10, SYS-11)
and heartbeat timing (SYS-12), and can send commands.

    pip install pyserial
    python tools/host.py COM5               # Windows
    python tools/host.py /dev/ttyACM0 --send PING --send "SIM C 80"
"""
import argparse
import re
import time

import serial  # pyserial

LINE = re.compile(r"^([ABC]);(\d+);([A-Z_]+);([^;]+)$")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("port")
    ap.add_argument("--send", action="append", default=[], help="command to send after connect")
    ap.add_argument("--seconds", type=float, default=0, help="stop after N seconds (0 = run until Ctrl+C)")
    a = ap.parse_args()
    s = serial.Serial(a.port, 115200, timeout=0.2)
    time.sleep(0.5)
    for c in a.send:
        s.write((c + "\n").encode())
    last_seq, last_hb, bad, gaps = None, None, 0, 0
    t0 = time.time()
    try:
        while not a.seconds or time.time() - t0 < a.seconds:
            raw = s.readline().decode(errors="replace").strip()
            if not raw:
                continue
            m = LINE.match(raw)
            now = time.time()
            if not m:
                bad += 1
                print("?? ", raw)
                continue
            mod, seq, ev, val = m.group(1), int(m.group(2)), m.group(3), m.group(4)
            if last_seq is not None and seq != (last_seq + 1) % 65536:
                gaps += 1
                print("!! seq gap: %d -> %d" % (last_seq, seq))
            last_seq = seq
            note = ""
            if ev == "HEARTBEAT":
                if last_hb is not None:
                    note = "  (%.1f s since last)" % (now - last_hb)
                last_hb = now
            print("%8.2f  %s%s" % (now - t0, raw, note))
    except KeyboardInterrupt:
        pass
    print("summary: bad lines=%d, seq gaps=%d" % (bad, gaps))


if __name__ == "__main__":
    main()
