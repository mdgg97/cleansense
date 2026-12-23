# Hardware

## Wiring / Verdrahtung (ESP32-C3 SuperMini)

| Part / Bauteil | Pin | Supply / Versorgung | Note / Hinweis |
|---|---|---|---|
| VL53L0X (M5Stack unit, Grove → Dupont cable) | SDA GPIO5, SCL GPIO6 | **3.3 V only** | I2C 0x29 |
| APDS-9960 | SDA GPIO5, SCL GPIO6, INT GPIO10 | **3.3 V only** | I2C 0x39 |
| HC-SR501 PIR | OUT GPIO3 | 5 V | output is 3.3 V logic / Ausgang 3,3 V |
| HC-SR04 | TRIG GPIO4, ECHO → divider → GPIO7 | 5 V | ECHO ─ 1 kΩ ─┬─ GPIO7, ┴ 2 kΩ ─ GND (≈ 3.3 V) |
| LEDs blue / yellow / red | GPIO0 / GPIO1 / GPIO20 | — | 220 Ω series resistor each |
| **Do not use** | GPIO2, GPIO8, GPIO9 | | strapping pins (boot mode) / Strapping-Pins (CR-002) |

Measure GPIO7 with a multimeter before connecting it (TC-18). / GPIO7 vor dem Anschließen messen (TC-18).

![Wiring: schematic and breadboard layout](wiring.svg)

The drawing is generated from `firmware/config.py` by `python tools/wiring_svg.py`. / Die Zeichnung wird aus `firmware/config.py` erzeugt.

### Wires / Kabel (counted from the drawing)

| Connection / Verbindung | Type | Qty |
|---|---|---|
| Board 1 → board 2: 5V, GND ×2, 3V3, SDA, SCL, GPIO7, 3 LEDs | M-M | 10 |
| GND jumper on board 2 | M-M | 1 |
| VL53L0X Grove cable (female ends) → breadboard | M-M | 4 |
| PIR 3, HC-SR04 4, APDS-9960 5 pins → breadboard | M-F | 12 |
| **Total** | | **15 M-M, 12 M-F** (one 40-pack each, 20 cm) |

The GY-9960 board and the SuperMini may come with loose pin headers that must be soldered. / Stiftleisten müssen evtl. gelötet werden.

## Bill of materials / Stückliste (Berrybase, 16.12.2026)

| Item | Qty | Price |
|---|---|---|
| M5Stack ToF unit (VL53L0X), M5-U010 | 1 | 9.90 € |
| seeed Grove adapter cable, 4-pin Dupont female, 5 pcs, SE-110990028 | 1 | 3.90 € |
| APDS-9960 gesture sensor, GY-9960 | 1 | 3.70 € |
| HC-SR501 PIR sensor | 1 | 2.15 € |
| HC-SR04 ultrasonic sensor | 1 | 1.49 € |
| Mini breadboard 170 contacts, BB-170P-YELLOW | 2 | 3.60 € |
| 40-pin jumper cable M-F 20 cm, DUPK-40-FM-20 | 1 | 1.80 € |
| 40-pin jumper cable M-M 20 cm, DUPK-40-MM-20 | 1 | 1.80 € |
| Metal film resistor 1 kΩ / 2 kΩ / 220 Ω | 2 / 2 / 3 | 0.35 € |
| LED 5 mm blue / red / yellow | 1 / 1 / 1 | 0.72 € |
| **Subtotal 29.41 € + shipping 4.95 €** | | **34.36 €** |

Also needed: the ESP32-C3 SuperMini, a USB-C **data** cable, a 1.5 l plastic bottle with the top cut off.

## Flashing / Aufspielen

1. Install MicroPython 1.29 for ESP32-C3 (Thonny: *Install or update MicroPython*, or `esptool`).
2. Copy third-party drivers to `/lib` on the board: a MicroPython **VL53L0X** driver (module name `vl53l0x`, class `VL53L0X`) and a MicroPython **APDS-9960** driver (module `APDS9960LITE`). Use only drivers with an open-source licence (MIT preferred) and check their API; adapt `firmware/hw.py` if the names differ.
3. Copy `firmware/*.py` to the board root (Thonny, or `mpremote cp firmware/*.py :`). `main.py` starts automatically.
4. On the PC: `python tools/host.py COM5` (Windows) or `/dev/ttyACM0` (Linux).

`hw.py` has not been run on hardware yet; that is the first task of sprint S1. / `hw.py` wurde noch nicht an der Hardware ausgeführt; das ist die erste Aufgabe in Sprint S1.

## Drain test rig / Abfluss-Prüfaufbau

The HC-SR04 looks down into the bottle from about 250 mm above its bottom (`EMPTY_MM`); full water level is 50 mm below the sensor (`FULL_MM`). Calibrate both values in `config.py` with a ruler. Keep the sensor ≥ 5 cm above the highest water level (FMEA R-6).
