# Specification: components and languages / Spezifikation: Bauteile und Sprachen

Status: draft for baseline BL-0.2 (end of S2) · 16.12.2026 · requirements `ARC-1` … `ARC-6`, tests `TC-21` … `TC-25`

---

## English

### 1. Summary

CleanSense uses three languages, each where industry uses it:

* **MicroPython** runs the firmware on the board.
* **Embedded C** and **C++** implement the two core state machines a second time as portable libraries.
* All three implementations get the same test vectors.

The component set stays as ordered (34.36 €). Each part is good enough for learning. The table in section 3 names what a real product would use instead.

### 2. Programming languages

German job ads for *Embedded Softwareentwickler* ask for C++ in 77.6 %, C in 76.2 % and Python in 25.9 % of cases ([jobtensor, 143 ads, 16.12.2026](https://jobtensor.com/stats/Embedded-Softwareentwickler?lang=en)). In the JetBrains Developer Ecosystem Survey 2025, professionals in IoT and hardware projects name C++ (37 %) and C (33 %) as their preferred languages ([JetBrains, State of Embedded 2025](https://lp.jetbrains.com/the-state-of-embedded-2025)).

| Language | Where | Rules | Test framework | Owner | Req. |
|---|---|---|---|---|---|
| MicroPython 1.29 | `firmware/` on the board: modules, `app.py`, `main.py` | `poll(now)` never blocks, no `sleep()` in modules | pytest + FakeSensors (SIL) | all | ARC-1 |
| Embedded C (C99) | `core/c/drain_core.{h,c}`: distance formula, level %, OK/RISING/BLOCKED | no `malloc`, no hardware access, `stdint.h` types, `-Wall -Wextra -Werror` | Unity (MIT) | DEV (code), TE (tests) | ARC-2 |
| C++17, embedded subset | `core/cpp/usage_core.hpp`: median of 5, IDLE/CANDIDATE/IN_USE/LEAVING | no heap, no exceptions (`-fno-exceptions`), no RTTI, `constexpr` thresholds, `enum class` | GoogleTest (BSD-3) | DEV | ARC-3 |
| Python 3 (PC) | back-to-back runner, `tools/host.py`, doc generator | — | pytest | QA | ARC-4 |

**Why not rewrite all of the firmware in C or C++?**

* A full ESP-IDF firmware in C would replace MicroPython and the SIL tests.
* That is more than four one-week sprints allow for three people learning at the same time.
* Instead, the *logic* is written in C and C++ and tested on the PC. That is how industry tests most embedded code: hardware-independent units with host-based unit tests.
* ESP-IDF itself supports host-based tests with mocks for this reason ([ESP-IDF, Unit Testing on Linux](https://docs.espressif.com/projects/esp-idf/en/v5.0.9/esp32/api-guides/linux-host-testing.html)).

**Getting C onto the board (Could, S4).** MicroPython can load native machine code from `.mpy` files. The `rv32imc` architecture of the ESP32-C3 is supported ([MicroPython .mpy files](https://docs.micropython.org/en/latest/reference/mpyfiles.html)), so `drain_core` can run on the real target without rebuilding the firmware (ARC-6, TC-25). A full user C module is the alternative, but it needs a firmware rebuild ([MicroPython external C modules](https://docs.micropython.org/en/latest/develop/cmodules.html)).

**Back-to-back test (ARC-4, TC-23).**

* A vector file holds timestamped sensor inputs and the expected events, for example `tests/vectors/drain_blocked.json`.
* A Python runner feeds it to `drain.py` and to the compiled C and C++ test programs, then compares the event lists.
* If one implementation differs, either the code or the requirement is wrong. This is the most valuable finding for a test engineer.

### 3. Components

| Function | Chosen | Alternatives | Decision |
|---|---|---|---|
| Controller | ESP32-C3 SuperMini (RISC-V, Wi-Fi, BLE), already owned | RP2040 Pico, STM32 Nucleo, ESP32-S3 | 0 €; runs MicroPython, and ESP-IDF in C/C++ |
| Presence, distance | VL53L0X ToF: up to 2 m, 25° field of view | VL53L1X (4 m, 27°), VL53L4CD (1.3 m, 18°) ([ST](https://community.st.com/s/article/how-to-choose-a-time-of-flight-sensor)), IR barrier | 2 m covers a WC cubicle; ready-made Grove unit |
| Presence, plausibility | HC-SR501 PIR, adjustable delay and sensitivity | AM312 mini PIR: 2.7–12 V, fixed delay of about 2 s, shorter range ([atomic14](https://www.atomic14.com/esp32/sensors/am312/)) | In stock; IR module was out of stock (CR-001) |
| Gesture | APDS-9960 (GY-9960), I2C, IRQ pin | PAJ7620U2 (9 gestures), APDS-9500, TMG39923 | Cheap and well documented. Broadcom ended production: last-time buy 30.06.2024 ([DigiKey](https://forum.digikey.com/t/apds9960-eol-looking-for-alternative/37856)). Fine for learning; a product needs a new part. |
| Water level | HC-SR04: 2–400 cm, 5 V, 15° beam | JSN-SR04T: waterproof, minimum about 25 cm ([Wolles Elektronikkiste](https://wolles-elektronikkiste.de/en/hc-sr04-and-jsn-sr04t-2-0-distance-sensors)). A02YYUW: IP67, UART, 3–450 cm ([DFRobot](https://www.dfrobot.com/product-1935.html)) | 1.49 €. The 2 cm minimum fits a 25 cm bottle; JSN-SR04T would not. A product needs IP67. |

### 4. Toolchain (all free and open source, ARC-5)

| Tool | Licence |
|---|---|
| MicroPython | MIT |
| Thonny, mpremote | MIT |
| esptool | GPL-2.0 |
| GCC | GPL-3.0 |
| CMake | BSD-3 |
| Unity | MIT |
| GoogleTest | BSD-3 |
| pytest | MIT |
| pyserial | BSD-3 |
| GitHub CLI | MIT |

On Windows, use WSL (Ubuntu) or MSYS2 for GCC and CMake.

### 5. Effort and sprint placement

Full calendar: [ROADMAP.md](ROADMAP.md). The core MicroPython plan stays unchanged. The language work is *Should* or *Could*, so it can be cut without failing the project.

| Card | Sprint | Owner | Work | Priority |
|---|---|---|---|---|
| K16 + K25 | S3 | DEV writes `drain_core` in C99, TE writes the Unity tests (about 150 lines of C) | Should |
| K17 + K18 | S3 | DEV writes `usage_core.hpp` in C++17, QA writes GoogleTest + back-to-back | Should |
| K19 | S6 | TE | `drain_core` as native `.mpy` on the ESP32-C3 + HIL comparison | Could |

---

## Deutsch

### 1. Zusammenfassung

CleanSense nutzt drei Sprachen, jeweils dort, wo die Industrie sie einsetzt:

* **MicroPython** betreibt die Firmware auf dem Board.
* **Embedded C** und **C++** implementieren die beiden Kern-Zustandsautomaten ein zweites Mal als portable Bibliotheken.
* Alle drei Implementierungen bekommen dieselben Testvektoren.

Die Bauteile bleiben wie bestellt (34,36 €). Jedes Teil reicht zum Lernen. Die Tabelle in Abschnitt 3 nennt, was ein echtes Produkt stattdessen nutzen würde.

### 2. Programmiersprachen

Deutsche Stellenanzeigen für *Embedded Softwareentwickler* verlangen C++ in 77,6 %, C in 76,2 % und Python in 25,9 % der Fälle ([jobtensor, 143 Anzeigen, 16.12.2026](https://jobtensor.com/stats/Embedded-Softwareentwickler?lang=en)). In der JetBrains Developer Ecosystem Survey 2025 nennen Profis in IoT- und Hardwareprojekten C++ (37 %) und C (33 %) als bevorzugte Sprachen ([JetBrains](https://lp.jetbrains.com/the-state-of-embedded-2025)).

| Sprache | Wo | Regeln | Testframework | Verantwortlich | Anf. |
|---|---|---|---|---|---|
| MicroPython 1.29 | `firmware/` auf dem Board | `poll(now)` blockiert nie | pytest + FakeSensoren | alle | ARC-1 |
| Embedded C (C99) | `core/c/drain_core`: Formel, Füllstand, OK/RISING/BLOCKED | kein `malloc`, kein Hardwarezugriff, `stdint.h`, `-Werror` | Unity | DEV (Code), TE (Tests) | ARC-2 |
| C++17, Embedded-Teilmenge | `core/cpp/usage_core.hpp`: Median, Nutzungsautomat | kein Heap, keine Exceptions, kein RTTI, `constexpr` | GoogleTest | DEV | ARC-3 |
| Python 3 (PC) | Back-to-Back-Runner, `host.py`, Dokugenerator | — | pytest | QA | ARC-4 |

**Warum nicht die ganze Firmware in C oder C++?**

* Eine komplette ESP-IDF-Firmware würde MicroPython und die SIL-Tests ersetzen.
* Das ist mehr, als vier einwöchige Sprints für drei Lernende erlauben.
* Stattdessen wird die *Logik* in C und C++ geschrieben und am PC getestet. So testet die Industrie den Großteil von Embedded-Code: hardwareunabhängige Einheiten mit hostbasierten Unit-Tests.

**C auf das Board bringen (Could, S4).** MicroPython lädt nativen Maschinencode aus `.mpy`-Dateien. Die Architektur `rv32imc` des ESP32-C3 wird unterstützt, deshalb läuft `drain_core` ohne neue Firmware auf dem Target (ARC-6, TC-25).

**Back-to-Back-Test (ARC-4, TC-23).** Eine Vektordatei enthält Sensoreingaben mit Zeitstempel und die erwarteten Ereignisse. Python-Modul, C-Programm und C++-Programm müssen exakt dieselben Ereignisse liefern. Weicht eine Implementierung ab, ist entweder der Code oder die Anforderung falsch.

### 3. Bauteile

| Funktion | Gewählt | Alternativen | Entscheidung |
|---|---|---|---|
| Controller | ESP32-C3 SuperMini, vorhanden | RP2040 Pico, STM32 Nucleo, ESP32-S3 | 0 €; MicroPython und ESP-IDF in C/C++ |
| Anwesenheit, Abstand | VL53L0X: bis 2 m, 25° | VL53L1X (4 m), VL53L4CD (1,3 m, 18°), IR-Lichtschranke | 2 m reichen für eine WC-Kabine |
| Anwesenheit, Plausibilität | HC-SR501 PIR | AM312 (3,3 V, fest ca. 2 s, kürzere Reichweite) | lieferbar, einstellbar |
| Geste | APDS-9960 | PAJ7620U2, APDS-9500, TMG39923 | günstig. Produktion eingestellt (letzter Kauf 30.06.2024): zum Lernen in Ordnung, für ein Produkt nicht |
| Wasserstand | HC-SR04: 2–400 cm | JSN-SR04T (wasserdicht, Mindestabstand ca. 25 cm), A02YYUW (IP67, UART, 3–450 cm) | 1,49 €. 2 cm Mindestabstand passt zur 25-cm-Flasche; ein Produkt braucht IP67 |

### 4. Toolchain und Aufwand

Alle Werkzeuge sind kostenlos und Open Source (Tabelle im englischen Teil, ARC-5). Unter Windows liefern WSL (Ubuntu) oder MSYS2 GCC und CMake. Die Sprachaufgaben K16–K18 liegen in S3 (*Should*), K19 in S6 (*Could*). Gesamtplan: ROADMAP.md. Sie können gestrichen werden, ohne dass das Projekt scheitert.
