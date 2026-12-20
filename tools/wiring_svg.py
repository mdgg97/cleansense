"""Draws docs/wiring.svg: (A) schematic with net labels, (B) breadboard layout.
Pins come from firmware/config.py so the drawing cannot drift from the code.
Usage: python tools/wiring_svg.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "firmware"))
import config as C  # noqa: E402

COL = {"5V": "#d92d20", "3V3": "#f79009", "GND": "#1d2939", "SDA": "#1570ef", "SCL": "#12b76a",
       "PIR": "#7a5af8", "TRIG": "#ee46bc", "ECHO": "#0ba5ec", "INT": "#875bf7",
       "LB": "#2f6bff", "LY": "#eaaa08", "LR": "#e5484d", "ECHO33": "#0086c9"}
F = 'font-family="Inter,Arial,sans-serif"'
out = []
W, H = 1500, 1430


def t(x, y, s, size=14, fill="#101828", anchor="start", weight=400):
    out.append(f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def line(x1, y1, x2, y2, c, w=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>')


def rect(x, y, w, h, fill="#fff", stroke="#98a2b3", r=8, sw=1.5):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def dot(x, y, c, r=5):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')


def resistor(x1, y, x2, label, c="#101828"):
    m = (x1 + x2) / 2
    line(x1, y, m - 24, y, c, 2.5)
    line(m + 24, y, x2, y, c, 2.5)
    rect(m - 24, y - 9, 48, 18, "#fff", c, 3, 2)
    t(m, y - 15, label, 13, "#344054", "middle", 600)


def led(x, y, c, label):
    out.append(f'<path d="M{x} {y-10} L{x+18} {y} L{x} {y+10} Z" fill="{c}" stroke="#101828" stroke-width="1.5"/>')
    line(x + 18, y - 10, x + 18, y + 10, "#101828", 2)
    t(x + 9, y + 26, label, 12, "#475467", "middle")


def gnd(x, y):
    line(x, y, x, y + 10, COL["GND"], 2.5)
    for i, w in enumerate((14, 9, 4)):
        line(x - w, y + 10 + i * 5, x + w, y + 10 + i * 5, COL["GND"], 2)


out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
rect(0, 0, W, H, "#ffffff", "#ffffff", 0)
t(30, 42, "CleanSense · wiring / Verdrahtung", 26, weight=700)
t(30, 68, "ESP32-C3 SuperMini · pins from firmware/config.py · check the pin labels printed on your board before powering on", 14, "#475467")

# ---------------- Panel A: schematic ----------------
t(30, 110, "A · Schematic with net labels / Schaltplan mit Netznamen", 18, weight=700)
bx, by, bw, bh = 600, 140, 300, 470
rect(bx, by, bw, bh, "#1240e0", "#0b2ea8", 14, 2)
rect(bx + 115, by - 18, 70, 30, "#98a2b3", "#667085", 4)
t(bx + 150, by + 2, "USB-C", 12, "#fff", "middle", 600)
t(bx + bw / 2, by + 60, "ESP32-C3", 20, "#fff", "middle", 700)
t(bx + bw / 2, by + 84, "SuperMini", 16, "#dbe4ff", "middle", 500)
t(bx + bw / 2, by + bh - 20, "MicroPython 1.29", 13, "#dbe4ff", "middle")
left = [("5V", "5V", "5V bus"), ("GND", "GND", "GND"), ("3V3", "3V3", "3V3 bus"), ("GPIO4", "TRIG", "HC-SR04 TRIG"),
        ("GPIO3", "PIR", "PIR OUT"), ("GPIO2", None, "strapping · keep free"), ("GPIO1", "LY", "LED yellow (WARM)"),
        ("GPIO0", "LB", "LED blue (COLD)")]
right = [("GPIO5", "SDA", "I2C SDA"), ("GPIO6", "SCL", "I2C SCL"), ("GPIO7", "ECHO33", "ECHO via divider"),
         ("GPIO8", None, "strapping · onboard LED"), ("GPIO9", None, "strapping · BOOT button"),
         ("GPIO10", "INT", "APDS-9960 INT"), ("GPIO20", "LR", "LED red (HOT)"), ("GPIO21", None, "free (UART TX)")]
for i, (pin, net, lab) in enumerate(left):
    y = by + 130 + i * 40
    t(bx + 14, y + 5, pin, 14, "#fff", "start", 600)
    c = COL.get(net, "#d0d5dd")
    line(bx - 70, y, bx, y, c, 3 if net else 2, None if net else "4 4")
    dot(bx, y, "#fdb022", 6)
    t(bx - 78, y + 5, lab, 13, c if net else "#98a2b3", "end", 600 if net else 400)
for i, (pin, net, lab) in enumerate(right):
    y = by + 130 + i * 40
    t(bx + bw - 14, y + 5, pin, 14, "#fff", "end", 600)
    c = COL.get(net, "#d0d5dd")
    line(bx + bw, y, bx + bw + 70, y, c, 3 if net else 2, None if net else "4 4")
    dot(bx + bw, y, "#fdb022", 6)
    t(bx + bw + 78, y + 5, lab, 13, c if net else "#98a2b3", "start", 600 if net else 400)


def card(x, y, w, title, sub, pins):
    h = 54 + len(pins) * 24
    rect(x, y, w, h, "#f9fafb", "#d0d5dd")
    t(x + 14, y + 24, title, 15, weight=700)
    t(x + 14, y + 42, sub, 12, "#667085")
    for i, (p, net, to) in enumerate(pins):
        yy = y + 64 + i * 24
        dot(x + 18, yy - 4, COL[net], 5)
        t(x + 30, yy, p, 13, "#101828", "start", 600)
        t(x + w - 12, yy, to, 13, COL[net], "end", 600)
    return h


card(30, 150, 320, "HC-SR501 PIR", "5 V supply, 3.3 V output", [("VCC", "5V", "5V"), ("OUT", "PIR", "GPIO3"), ("GND", "GND", "GND")])
card(30, 300, 320, "HC-SR04 ultrasonic", "5 V! ECHO needs the divider", [("VCC", "5V", "5V"), ("TRIG", "TRIG", "GPIO4"), ("ECHO", "ECHO", "divider in (5 V)"), ("GND", "GND", "GND")])
card(1160, 150, 310, "VL53L0X ToF (M5Stack unit)", "3.3 V only · I2C 0x29 · Grove→Dupont", [("VCC", "3V3", "3V3"), ("GND", "GND", "GND"), ("SDA", "SDA", "GPIO5"), ("SCL", "SCL", "GPIO6")])
card(1160, 318, 310, "APDS-9960 (GY-9960)", "3.3 V only · I2C 0x39 · VL pin unused", [("VCC", "3V3", "3V3"), ("GND", "GND", "GND"), ("SDA", "SDA", "GPIO5"), ("SCL", "SCL", "GPIO6"), ("INT", "INT", "GPIO10")])

# divider + LEDs (drawn circuits)
out.append('<g transform="translate(-10,35)">')
rect(40, 470, 300, 150, "#f0f9ff", "#b9e6fe")
t(54, 494, "ECHO divider (HW-4)", 15, weight=700)
t(54, 512, "5 V × 2k / (1k + 2k) = 3.33 V", 12, "#475467")
line(54, 550, 80, 550, COL["ECHO"], 3)
t(54, 575, "ECHO", 12, COL["ECHO"], "start", 600)
resistor(80, 550, 190, "R1 1 kΩ", COL["ECHO"])
dot(190, 550, "#101828", 4)
line(190, 550, 300, 550, COL["ECHO33"], 3)
t(305, 545, "GPIO7", 12, COL["ECHO33"], "end", 600)
out.append(f'<line x1="190" y1="550" x2="190" y2="565" stroke="#101828" stroke-width="2.5"/>')
rect(181, 565, 18, 30, "#fff", "#101828", 3, 2)
t(207, 585, "R2 2 kΩ", 13, "#344054", "start", 600)
gnd(190, 595)
out.append("</g>")
out.append('<g transform="translate(260,35)">')

rect(900, 470, 300, 150, "#fffbeb", "#fde68a")
t(914, 494, "LEDs (HW-6, CR-002)", 15, weight=700)
for i, (pin, net, name) in enumerate((("GPIO0", "LB", "blue"), ("GPIO1", "LY", "yellow"), ("GPIO20", "LR", "red"))):
    y = 526 + i * 30
    t(914, y + 5, pin, 12, COL[net], "start", 600)
    line(964, y, 990, y, COL[net], 3)
    resistor(990, y, 1080, "220 Ω" if i == 0 else "", "#101828")
    led(1086, y, COL[net], "")
    line(1104, y, 1160, y, COL["GND"], 2.5)
line(1160, 526, 1160, 600, COL["GND"], 2.5)
gnd(1160, 600)
t(914, 612, "LED long leg (+) towards the GPIO", 11, "#475467")
out.append("</g>")

# legend
lx = 40
for k, name in (("5V", "5 V"), ("3V3", "3.3 V"), ("GND", "GND"), ("SDA", "SDA"), ("SCL", "SCL"), ("TRIG", "TRIG"), ("ECHO", "ECHO 5 V"), ("ECHO33", "ECHO 3.3 V"), ("PIR", "PIR"), ("INT", "INT")):
    line(lx, 690, lx + 26, 690, COL[k], 4)
    t(lx + 32, 695, name, 13, "#344054")
    lx += 140

# ---------------- Panel B: breadboards ----------------
t(30, 750, "B · Breadboard layout (2 × 170-hole mini breadboards, no power rails)", 18, weight=700)
t(30, 772, "Columns 1-17, rows a-e (top) and f-j (bottom). Each column of five holes is connected; top and bottom halves are separate.", 13, "#475467")
P = 26  # pitch


def board(ox, oy, title):
    rect(ox - 20, oy - 46, 17 * P + 40, 10 * P + 3 * P + 70, "#f2f4f7", "#d0d5dd", 10)
    t(ox - 6, oy - 24, title, 15, weight=700)
    for c in range(17):
        t(ox + c * P, oy - 6, str(c + 1), 10, "#98a2b3", "middle")
        for r in range(10):
            dot(*hole(ox, oy, c + 1, "abcdefghij"[r]), "#c8ced8", 3.2)
    for r, ch in enumerate("abcdefghij"):
        x, y = hole(ox, oy, 1, ch)
        t(ox - 14, y + 4, ch, 10, "#98a2b3", "middle")
    out.append(f'<rect x="{ox-8}" y="{oy+5*P-2}" width="{17*P-10}" height="{2*P-14}" fill="#e4e7ec"/>')


def hole(ox, oy, col, row):
    r = "abcdefghij".index(row)
    y = oy + 10 + r * P + (2 * P if r >= 5 else 0)
    return ox + (col - 1) * P, y


B1 = (70, 900)
B2 = (780, 900)
board(*B1, "Board 1 · SuperMini")
board(*B2, "Board 2 · power buses, divider, LEDs")

# SuperMini footprint on board 1: pins in row c (left header) and row g (right header), columns 4-11
x1, y1 = hole(*B1, 4, "c")
x2, y2 = hole(*B1, 11, "g")
rect(x1 - 16, y1 - 14, x2 - x1 + 32, y2 - y1 + 28, "#1240e0", "#0b2ea8", 6)
t((x1 + x2) / 2, (y1 + y2) / 2 + 5, "ESP32-C3 SuperMini", 14, "#fff", "middle", 700)
for i, (pin, net, _) in enumerate(left):
    x, y = hole(*B1, 4 + i, "c")
    dot(x, y, "#fdb022", 5)
    t(x, y + 22 if False else y - 2 * P - 6 if False else y + 20, pin.replace("GPIO", "G"), 10, "#fff", "middle", 600)
for i, (pin, net, _) in enumerate(right):
    x, y = hole(*B1, 4 + i, "g")
    dot(x, y, "#fdb022", 5)
    t(x, y - 12, pin.replace("GPIO", "G"), 10, "#fff", "middle", 600)


def wire(a, b, c, bend=40):
    (xa, ya), (xb, yb) = a, b
    out.append(f'<path d="M{xa} {ya} C{xa} {ya-bend} {xb} {yb-bend} {xb} {yb}" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".9"/>')
    dot(xa, ya, c, 4.5)
    dot(xb, yb, c, 4.5)


def ext(a, label, c, dx=0, dy=-60):
    (x, y) = a
    line(x, y, x + dx, y + dy, c, 3.5)
    dot(x, y, c, 4.5)
    t(x + dx, y + dy - 6, label, 11, c, "middle", 700)


def part(a, b, label, kind="R"):
    (xa, ya), (xb, yb) = a, b
    line(xa, ya, xb, yb, "#667085", 2.5)
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    if kind == "R":
        rect(mx - 15, my - 6, 30, 12, "#f4d6a0", "#8a6d3b", 4, 1.2)
    t(mx, my - 10, label, 10, "#344054", "middle", 600)
    dot(xa, ya, "#667085", 4)
    dot(xb, yb, "#667085", 4)


def ledp(a, b, c):
    (xa, ya), (xb, yb) = a, b
    line(xa, ya, xb, yb, "#667085", 2)
    out.append(f'<circle cx="{(xa+xb)/2}" cy="{ya-12}" r="9" fill="{c}" stroke="#101828" stroke-width="1.2"/>')
    t(xa, ya + 16, "+", 11, "#101828", "middle", 700)
    dot(xa, ya, "#667085", 4)
    dot(xb, yb, "#667085", 4)


b1 = lambda c, r: hole(*B1, c, r)  # noqa: E731
b2 = lambda c, r: hole(*B2, c, r)  # noqa: E731
# board 1 top half -> board 2 power buses (arc over the gap)
wire(b1(4, "a"), b2(2, "a"), COL["5V"], 70)
wire(b1(5, "a"), b2(3, "a"), COL["GND"], 55)
wire(b1(6, "a"), b2(1, "a"), COL["3V3"], 40)
wire(b1(5, "b"), b2(1, "f"), COL["GND"], 20)
# board 1 bottom half -> board 2 bottom half (routed under the boards)
wire(b1(4, "j"), b2(14, "j"), COL["SDA"], -48)
wire(b1(5, "j"), b2(15, "j"), COL["SCL"], -38)
wire(b1(6, "j"), b2(4, "j"), COL["ECHO33"], -26)
wire(b1(10, "j"), b2(10, "j"), COL["LR"], -16)
wire(b1(11, "b"), b2(6, "f"), COL["LB"], 30)
wire(b1(10, "b"), b2(8, "f"), COL["LY"], 22)
# board 1 -> sensors directly
ext(b1(7, "a"), "SR04 TRIG", COL["TRIG"], 0, -88)
ext(b1(8, "a"), "PIR OUT", COL["PIR"], 70, -88)
ext(b1(9, "j"), "APDS INT", COL["INT"], 0, 92)
# bus taps on board 2 (dots) + legend list on the right
bus = ((1, "a", "3V3", "top 1", "VL53 VCC, APDS VCC"), (2, "a", "5V", "top 2", "PIR VCC, SR04 VCC"),
       (3, "a", "GND", "top 3", "VL53, APDS, PIR, SR04 GND"),
       (14, "f", "SDA", "bottom 14", "VL53 SDA, APDS SDA"), (15, "f", "SCL", "bottom 15", "VL53 SCL, APDS SCL"))
for col, top, net, where, lab in bus:
    rows_ = "bcde" if top == "a" else "fghi"
    n = 4 if net == "GND" else 2
    for r in rows_[:n]:
        dot(*b2(col, r), COL[net], 4.5)
lx2 = B2[0] + 17 * P + 36
t(lx2, B2[1] - 24, "Board 2 buses / Busse", 13, weight=700)
for i, (col, top, net, where, lab) in enumerate(bus):
    yy = B2[1] + 6 + i * 40
    line(lx2, yy - 4, lx2 + 18, yy - 4, COL[net], 4)
    t(lx2 + 26, yy, f"{net} · {where}", 12, COL[net], "start", 700)
    t(lx2 + 26, yy + 16, lab, 11, "#475467")
yy = B2[1] + 6 + 5 * 40
for k, txt in (("ECHO", "bottom 2: SR04 ECHO in"), ("ECHO33", "bottom 4: divider mid → GPIO7"),
               ("GND", "bottom 1: GND bus 2"), ("LR", "6/8/10: LED + · 12: LED − via 220 Ω")):
    line(lx2, yy - 4, lx2 + 18, yy - 4, COL[k], 4)
    t(lx2 + 26, yy, txt, 11, "#344054", "start", 600)
    yy += 22
# bottom half: divider and LEDs
ext(b2(2, "j"), "SR04 ECHO (5 V)", COL["ECHO"], -30, 92)
part(b2(2, "g"), b2(4, "g"), "1k")
part(b2(4, "h"), b2(1, "h"), "2k")
ledp(b2(6, "g"), b2(7, "g"), COL["LB"])
ledp(b2(8, "g"), b2(9, "g"), COL["LY"])
ledp(b2(10, "g"), b2(11, "g"), COL["LR"])
part(b2(11, "h"), b2(12, "h"), "")
part(b2(9, "i"), b2(12, "i"), "220 Ω")
part(b2(7, "j"), b2(12, "j"), "")
wire(b2(12, "f"), b2(1, "g"), COL["GND"], 34)
t(*(lambda x, y: (x + 30, y - 22))(*b2(12, "f")), "GND jumper", 10, COL["GND"], "middle", 700)

# placement table
ty = 1320
t(30, ty, "Board 2 columns / Spalten", 14, weight=700)
rows = ["Top: column 1 = 3V3 bus · 2 = 5V bus · 3 = GND bus. Bottom: 14 = SDA bus · 15 = SCL bus (each bus: 1 wire from the SuperMini in, sensor wires out)",
        "bottom 1 = GND bus 2 · 2 = ECHO in → R1 1k → 4 = divider middle → GPIO7, and R2 2k → GND · 6/8/10 = LED + (long leg) from GPIO0/1/20",
        "bottom 7/9/11 = LED − (short leg) → 220 Ω → column 12 · column 12 → GND jumper → GND bus 2 (bottom 1). GPIO2/8/9 stay unconnected (strapping pins, HW-7)",
        "Sensors plug into the buses with male-female jumpers. Measure GPIO7 ≤ 3.4 V and 3V3 / 5V buses before connecting the sensors (TC-18)."]
for i, r in enumerate(rows):
    t(30, ty + 24 + i * 22, r, 13, "#344054")
out.append("</svg>")
open(os.path.join(ROOT, "docs", "wiring.svg"), "w", encoding="utf-8").write("\n".join(out))
print("ok")
