"""Central configuration. Every threshold traces to a system requirement (SYS-x)."""

# --- Module A: usage detection (SYS-1, SYS-2, SYS-3) ---
TOF_NEAR_MM = 400          # SYS-1  enter threshold
TOF_FAR_MM = 600           # SYS-2  leave threshold (hysteresis 400/600)
T_CONFIRM_MS = 1000        # SYS-1  presence must last >= 1.0 s
T_LEAVE_MS = 2000          # SYS-2  absence must last >= 2.0 s
PIR_WINDOW_MS = 10000      # SYS-3  PIR motion within last 10 s
TOF_OUT_OF_RANGE_MM = 8190 # SWA-4  VL53L0X reports >= 8190 when nothing is in range
MEDIAN_N = 5               # SWA-2

# --- Module B: gesture temperature (SYS-4..SYS-7) ---
LEVELS = ("COLD", "WARM", "HOT")
DEFAULT_LEVEL = 1          # SWB-2  WARM
GESTURE_TIMEOUT_MS = 10000 # SYS-6
BLINK_HALF_PERIOD_MS = 250 # SYS-7  2 Hz blink

# --- Module C: drain blockage (SYS-8, SYS-9) ---
EMPTY_MM = 250             # SWC-3  sensor -> bottom of empty bottle
FULL_MM = 50               # SWC-3  sensor -> water surface when full
BLOCK_PCT = 70             # SYS-9
CLEAR_PCT = 50             # SYS-9
T_BLOCK_MS = 5000          # SYS-9
DRAIN_PERIOD_MS = 200      # SWC-1
ECHO_TIMEOUT_US = 30000    # SWC-1

# --- Common ---
LOOP_MS = 50               # SYS-15
FAULT_COUNT = 3            # SYS-13
HEARTBEAT_MS = 10000       # SYS-12
BAUD = 115200              # SYS-10

# --- Pins (HW-2..HW-8). GPIO2/8/9 are strapping pins: never use (HW-7, CR-002) ---
PIN_SDA = 5
PIN_SCL = 6
PIN_PIR = 3
PIN_TRIG = 4
PIN_ECHO = 7               # through 1k/2k divider (HW-4)
PIN_APDS_INT = 10
PIN_LEDS = (0, 1, 20)      # blue, yellow, red (GPIO20 = UART0 RX, free with native USB)
