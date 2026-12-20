"""System tests TC-01..TC-16 (SIL). Marker docstrings name the verified requirements."""
import re
import pytest
from fakes import Bench
from drain import echo_to_mm, level_pct
from proto import Encoder, parse_command


@pytest.fixture
def b():
    return Bench()


def get_in_use(b):
    b.pir.v = 1
    b.tof.mm = 300
    b.run(1500)
    b.pir.v = 0


# ---------- Module A ----------
def test_tc01_presence_1_5s_gives_one_use_start(b):
    """TC-01 -> SYS-1, SWA-1, SWA-3"""
    b.pir.v = 1
    b.tof.mm = 300
    b.run(1500)
    assert len(b.events("USE_START")) == 1


def test_tc02_presence_0_8s_gives_nothing(b):
    """TC-02 -> SYS-1 (boundary value below 1.0 s)"""
    b.pir.v = 1
    b.tof.mm = 300
    b.run(800)
    b.tof.mm = 900
    b.run(1000)
    assert b.events("USE_START") == []


def test_tc03_hysteresis_band_keeps_in_use(b):
    """TC-03 -> SYS-2, SWA-3"""
    get_in_use(b)
    b.tof.mm = 500
    b.run(3000)
    assert b.app.usage.state == "IN_USE"
    assert b.events("USE_END") == []


def test_tc04_leaving_2_5s_gives_use_end(b):
    """TC-04 -> SYS-2"""
    get_in_use(b)
    b.tof.mm = 900
    b.run(2500)
    assert len(b.events("USE_END")) == 1


def test_tc05_static_object_without_motion(b):
    """TC-05 -> SYS-3, SWA-5"""
    b.tof.mm = 300
    b.run(3000)
    assert b.events("USE_START") == []


def test_tc06_tof_fault(b):
    """TC-06 -> SYS-13, SWA-6"""
    b.pir.v = 1
    b.tof.broken = True
    b.run(1000)
    assert len(b.events("SENSOR_FAULT", "A")) == 1
    assert b.events("USE_START") == []


def test_out_of_range_is_far(b):
    """TC-20 -> SWA-4"""
    get_in_use(b)
    b.tof.mm = 8190
    b.run(2500)
    assert len(b.events("USE_END")) == 1


def test_single_spike_is_filtered(b):
    """TC-20 -> SWA-2 median filter: one bad reading does not start a session"""
    b.pir.v = 1
    for _ in range(40):
        b.tof.mm = 900
        b.run(200)
        b.tof.mm = 100
        b.run(50)
    assert b.events("USE_START") == []


# ---------- Module B ----------
def test_tc07_saturates_at_hot(b):
    """TC-07 -> SYS-4, SYS-5, SWB-1, SWB-2, SWB-3, SWB-5"""
    for g in ("RIGHT", "RIGHT", "UP"):
        b.gesture(g)
        b.run(300)
    assert [v for _, v in b.events("TEMP_SET")] == ["HOT"]


def test_tc08_timeout_discards_pending(b):
    """TC-08 -> SYS-6, SWB-3"""
    b.gesture("LEFT")
    b.run(11000)
    assert b.events("TEMP_SET") == []
    assert b.ui.level == 1 and b.ui.pending is None


def test_near_far_ignored(b):
    """TC-20 -> SWB-6"""
    b.gesture("NEAR")
    b.gesture("FAR")
    b.run(300)
    assert b.ui.pending is None


def test_pending_led_blinks(b):
    """TC-20 -> SYS-7, SWB-4 (logic only; TC-09 checks the real LED)"""
    b.gesture("RIGHT")
    b.run(2000)
    assert b.leds.history.count(None) >= 3


def test_apds_missing(b):
    """TC-20 -> SWB-7, SYS-13"""
    b.ges.broken = True
    b.ui.irq()
    b.run(1000)
    assert len(b.events("SENSOR_FAULT", "B")) == 1


# ---------- Module C ----------
def test_level_formula():
    """TC-20 -> SYS-8, SWC-2, SWC-3"""
    assert round(echo_to_mm(1458)) == 250
    assert level_pct(250) == 0 and level_pct(50) == 100 and level_pct(150) == 50


def test_tc10_blockage(b):
    """TC-10 -> SYS-8, SYS-9"""
    b.us.level = 75
    b.run(6000)
    assert len(b.events("BLOCKAGE")) == 1


def test_tc11_short_rise_no_alarm(b):
    """TC-11 -> SYS-9, SWC-4"""
    b.us.level = 75
    b.run(3000)
    b.us.level = 40
    b.run(4000)
    assert b.events("BLOCKAGE") == []


def test_tc12_hysteresis_clear(b):
    """TC-12 -> SYS-9"""
    b.us.level = 80
    b.run(6000)
    b.us.level = 60
    b.run(2000)
    assert b.app.drain.state == "BLOCKED"
    b.us.level = 45
    b.run(1000)
    assert len(b.events("BLOCKAGE_CLEAR")) == 1


def test_tc13_echo_fault(b):
    """TC-13 -> SYS-13, SWC-1"""
    b.us.broken = True
    b.run(1000)
    assert len(b.events("SENSOR_FAULT", "C")) == 1


# ---------- Protocol / integration ----------
LINE = re.compile(r"^[ABC];\d+;[A-Z_]+;[^;\n]+\n$")


def test_tc14_format_and_seq(b):
    """TC-14 -> SYS-10, SYS-11, SWC-6"""
    for _ in range(6):
        b.pir.v = 1
        b.tof.mm = 300
        b.run(3000)
        b.tof.mm = 900
        b.pir.v = 0
        b.run(4000)
        b.gesture("RIGHT")
        b.gesture("UP")
    b.run(18000)
    assert len(b.lines) > 5
    assert all(LINE.match(l) for l in b.lines)
    seqs = [int(l.split(";")[1]) for l in b.lines]
    assert seqs == list(range(len(seqs)))


def test_seq_wraps():
    """TC-20 -> SYS-11"""
    e = Encoder()
    e.seq = 65535
    assert e.line("C", "X", 1).startswith("C;65535;")
    assert e.line("C", "X", 1).startswith("C;0;")


def test_tc15_heartbeat_interval(b):
    """TC-15 -> SYS-12, SWC-7"""
    b.run(60000)
    hb = [int(v) for _, v in b.events("HEARTBEAT")]
    assert len(hb) >= 5
    assert all(9 <= y - x <= 11 for x, y in zip(hb, hb[1:]))


def test_tc16_commands(b):
    """TC-16 -> SYS-14, SWC-8"""
    b.app.command("PING")
    assert len(b.events("PONG")) == 1
    b.app.command("SIM C 80")
    b.run(6000)
    assert len(b.events("BLOCKAGE")) == 1
    b.app.command("STATUS")
    assert b.events("STATUS")[0][1] == "A=IDLE,B=CONFIRMED,C=BLOCKED"
    b.app.command("FOO")
    assert len(b.events("ERR")) == 1


def test_parse_command():
    """TC-20 -> SWI-4"""
    assert parse_command("sim c 42") == ("SIM", "C", 42)
    assert parse_command("SIM X 1") is None
    assert parse_command("") is None
