# Requirements / Anforderungen

> Generated from `requirements.json` by `tools/build_docs.py`. Do not edit by hand.
> Generiert aus `requirements.json` mit `tools/build_docs.py`. Nicht von Hand bearbeiten.

Baseline **BL-0.1** · 16.12.2026 · 103 objects

## Stakeholder requirements / Stakeholder-Anforderungen

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| STK-1 | The system shall detect a person using the WC without any touch. | Das System muss die Nutzung des WCs berührungslos erkennen. | Must | Test Engineer | Approved | Test |  | SYS-1 SYS-2 SYS-3 |
| STK-2 | The user shall select the water temperature by hand gesture, without touch. | Der Nutzer soll die Wassertemperatur per Handgeste ohne Berührung wählen können. | Should | QA Engineer | Approved | Test |  | SYS-4 SYS-5 SYS-6 SYS-7 |
| STK-3 | The facility manager shall be warned before the drain overflows. | Der Facility Manager muss gewarnt werden, bevor der Abfluss überläuft. | Must | Test Engineer | Approved | Test |  | SYS-8 SYS-9 |
| STK-4 | Maintenance staff shall see all events on a PC in real time. | Das Wartungspersonal muss alle Ereignisse in Echtzeit am PC sehen. | Must | Developer | Approved | Demo |  | SYS-10 SYS-11 SYS-12 |
| STK-5 | A faulty or disconnected sensor shall never cause a false use event or a false alarm. | Ein defekter oder abgezogener Sensor darf nie ein falsches Nutzungsereignis oder einen Fehlalarm auslösen. | Must | Team | Approved | Test |  | SYS-3 SYS-12 SYS-13 SYS-15 HW-3 HW-7 SWA-2 |
| STK-6 | Every system function shall be verifiable by an automated test. | Jede Systemfunktion muss durch einen automatisierten Test verifizierbar sein. | Must | QA Engineer | Approved | Inspection |  | SYS-14 HW-1 SWI-5 |
| STK-7 | Total hardware cost shall not exceed 35 € including shipping. | Die Hardwarekosten dürfen inklusive Versand 35 € nicht überschreiten. | Should | Team | Approved | Inspection |  | HW-9 |

## System requirements / Systemanforderungen

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SYS-1 | USE_START shall be sent when the filtered ToF distance stays below 400 mm for at least 1.0 s. | USE_START muss gesendet werden, wenn der gefilterte ToF-Abstand mindestens 1,0 s unter 400 mm bleibt. | Must | Developer | Approved | Test | STK-1 | HW-2 SWA-1 SWA-2 SWA-3 TC-01 TC-02 |
| SYS-2 | USE_END shall be sent when the distance stays above 600 mm for at least 2.0 s (hysteresis 400/600 mm). | USE_END muss gesendet werden, wenn der Abstand mindestens 2,0 s über 600 mm bleibt (Hysterese 400/600 mm). | Must | Developer | Approved | Test | STK-1 | SWA-3 SWA-4 TC-03 TC-04 |
| SYS-3 | USE_START shall only be sent if the PIR sensor reported motion within the last 10 s. | USE_START darf nur gesendet werden, wenn der PIR-Sensor in den letzten 10 s Bewegung gemeldet hat. | Should | Developer | Approved | Test | STK-1 STK-5 | HW-5 SWA-5 TC-05 |
| SYS-4 | A LEFT/RIGHT gesture shall lower/raise the pending level COLD–WARM–HOT by one step, saturating at the ends. | Eine LINKS/RECHTS-Geste muss die vorläufige Stufe KALT–WARM–HEISS um eine Stufe senken/erhöhen, an den Enden begrenzt. | Should | QA Engineer | Approved | Test | STK-2 | HW-2 SWB-2 SWB-3 SWB-6 TC-07 |
| SYS-5 | An UP gesture shall confirm the pending level and send TEMP_SET within 200 ms. | Eine HOCH-Geste muss die vorläufige Stufe bestätigen und TEMP_SET innerhalb von 200 ms senden. | Should | QA Engineer | Approved | Test | STK-2 | HW-8 SWB-1 SWB-3 SWB-5 TC-07 |
| SYS-6 | A pending level not confirmed within 10 s shall be discarded. | Eine vorläufige Stufe, die nicht innerhalb von 10 s bestätigt wird, muss verworfen werden. | Should | QA Engineer | Approved | Test | STK-2 | SWB-3 TC-08 |
| SYS-7 | The LEDs shall show the level (blue/yellow/red); a pending level shall blink at 2 Hz. | Die LEDs müssen die Stufe anzeigen (blau/gelb/rot); eine vorläufige Stufe muss mit 2 Hz blinken. | Could | QA Engineer | Approved | Demo | STK-2 | HW-6 SWB-4 TC-09 |
| SYS-8 | Fill level shall be computed as (empty_mm − d)/(empty_mm − full_mm)·100 % with calibrated empty_mm and full_mm. | Der Füllstand muss als (empty_mm − d)/(empty_mm − full_mm)·100 % mit kalibrierten Werten berechnet werden. | Must | Test Engineer | Approved | Test | STK-3 | HW-4 SWC-1 SWC-2 SWC-3 TC-10 |
| SYS-9 | BLOCKAGE shall be sent when the level stays ≥ 70 % for 5 s; BLOCKAGE_CLEAR when it falls to ≤ 50 %. | BLOCKAGE muss gesendet werden, wenn der Füllstand 5 s lang ≥ 70 % bleibt; BLOCKAGE_CLEAR, wenn er auf ≤ 50 % fällt. | Must | Test Engineer | Approved | Test | STK-3 | SWC-4 TC-10 TC-11 TC-12 |
| SYS-10 | Each event shall be one line <mod>;<seq>;<event>;<value> over USB serial at 115200 baud. | Jedes Ereignis muss eine Zeile <mod>;<seq>;<event>;<value> über USB-Seriell mit 115200 Baud sein. | Must | Developer | Approved | Test | STK-4 | SWI-2 BLE-1 BLE-2 ML-1 TC-14 |
| SYS-11 | seq shall increase by 1 per line and wrap from 65535 to 0. | seq muss pro Zeile um 1 steigen und von 65535 auf 0 umbrechen. | Must | Developer | Approved | Test | STK-4 | SWI-2 TC-14 |
| SYS-12 | A HEARTBEAT line shall be sent every 10 s ± 1 s. | Alle 10 s ± 1 s muss eine HEARTBEAT-Zeile gesendet werden. | Must | Developer | Approved | Test | STK-4 STK-5 | SWI-3 TC-15 |
| SYS-13 | A sensor fault (3 failed reads: I2C NACK or 30 ms echo timeout) shall send SENSOR_FAULT within 1 s and suppress that module's normal events. | Ein Sensorfehler (3 fehlgeschlagene Lesungen: I2C-NACK oder 30 ms Echo-Timeout) muss innerhalb von 1 s SENSOR_FAULT senden und die normalen Ereignisse des Moduls unterdrücken. | Must | Team | Approved | Test | STK-5 | SWA-6 SWB-7 SWC-1 TC-06 TC-13 |
| SYS-14 | The device shall accept PING (→ PONG), STATUS and SIM <mod> <value> commands from the PC. | Das Gerät muss die Befehle PING (→ PONG), STATUS und SIM <mod> <value> vom PC annehmen. | Should | QA Engineer | Approved | Test | STK-6 | SWI-4 TC-16 |
| SYS-15 | The main loop period shall be ≤ 50 ms; no module may block longer than 30 ms. | Die Hauptschleife muss ≤ 50 ms dauern; kein Modul darf länger als 30 ms blockieren. | Must | Developer | Approved | Test | STK-5 | SWA-7 SWI-1 ARC-1 TC-17 |

## Hardware & interfaces / Hardware & Schnittstellen

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| HW-1 | MCU: ESP32-C3 SuperMini with MicroPython 1.29. | MCU: ESP32-C3 SuperMini mit MicroPython 1.29. | Must | Team | Approved | Inspection | STK-6 | TC-18 |
| HW-2 | I2C on SDA=GPIO5, SCL=GPIO6 at 100 kHz; VL53L0X at 0x29, APDS-9960 at 0x39. | I2C an SDA=GPIO5, SCL=GPIO6 mit 100 kHz; VL53L0X auf 0x29, APDS-9960 auf 0x39. | Must | Test Engineer | Approved | Inspection | SYS-1 SYS-4 | TC-18 |
| HW-3 | VL53L0X and APDS-9960 shall be powered from 3.3 V only. | VL53L0X und APDS-9960 dürfen nur mit 3,3 V versorgt werden. | Must | Test Engineer | Approved | Inspection | STK-5 | TC-18 |
| HW-4 | HC-SR04 runs at 5 V; TRIG=GPIO4, ECHO→GPIO7 through a 1 kΩ/2 kΩ divider (≤ 3.4 V). | HC-SR04 läuft mit 5 V; TRIG=GPIO4, ECHO→GPIO7 über einen Spannungsteiler 1 kΩ/2 kΩ (≤ 3,4 V). | Must | Test Engineer | Approved | Inspection | SYS-8 | TC-18 |
| HW-5 | HC-SR501 PIR: 5 V supply, OUT→GPIO3 (3.3 V logic). | HC-SR501 PIR: 5-V-Versorgung, OUT→GPIO3 (3,3-V-Logik). | Should | Test Engineer | Approved | Inspection | SYS-3 | TC-18 |
| HW-6 | LEDs on GPIO0 (blue), GPIO1 (yellow) and GPIO20 (red) with 220 Ω series resistors. | LEDs an GPIO0 (blau), GPIO1 (gelb) und GPIO20 (rot) mit 220-Ω-Vorwiderständen. | Could | Test Engineer | Approved | Inspection | SYS-7 | TC-18 |
| HW-7 | GPIO2, GPIO8 and GPIO9 (strapping pins) shall not be used for external circuits. | GPIO2, GPIO8 und GPIO9 (Strapping-Pins) dürfen nicht für externe Schaltungen verwendet werden. | Must | Test Engineer | Approved | Inspection | STK-5 | TC-18 |
| HW-8 | APDS-9960 INT→GPIO10 with internal pull-up, falling-edge IRQ. | APDS-9960 INT→GPIO10 mit internem Pull-up, IRQ auf fallende Flanke. | Should | Test Engineer | Approved | Inspection | SYS-5 | TC-18 |
| HW-9 | Bill of materials ≤ 35 € (cart: 33.96 € incl. shipping). | Stückliste ≤ 35 € (Warenkorb: 33,96 € inkl. Versand). | Should | Test Engineer | Verified | Inspection | STK-7 | TC-19 |

## Software A: usage.py / Software A: usage.py

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SWA-1 | usage.py shall read the ToF sensor every 50 ms. | usage.py muss den ToF-Sensor alle 50 ms lesen. | Must | Developer | Implemented | Test | SYS-1 | ML-1 TC-01 |
| SWA-2 | A median-of-5 filter shall be applied to the distance. | Auf den Abstand muss ein Median-Filter über 5 Werte angewendet werden. | Must | Developer | Implemented | Test | SYS-1 STK-5 | ARC-3 TC-20 TC-22 |
| SWA-3 | States IDLE → CANDIDATE → IN_USE → LEAVING → IDLE implement SYS-1/2. | Die Zustände IDLE → CANDIDATE → IN_USE → LEAVING → IDLE setzen SYS-1/2 um. | Must | Developer | Implemented | Test | SYS-1 SYS-2 | ARC-3 ML-2 TC-01 TC-03 TC-22 |
| SWA-4 | An out-of-range reading (≥ 8190 mm) shall be treated as far. | Ein Messwert außerhalb des Bereichs (≥ 8190 mm) muss als „weit“ gelten. | Must | Developer | Implemented | Test | SYS-2 | TC-20 |
| SWA-5 | PIR activity shall be time-stamped and checked as required by SYS-3. | PIR-Aktivität muss mit Zeitstempel versehen und gemäß SYS-3 geprüft werden. | Should | Developer | Implemented | Test | SYS-3 | TC-05 |
| SWA-6 | 3 consecutive I2C errors → state FAULT and SENSOR_FAULT A. | 3 aufeinanderfolgende I2C-Fehler → Zustand FAULT und SENSOR_FAULT A. | Must | Developer | Implemented | Test | SYS-13 | TC-06 |
| SWA-7 | poll(now_ms) shall return a list of events and never call sleep(). | poll(now_ms) muss eine Liste von Ereignissen liefern und darf nie sleep() aufrufen. | Must | Developer | Implemented | Inspection | SYS-15 | TC-17 |

## Software B: temp_ui.py / Software B: temp_ui.py

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SWB-1 | Gestures are read after an INT falling edge (the IRQ only sets a flag, poll() reads). | Gesten werden nach einer fallenden INT-Flanke gelesen (der IRQ setzt nur ein Flag, poll() liest). | Should | QA Engineer | Implemented | Test | SYS-5 | TC-07 |
| SWB-2 | Level enum COLD=0, WARM=1, HOT=2; default WARM at boot. | Stufen COLD=0, WARM=1, HOT=2; nach dem Start WARM. | Should | QA Engineer | Implemented | Test | SYS-4 | TC-07 |
| SWB-3 | A pending state with 10 s timeout implements SYS-4/5/6. | Ein vorläufiger Zustand mit 10 s Timeout setzt SYS-4/5/6 um. | Should | QA Engineer | Implemented | Test | SYS-4 SYS-5 SYS-6 | TC-07 TC-08 |
| SWB-4 | LED driver: confirmed = steady, pending = 2 Hz blink. | LED-Treiber: bestätigt = Dauerlicht, vorläufig = Blinken mit 2 Hz. | Could | QA Engineer | Implemented | Demo | SYS-7 | TC-09 |
| SWB-5 | TEMP_SET is sent only on confirm; value = level name. | TEMP_SET wird nur bei Bestätigung gesendet; Wert = Name der Stufe. | Should | QA Engineer | Implemented | Test | SYS-5 | TC-07 |
| SWB-6 | NEAR/FAR gestures shall be ignored. | NEAR/FAR-Gesten müssen ignoriert werden. | Could | QA Engineer | Implemented | Test | SYS-4 | TC-20 |
| SWB-7 | 3 failed gesture reads → SENSOR_FAULT B. | 3 fehlgeschlagene Gestenlesungen → SENSOR_FAULT B. | Must | QA Engineer | Implemented | Test | SYS-13 | TC-20 |

## Software C: drain.py / Software C: drain.py

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SWC-1 | Ultrasonic measurement every 200 ms; echo timeout 30 ms via time_pulse_us. | Ultraschallmessung alle 200 ms; Echo-Timeout 30 ms über time_pulse_us. | Must | Test Engineer | Implemented | Test | SYS-8 SYS-13 | TC-13 |
| SWC-2 | distance_mm = t_us · 0.343 / 2. | distance_mm = t_us · 0,343 / 2. | Must | Test Engineer | Implemented | Test | SYS-8 | ARC-2 TC-20 TC-21 |
| SWC-3 | EMPTY_MM and FULL_MM are kept in config.py. | EMPTY_MM und FULL_MM stehen in config.py. | Should | Test Engineer | Implemented | Inspection | SYS-8 | TC-20 |
| SWC-4 | OK → RISING → BLOCKED with 5 s debounce and 70/50 % hysteresis. | OK → RISING → BLOCKED mit 5 s Entprellung und 70/50 % Hysterese. | Must | Test Engineer | Implemented | Test | SYS-9 | ARC-2 TC-11 TC-21 |

## Software integration / Software-Integration

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SWI-1 | main.py calls poll() of A, B, C in a cooperative 50 ms loop (app.py). | main.py ruft poll() von A, B, C in einer kooperativen 50-ms-Schleife auf (app.py). | Must | Developer | Implemented | Test | SYS-15 | TC-17 |
| SWI-2 | Event encoder with one global seq counter (proto.py). | Ereignis-Encoder mit einem globalen seq-Zähler (proto.py). | Must | Developer | Implemented | Test | SYS-10 SYS-11 | TC-14 |
| SWI-3 | Heartbeat scheduler (10 s). | Heartbeat-Scheduler (10 s). | Must | Developer | Implemented | Test | SYS-12 | TC-15 |
| SWI-4 | Non-blocking command parser (select.poll on stdin): PING, STATUS, SIM. | Nicht blockierender Befehlsparser (select.poll auf stdin): PING, STATUS, SIM. | Should | Developer | Implemented | Test | SYS-14 | SEC-2 SEC-3 TC-16 |
| SWI-5 | FakeSensor classes let all modules run under CPython/pytest without hardware. | FakeSensor-Klassen lassen alle Module ohne Hardware unter CPython/pytest laufen. | Must | QA Engineer | Implemented | Inspection | STK-6 | ARC-4 TC-20 |

## Architecture, languages, toolchain / Architektur, Sprachen, Toolchain

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| ARC-1 | The deliverable firmware runs on MicroPython 1.29; every module keeps the non-blocking poll(now) interface. | Die ausgelieferte Firmware läuft auf MicroPython 1.29; jedes Modul behält die nicht blockierende Schnittstelle poll(now). | Must | Developer | Review | Test | SYS-15 | TC-20 TC-23 |
| ARC-2 | The drain logic (distance formula, level %, OK/RISING/BLOCKED) shall also exist as a portable C99 library core/c/drain_core.{h,c}: no dynamic memory, no hardware access, stdint types, builds with gcc -std=c99 -Wall -Wextra -Werror. | Die Abflusslogik (Formel, Füllstand %, OK/RISING/BLOCKED) muss zusätzlich als portable C99-Bibliothek core/c/drain_core.{h,c} vorliegen: kein dynamischer Speicher, kein Hardwarezugriff, stdint-Typen, baut mit gcc -std=c99 -Wall -Wextra -Werror. | Should | Developer | Review | Test | SWC-2 SWC-4 | ARC-4 ARC-6 ML-3 TC-21 |
| ARC-3 | The usage state machine (median of 5, IDLE/CANDIDATE/IN_USE/LEAVING) shall also exist as C++17 header core/cpp/usage_core.hpp: no heap, no exceptions, no RTTI, constexpr thresholds, enum class states. | Der Nutzungsautomat (Median aus 5, IDLE/CANDIDATE/IN_USE/LEAVING) muss zusätzlich als C++17-Header core/cpp/usage_core.hpp vorliegen: kein Heap, keine Exceptions, kein RTTI, constexpr-Schwellen, enum-class-Zustände. | Should | Developer | Review | Test | SWA-2 SWA-3 | ARC-4 TC-22 |
| ARC-4 | Python, C and C++ implementations shall be fed the same JSON test vectors (tests/vectors/*.json) and shall produce identical event sequences (back-to-back test). | Python-, C- und C++-Implementierung erhalten dieselben JSON-Testvektoren (tests/vectors/*.json) und müssen identische Ereignisfolgen liefern (Back-to-Back-Test). | Should | QA Engineer | Review | Test | ARC-2 ARC-3 SWI-5 | TC-23 |
| ARC-5 | Only free, open-source tools and libraries shall be used: MicroPython, GCC, CMake, Unity, GoogleTest, pytest, GitHub CLI. | Es dürfen nur kostenlose Open-Source-Werkzeuge und -Bibliotheken verwendet werden: MicroPython, GCC, CMake, Unity, GoogleTest, pytest, GitHub CLI. | Must | Team | Approved | Inspection |  | TC-24 |
| ARC-6 | drain_core shall be compiled as a native .mpy module (architecture rv32imc) and loaded by drain.py on the ESP32-C3 without rebuilding the firmware. | drain_core muss als natives .mpy-Modul (Architektur rv32imc) gebaut und von drain.py auf dem ESP32-C3 geladen werden, ohne die Firmware neu zu bauen. | Could | Test Engineer | Draft | Test | ARC-2 | TC-25 |

## Connectivity: Bluetooth LE / Konnektivität: Bluetooth LE

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| BLE-1 | The board shall offer a CleanSense GATT service (128-bit UUID) with an events characteristic (notify, same line format as USB), a command characteristic (write) and a firmware version characteristic (read). | Das Board muss einen CleanSense-GATT-Dienst (128-Bit-UUID) anbieten: Ereignis-Charakteristik (Notify, gleiches Zeilenformat wie USB), Befehls-Charakteristik (Write) und Firmware-Version (Read). | Should | Developer | Review | Test | SYS-10 | BLE-2 BLE-3 TC-26 |
| BLE-2 | Every event shall be notified over BLE within 500 ms of the USB line; USB output keeps working at the same time. | Jedes Ereignis muss innerhalb von 500 ms nach der USB-Zeile per BLE gemeldet werden; die USB-Ausgabe läuft parallel weiter. | Should | Developer | Review | Test | BLE-1 SYS-10 | TC-26 |
| BLE-3 | After a disconnect the board shall advertise again within 2 s; the 50 ms loop shall not be blocked by BLE. | Nach einer Trennung muss das Board innerhalb von 2 s wieder advertisen; die 50-ms-Schleife darf durch BLE nicht blockiert werden. | Should | Developer | Review | Test | BLE-1 | TC-27 |

## Security (Cyber Resilience Act) / Security (Cyber Resilience Act)

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| SEC-1 | No default passwords or keys in code or repository. The per-device key lives in secrets.py, which is listed in .gitignore and created at first setup. | Keine Standardpasswörter oder Schlüssel in Code oder Repository. Der gerätespezifische Schlüssel liegt in secrets.py, steht in .gitignore und wird bei der Ersteinrichtung erzeugt. | Must | Developer | Review | Inspection |  | SEC-2 TC-30 |
| SEC-2 | Commands over BLE shall carry a counter and an HMAC-SHA256 tag (first 8 bytes) made with the device key; a wrong tag or an old counter gives ERR;AUTH and no action. | Befehle über BLE müssen einen Zähler und ein HMAC-SHA256-Tag (erste 8 Byte) mit dem Geräteschlüssel tragen; falsches Tag oder alter Zähler ergibt ERR;AUTH ohne Aktion. | Should | Developer | Review | Test | SEC-1 SWI-4 | TC-28 |
| SEC-3 | Every received command shall be validated (≤ 64 bytes, known keyword, valid arguments); invalid input gives ERR;<reason> and never crashes or blocks the loop. | Jeder empfangene Befehl muss geprüft werden (≤ 64 Byte, bekanntes Schlüsselwort, gültige Argumente); ungültige Eingaben ergeben ERR;<Grund> und führen nie zu Absturz oder blockierter Schleife. | Must | Developer | Review | Test | SWI-4 | TC-29 |
| SEC-4 | CI shall generate an SBOM (CycloneDX) and run a secret scan on every push; SECURITY.md describes how to report a vulnerability; STATUS and BLE report the firmware version. | Die CI muss bei jedem Push eine SBOM (CycloneDX) erzeugen und einen Secret-Scan ausführen; SECURITY.md beschreibt die Meldung von Schwachstellen; STATUS und BLE melden die Firmware-Version. | Should | QA Engineer | Review | Inspection |  | TC-30 |

## Edge machine learning / Edge Machine Learning

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| ML-1 | A recorder mode (command REC ON/OFF) shall stream raw features over USB: time, distance, PIR, and per visit dwell time, minimum distance and PIR count; tools/record.py saves them as CSV. | Ein Aufzeichnungsmodus (Befehl REC ON/OFF) muss Rohdaten per USB senden: Zeit, Abstand, PIR sowie je Besuch Verweildauer, minimaler Abstand und PIR-Anzahl; tools/record.py speichert sie als CSV. | Should | Developer | Review | Test | SWA-1 SYS-10 | ML-2 TC-31 |
| ML-2 | A decision tree (depth ≤ 4, scikit-learn) shall classify each visit as USE, PASS_BY or CLEANING with ≥ 90 % accuracy on a held-out test set of ≥ 60 labelled visits. | Ein Entscheidungsbaum (Tiefe ≤ 4, scikit-learn) muss jeden Besuch als USE, PASS_BY oder CLEANING klassifizieren, mit ≥ 90 % Genauigkeit auf einem zurückgehaltenen Testset von ≥ 60 gelabelten Besuchen. | Should | Developer | Review | Test | ML-1 SWA-3 | ML-3 TC-31 |
| ML-3 | The trained tree shall be exported to C (emlearn) and to MicroPython; both give identical classes on the test set, and inference on the board takes < 5 ms. | Der trainierte Baum muss nach C (emlearn) und MicroPython exportiert werden; beide liefern auf dem Testset identische Klassen, die Inferenz auf dem Board dauert < 5 ms. | Should | Developer | Review | Test | ML-2 ARC-2 | TC-32 TC-33 |

## Test cases / Testfälle

| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |
|---|---|---|---|---|---|---|---|---|
| TC-01 | Motion, hand at 300 mm for 1.5 s → exactly one USE_START. | Bewegung, Hand 1,5 s bei 300 mm → genau ein USE_START. | Must | QA Engineer | Approved | Test | SYS-1 SWA-3 SWA-1 | — |
| TC-02 | Hand at 300 mm for 0.8 s → no USE_START (boundary value below 1.0 s). | Hand 0,8 s bei 300 mm → kein USE_START (Grenzwert unter 1,0 s). | Must | QA Engineer | Approved | Test | SYS-1 | — |
| TC-03 | In use, distance 500 mm for 3 s → stays IN_USE, no USE_END. | In Nutzung, 3 s bei 500 mm → bleibt IN_USE, kein USE_END. | Must | QA Engineer | Approved | Test | SYS-2 SWA-3 | — |
| TC-04 | In use, distance 900 mm for 2.5 s → USE_END. | In Nutzung, 2,5 s bei 900 mm → USE_END. | Must | QA Engineer | Approved | Test | SYS-2 | — |
| TC-05 | Static object at 300 mm, no PIR motion, 3 s → no USE_START. | Statisches Objekt bei 300 mm, keine PIR-Bewegung, 3 s → kein USE_START. | Should | QA Engineer | Approved | Test | SYS-3 SWA-5 | — |
| TC-06 | ToF disconnected → SENSOR_FAULT A within 1 s, no USE_START. | ToF abgezogen → SENSOR_FAULT A innerhalb 1 s, kein USE_START. | Must | Test Engineer | Approved | Test | SYS-13 SWA-6 | — |
| TC-07 | From WARM: RIGHT, RIGHT, UP → TEMP_SET;HOT (saturates). | Ab WARM: RECHTS, RECHTS, HOCH → TEMP_SET;HOT (begrenzt). | Should | QA Engineer | Approved | Test | SYS-4 SYS-5 SWB-3 SWB-1 SWB-2 SWB-5 | — |
| TC-08 | LEFT, then wait 11 s → no TEMP_SET, level stays WARM. | LINKS, dann 11 s warten → kein TEMP_SET, Stufe bleibt WARM. | Should | QA Engineer | Approved | Test | SYS-6 SWB-3 | — |
| TC-09 | Pending LED blinks at 2 Hz (slow-motion phone video). | Vorläufige LED blinkt mit 2 Hz (Zeitlupenvideo mit dem Handy). | Could | Test Engineer | Approved | Demo | SYS-7 SWB-4 | — |
| TC-10 | Level 75 % held 6 s → BLOCKAGE. | Füllstand 75 % für 6 s → BLOCKAGE. | Must | Test Engineer | Approved | Test | SYS-8 SYS-9 | — |
| TC-11 | Level 75 % for 3 s, then 40 % → no BLOCKAGE (debounce). | Füllstand 3 s bei 75 %, dann 40 % → kein BLOCKAGE (Entprellung). | Must | Test Engineer | Approved | Test | SYS-9 SWC-4 | — |
| TC-12 | After BLOCKAGE: 60 % → still blocked; 45 % → BLOCKAGE_CLEAR. | Nach BLOCKAGE: 60 % → weiter blockiert; 45 % → BLOCKAGE_CLEAR. | Must | Test Engineer | Approved | Test | SYS-9 | — |
| TC-13 | ECHO disconnected → SENSOR_FAULT C within 1 s. | ECHO abgezogen → SENSOR_FAULT C innerhalb 1 s. | Must | Test Engineer | Approved | Test | SYS-13 SWC-1 | — |
| TC-14 | 60 s with activity: every line matches the format and seq has no gaps. | 60 s mit Aktivität: jede Zeile passt zum Format, seq ohne Lücken. | Must | QA Engineer | Approved | Test | SYS-10 SYS-11 SWI-2 | — |
| TC-15 | 60 s idle: HEARTBEAT interval 10 s ± 1 s. | 60 s Leerlauf: HEARTBEAT-Abstand 10 s ± 1 s. | Must | QA Engineer | Approved | Test | SYS-12 SWI-3 | — |
| TC-16 | PING → PONG; SIM C 80 for 6 s → BLOCKAGE; STATUS; unknown command → ERR. | PING → PONG; SIM C 80 für 6 s → BLOCKAGE; STATUS; unbekannter Befehl → ERR. | Should | QA Engineer | Approved | Test | SYS-14 SWI-4 | — |
| TC-17 | Log the loop time on the real board for 5 min: max ≤ 50 ms. | Schleifenzeit 5 min auf dem echten Board loggen: max ≤ 50 ms. | Must | Test Engineer | Approved | Test | SYS-15 SWI-1 SWA-7 | — |
| TC-18 | Inspect wiring against the pin table; measure GPIO7 ≤ 3.4 V. | Verdrahtung mit der Pintabelle prüfen; an GPIO7 ≤ 3,4 V messen. | Must | Test Engineer | Approved | Inspection | HW-2 HW-3 HW-4 HW-5 HW-6 HW-7 HW-8 HW-1 | — |
| TC-19 | Check the order total ≤ 35 €. | Bestellsumme ≤ 35 € prüfen. | Should | Test Engineer | Verified | Inspection | HW-9 | — |
| TC-20 | pytest unit tests with FakeSensor for filter, range, gestures, formula and faults. | pytest-Unit-Tests mit FakeSensor für Filter, Messbereich, Gesten, Formel und Fehler. | Must | QA Engineer | Approved | Test | SWA-2 SWA-4 SWB-6 SWB-7 SWC-2 SWI-5 SWC-3 ARC-1 | — |
| TC-21 | Unity unit tests for drain_core on the PC (gcc, CMake) in CI: formula, level clamp 0–100 %, 5 s debounce, 70/50 % hysteresis, uint32 tick wrap. | Unity-Unit-Tests für drain_core am PC (gcc, CMake) in der CI: Formel, Begrenzung 0–100 %, 5 s Entprellung, 70/50 %-Hysterese, uint32-Tick-Überlauf. | Should | Test Engineer | Review | Test | ARC-2 SWC-2 SWC-4 | — |
| TC-22 | GoogleTest unit tests for usage_core on the PC in CI: median, thresholds 400/600 mm, 1 s / 2 s timing, out-of-range 8190. | GoogleTest-Unit-Tests für usage_core am PC in der CI: Median, Schwellen 400/600 mm, Zeiten 1 s / 2 s, Messbereich 8190. | Should | Developer | Review | Test | ARC-3 SWA-2 SWA-3 | — |
| TC-23 | Back-to-back: each vector file runs through the Python module, the C library and the C++ header; event lists must match exactly. | Back-to-Back: jede Vektordatei läuft durch Python-Modul, C-Bibliothek und C++-Header; die Ereignislisten müssen exakt übereinstimmen. | Should | QA Engineer | Review | Test | ARC-4 ARC-1 | — |
| TC-24 | Inspection: every tool and library in README, CI and requirements-dev.txt has an OSI-approved licence. | Inspektion: jedes Werkzeug und jede Bibliothek in README, CI und requirements-dev.txt hat eine OSI-anerkannte Lizenz. | Must | QA Engineer | Approved | Inspection | ARC-5 | — |
| TC-25 | HIL: drain.py with the native drain_core.mpy and with the pure Python logic gives the same events for empty, rising and blocked bottle. | HIL: drain.py mit nativem drain_core.mpy und mit reiner Python-Logik liefert dieselben Ereignisse für leere, steigende und verstopfte Flasche. | Could | Test Engineer | Draft | Test | ARC-6 | — |
| TC-26 | HIL with a bleak (MIT) client on the PC: service and characteristics found, firmware version readable, 20 events arrive with ≤ 500 ms delay and the same content as USB. | HIL mit bleak-Client (MIT) am PC: Dienst und Charakteristiken gefunden, Firmware-Version lesbar, 20 Ereignisse kommen mit ≤ 500 ms Verzögerung und gleichem Inhalt wie über USB. | Should | Test Engineer | Review | Test | BLE-1 BLE-2 | — |
| TC-27 | Disconnect 10 times: advertising restarts within 2 s each time, loop time stays < 50 ms (TC-17 method). | 10-mal trennen: Advertising startet jedes Mal innerhalb von 2 s neu, Schleifenzeit bleibt < 50 ms (Methode TC-17). | Should | Test Engineer | Review | Test | BLE-3 | — |
| TC-28 | Negative tests: wrong tag, missing tag, replayed counter, wrong key → ERR;AUTH and no state change; valid command → OK. | Negativtests: falsches Tag, fehlendes Tag, wiederholter Zähler, falscher Schlüssel → ERR;AUTH ohne Zustandsänderung; gültiger Befehl → OK. | Should | Test Engineer | Review | Test | SEC-2 | — |
| TC-29 | Fuzz test: 1000 random and boundary frames (0, 64, 65, 1000 bytes, non-UTF-8) via USB and BLE; no crash, no reboot, HEARTBEAT continues. | Fuzz-Test: 1000 zufällige und Grenzwert-Frames (0, 64, 65, 1000 Byte, kein UTF-8) über USB und BLE; kein Absturz, kein Neustart, HEARTBEAT läuft weiter. | Must | QA Engineer | Review | Test | SEC-3 | — |
| TC-30 | CI inspection: gitleaks finds no secret, SBOM artifact exists, SECURITY.md present, STATUS shows the version. | CI-Inspektion: gitleaks findet kein Geheimnis, SBOM-Artefakt vorhanden, SECURITY.md vorhanden, STATUS zeigt die Version. | Must | QA Engineer | Review | Inspection | SEC-1 SEC-4 | — |
| TC-31 | Recorded and labelled dataset (≥ 200 visits, 3 classes, by 3 people); accuracy and confusion matrix on the held-out 30 % are reported in CI. | Aufgezeichneter, gelabelter Datensatz (≥ 200 Besuche, 3 Klassen, von 3 Personen); Genauigkeit und Konfusionsmatrix auf den zurückgehaltenen 30 % werden in der CI berichtet. | Should | Test Engineer | Review | Test | ML-1 ML-2 | — |
| TC-32 | Back-to-back: C model and MicroPython model give the same class for every test-set row. | Back-to-Back: C-Modell und MicroPython-Modell liefern für jede Testset-Zeile dieselbe Klasse. | Should | QA Engineer | Review | Test | ML-3 | — |
| TC-33 | HIL: 100 inferences on the board, maximum time < 5 ms, measured with ticks_us. | HIL: 100 Inferenzen auf dem Board, maximale Zeit < 5 ms, gemessen mit ticks_us. | Should | QA Engineer | Review | Test | ML-3 | — |

## Coverage gaps / Abdeckungslücken

None / Keine
