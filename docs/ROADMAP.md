# Roadmap 2027 and work packages / Roadmap 2027 und Arbeitspakete

Plan as of 16.12.2026. Build phase S1–S4 (17 Dec – 17 Jan), test phase S5–S6 (18–31 Jan), demo S7 (1–5 Feb 2027).

---

## English

### 1. Which 2027 topics, and why

CleanSense adds three topics that employers will ask for in 2027. All three fit the hardware we already have.

| Topic | Why it matters in 2027 | What CleanSense does | Req. |
|---|---|---|---|
| **Bluetooth LE** | Many connected sanitary products talk BLE. The ESP32-C3 has BLE 5 on board. | GATT service: events as notifications, commands, firmware version | BLE-1…3 |
| **Security by design (EU Cyber Resilience Act)** | Products with digital elements: reporting obligations since 11.09.2026, full application on **11.12.2027** ([EU Commission](https://digital-strategy.ec.europa.eu/en/factpages/cyber-resilience-act-implementation)). | No default secrets, authenticated BLE commands, input validation, fuzzing, SBOM, SECURITY.md | SEC-1…4 |
| **Edge AI / TinyML** | AI on the device is the top theme in embedded ([Design News, Oct 2026](https://www.designnews.com/embedded-systems/five-embedded-systems-trends-engineers-must-watch-ai-zephyr-rust-and-physical-robotics)). | Decision tree on the board: USE / PASS_BY / CLEANING from real recorded data, exported to C (emlearn, MIT) and MicroPython | ML-1…3 |
| **Embedded C and C++** | 77.6 % (C++) and 76.2 % (C) of German embedded job ads ([jobtensor](https://jobtensor.com/stats/Embedded-Softwareentwickler?lang=en)) | `drain_core` in C99, `usage_core` in C++17, back-to-back with Python | ARC-2…4 |

**Considered, not now.**

* **Matter/Thread:** the ESP32-C3 has no 802.15.4 radio for Thread. Matter over Wi-Fi needs the large ESP-IDF C++ SDK, which is too much for one month.
* **Rust:** growing, but nobody in the team knows it yet.
* **Zephyr RTOS:** growing fast, but it would mean replacing MicroPython.

All three are good follow-up projects after February.

**How each sensor serves the topics**

* **VL53L0X + PIR:** visit features (dwell time, minimum distance, PIR count). These are the input data for the ML classifier.
* **APDS-9960:** touchless user interface. Gestures are also a typical edge-AI input.
* **HC-SR04:** level time series for the blockage alarm, a simple form of predictive maintenance.
* **All events go over USB and BLE.**

### 2. Calendar

| Sprint | Dates | Developer | Test Engineer (Mustafa) | QA Engineer (Ömer) |
|---|---|---|---|---|
| S1 | 17–23 Dec | K2, K4 sensor bring-up · K20 data recorder | not available: no project work | K21 CI: SBOM, secret scan, C/C++ jobs |
| S2 | 28 Dec – 3 Jan | K22 BLE GATT service | K23 BLE test client (bleak) + HIL scripts for S1 | K3 APDS-9960 bring-up + I2C trace |
| S3 | 4–10 Jan | K24 security · K16 C core · K17 C++ core | K25 Unity tests + auth negative tests | K18 back-to-back + GoogleTest |
| S4 | 11–17 Jan | K26 ML classifier | K27 dataset + accuracy test | K28 fuzz test, ML back-to-back, timing |
| S5 | 18–24 Jan | K30 bug fixing | K13 fault injection · K14 loop time | K29 improve module B |
| S6 | 25–31 Jan | fixes | K31 system tests, CRA checklist, test report · K19 (Could) | review, regression |
| S7 | 1–5 Feb | demo | demo | demo |

**Hardware:** there is one kit. During S1–S4 it stays with the developer, who writes the most hardware code. Saturday HIL meetings bring all three together with the board. Everyone else works with FakeSensors (SIL).

**Test first:** Mustafa writes the test scripts for sprint *n + 1* while the developer codes sprint *n*. Every pull request then meets a ready test.

### 3. Work package: Developer, one month (S1–S4)

Goal: by 17 January everything runs on the real board. There are 9 cards, about 8–10 hours per week; the Christmas days 24–27 Dec are free.

1. **S1 Bring-up.** `hw.py` for VL53L0X, PIR and HC-SR04 on the board. Measure GPIO7 ≤ 3.4 V first (TC-18). Add the `REC ON/OFF` recorder and `tools/record.py` to save CSV (ML-1). Done when: every sensor shows plausible values in `host.py`, and a 10-minute CSV exists.
2. **S2 Bluetooth LE.** GATT service with `aioble`: events as notify, commands as write, firmware version as read (BLE-1…3). Done when: TC-26 and TC-27 pass with Mustafa's bleak client.
3. **S3 Security + C/C++.** Per-device key in `secrets.py` (never in git), HMAC + counter on BLE commands, input validation (SEC-1…3). `core/c/drain_core` in C99 and `core/cpp/usage_core.hpp` in C++17 (ARC-2, ARC-3). Done when: TC-21, TC-22 and TC-28 are green in CI.
4. **S4 Edge ML.** Train a decision tree (depth ≤ 4) on the labelled CSV and export it to C (emlearn) and to MicroPython. Classify every visit on the board (ML-2, ML-3). Done when: accuracy ≥ 90 % (TC-31), identical classes (TC-32), < 5 ms on the board (TC-33).

### 4. Work package: Test Engineer (Mustafa, from S2)

* **S2:**
    * BLE test client with `bleak` (MIT): discovery, notify latency, reconnect.
    * Turn the S1 checks into scripted HIL tests (`pytest` + `pyserial`).
* **S3:**
    * Unity tests for `drain_core`. Write them first, from SWC-2/SWC-4.
    * Negative tests for authentication (TC-28).
* **S4:** record and label at least 200 visits with the team (3 people × 3 classes). Write the accuracy test (TC-31).
* **S5–S6:**
    * fault injection and loop time
    * system test campaign
    * CRA checklist
    * test report following ISO/IEC/IEEE 29119-3
* **Skills you show afterwards:** HIL automation, BLE testing, security testing, ML validation (confusion matrix, data split).

### 5. Work package and learning path: QA Engineer (Ömer)

Ömer already knows software QA well. The path adds what makes a QA engineer an *embedded* QA engineer: hardware, buses, radio and target-side tests.

| Sprint | Task | Learning goal | Free resource |
|---|---|---|---|
| S1 | K21 CI: SBOM (cyclonedx-py), secret scan (gitleaks), C/C++ build jobs (CMake) | How C/C++ projects are built and tested in CI | CMake tutorial, GitHub Actions docs |
| S2 | K3 APDS-9960 on the board, I2C traced with a logic analyzer | Read I2C at bit level: start, address, ACK/NACK, repeated start | sigrok PulseView (GPL-3.0); a 24 MHz 8-channel analyzer costs about 10 € |
| S3 | K18 back-to-back runner, GoogleTest for `usage_core` | Unit testing in C++, test doubles, coverage with gcov/lcov | GoogleTest Primer, Unity docs (ThrowTheSwitch) |
| S4 | K28 fuzz test over USB and BLE, ML back-to-back, timing on the target | Robustness testing, measuring timing on the target (`ticks_us`) | MicroPython docs: `time`, `bluetooth` |
| S5 | K29 improve module B from test findings | Change embedded code safely: tests first, then the fix | own repo, code review with the developer |
| S6 | regression and review | Write a regression strategy for firmware | ISTQB Foundation syllabus (free PDF) |

Result for Ömer's CV: "CI for MicroPython, C and C++ with SBOM, I2C debugging with a logic analyzer, BLE and fuzz testing on target hardware."

---

## Deutsch

### 1. Themen 2027 und warum

CleanSense ergänzt drei Themen, nach denen Arbeitgeber 2027 fragen werden. Alle passen zur vorhandenen Hardware:

* **Bluetooth LE** (BLE-1…3): GATT-Dienst mit Ereignissen, Befehlen und Firmware-Version. Vernetzte Sanitärprodukte sprechen BLE.
* **Security by Design** (SEC-1…4): Der EU Cyber Resilience Act gilt vollständig ab **11.12.2027**. Umsetzung: keine Standardgeheimnisse, authentifizierte BLE-Befehle, Eingabeprüfung, Fuzzing, SBOM, SECURITY.md.
* **Edge AI** (ML-1…3): Ein Entscheidungsbaum klassifiziert Besuche als USE, PASS_BY oder CLEANING aus echten Daten. Export nach C (emlearn) und MicroPython.
* **Embedded C und C++** (ARC-2…4): `drain_core` in C99 und `usage_core` in C++17, Back-to-Back-Test gegen Python.

**Nicht jetzt:**

* Matter/Thread: Der ESP32-C3 hat kein 802.15.4.
* Rust: noch kein Know-how im Team.
* Zephyr: würde MicroPython ersetzen.

Gute Folgeprojekte ab Februar.

### 2. Kalender

* **S1–S4 (17.12.–17.01.):** Bauphase.
* **S5–S6 (18.–31.01.):** Testphase.
* **S7 (01.–05.02.):** Demo.

Mustafa ist in S1 nicht verfügbar und schreibt ab S2 die Testskripte, jeweils eine Woche vor dem Code (Test First). Das Kit bleibt in S1–S4 beim Entwickler. Samstags gibt es ein gemeinsames HIL-Treffen. Die Tabelle im englischen Teil zeigt alle Karten pro Person.

### 3. Arbeitspaket Entwickler (ein Monat)

| Sprint | Inhalt |
|---|---|
| S1 | Sensoren am Board, Datenrekorder |
| S2 | Bluetooth LE |
| S3 | Security, C- und C++-Kern |
| S4 | ML-Klassifikator |

Jede Woche endet mit grünen Tests aus Mustafas Skripten.

### 4. Arbeitspaket Testingenieur (Mustafa)

| Sprint | Inhalt |
|---|---|
| S2 | BLE-Testclient (bleak), HIL-Skripte |
| S3 | Unity-Tests, Auth-Negativtests |
| S4 | Datensatz und Genauigkeitstest |
| S5–S6 | Fehlerinjektion, Systemtests, CRA-Checkliste, Testbericht nach ISO/IEC/IEEE 29119-3 |

### 5. Arbeitspaket und Lernpfad QA-Ingenieur (Ömer)

| Sprint | Inhalt |
|---|---|
| S1 | CI mit SBOM, Secret-Scan, C/C++ |
| S2 | APDS-9960 und I2C-Mitschnitt mit Logikanalysator (PulseView) |
| S3 | Back-to-Back, GoogleTest, Coverage |
| S4 | Fuzzing über USB/BLE, Zeitmessung am Target |
| S5 | Modul B testgetrieben verbessern |
| S6 | Regressionsstrategie |

Ergebnis: Ömer wird vom Software-QA zum Embedded-QA mit Hardware-, Bus- und Funkerfahrung.
