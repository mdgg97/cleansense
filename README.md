# CleanSense

[![CI](https://github.com/mdgg97/cleansense/actions/workflows/ci.yml/badge.svg)](https://github.com/mdgg97/cleansense/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![MicroPython](https://img.shields.io/badge/MicroPython-1.29-2b2728)
![ESP32-C3](https://img.shields.io/badge/board-ESP32--C3%20SuperMini-e7352c)
[![ALM](https://img.shields.io/badge/ALM-live-1240e0)](https://mdgg97.github.io/cleansense/)

**A touchless, connected and predictive washroom sensor, built by a three-person team with a full engineering lifecycle.**

**English** · [Deutsch](#deutsch)

**[Live ALM tool](https://mdgg97.github.io/cleansense/)** · [Sprint board (issues)](https://github.com/mdgg97/cleansense/issues) · [Milestones S1–S7](https://github.com/mdgg97/cleansense/milestones) · [Requirements](docs/REQUIREMENTS.md) · [Roadmap](docs/ROADMAP.md)

---

## Why CleanSense

Public washrooms have three recurring problems. People touch taps and buttons, nobody knows how often a toilet is really used, and blocked drains are noticed only when the water overflows. From 11 Dec 2027 the EU Cyber Resilience Act also requires security by design for every connected product.

CleanSense answers all three with one small module on an **ESP32-C3 SuperMini**:

| Function | What it does | Sensor / technology | Priority |
|---|---|---|---|
| **Usage detection** | detects entering, using and leaving; `USE_START` / `USE_END` | VL53L0X time-of-flight + HC-SR501 PIR, median filter, hysteresis | Must |
| **Temperature by gesture** | swipe picks COLD / WARM / HOT, swipe up confirms, LEDs show the state | APDS-9960 + 3 LEDs | Must |
| **Drain blockage alarm** | warns while the level is still rising; 70 / 50 % hysteresis, 5 s debounce | HC-SR04 ultrasonic | Must |
| **Bluetooth LE** | events to a smartphone, commands back | GATT service (`aioble`) | Should |
| **Security by design** | no default secrets, HMAC-signed commands, input validation, SBOM | CRA-oriented, fuzz tested | Must / Should |
| **Edge ML** | tells *use*, *pass-by* and *cleaning* apart on the device | decision tree exported to C and MicroPython | Should |

## Architecture

```mermaid
flowchart LR
  subgraph Sensors
    TOF[VL53L0X ToF<br/>I2C]
    PIR[HC-SR501 PIR<br/>GPIO3]
    GES[APDS-9960<br/>I2C + INT]
    US[HC-SR04<br/>TRIG / ECHO]
  end
  subgraph ESP32-C3 SuperMini
    A[A · usage.py]
    B[B · temp_ui.py]
    C[C · drain.py]
    APP((app.py<br/>50 ms loop))
  end
  TOF --> A
  PIR --> A
  GES --> B
  US --> C
  A --> APP
  B --> APP
  C --> APP
  APP -- USB serial --> PC[PC<br/>host.py · pytest · HIL]
  APP -- Bluetooth LE --> PHONE[Smartphone<br/>signed commands]
```

Each module reads its sensor, filters, decides with a state machine and reports one line per event. A cooperative 50 ms loop runs all modules without any of them blocking the others. Wiring: [docs/wiring.svg](docs/wiring.svg) and [docs/HARDWARE.md](docs/HARDWARE.md).

### Event protocol

One line per event over USB serial (and Bluetooth LE from sprint S2): `<module>;<seq>;<event>;<value>`

| Event | Value | Example |
|---|---|---|
| `USE_START` | distance in mm | `A;101;USE_START;350` |
| `USE_END` | duration in s | `A;103;USE_END;94.0` |
| `TEMP_SET` | `COLD` / `WARM` / `HOT` | `B;102;TEMP_SET;HOT` |
| `BLOCKAGE` / `BLOCKAGE_CLEAR` | level in % | `C;104;BLOCKAGE;81` |
| `SENSOR_FAULT` | `1` (module letter shows which sensor) | `A;107;SENSOR_FAULT;1` |
| `HEARTBEAT`, `PONG`, `STATUS`, `ERR` | system | heartbeat every 10 s; commands `PING`, `STATUS`, `SIM C <level>` |

## Quick start

**1. Tests on your PC, no hardware needed (software in the loop)**

```bash
pip install -r requirements-dev.txt
python -m pytest -v tests          # also writes build/traceability.csv
```

**2. ALM tool.** Open the [live version](https://mdgg97.github.io/cleansense/), or open [`tools/alm/index.html`](tools/alm/index.html) locally. It contains DOORS-style requirement modules, a traceability matrix, FMEA, the V-model, a sprint board, a live simulation with automated tests and a **GitHub tab** that shows sprint progress, issues linked to requirements and the latest CI results. English and German.

**3. On the board.** Wire it as in [docs/HARDWARE.md](docs/HARDWARE.md), copy `firmware/*.py` to the board (Thonny or `mpremote`), then run `python tools/host.py COM5`.

## Quality in numbers

| | |
|---|---|
| Requirements | **103** in [`requirements.json`](requirements.json): 70 stakeholder, system, hardware and software requirements + 33 test cases, English and German |
| Traceability | every requirement links down to a test; `tools/build_docs.py` reports gaps (currently none) |
| Automated tests | **23** pytest SIL tests, each names the requirement IDs it verifies → `build/traceability.csv` |
| CI | every push checks that the docs match `requirements.json`, runs all tests and publishes the ALM tool with fresh results |
| Methods | V-model, ISTQB techniques (equivalence classes, boundary values, state transitions, fault injection), FMEA with RPN, ISO/IEC/IEEE 29119-3 test documentation |

## Project status

Seven one-week sprints from 17 Dec 2026 to the demo on **5 Feb 2027**. Live progress: [milestones](https://github.com/mdgg97/cleansense/milestones).

| Phase | Sprints | Dates | Goal |
|---|---|---|---|
| Build | S1–S4 | 17 Dec 2026 – 17 Jan 2027 | sensors on the board, Bluetooth LE, security, C and C++ cores, ML classifier |
| Test | S5–S6 | 18 – 31 Jan 2027 | HIL campaign, fault injection, system tests, CRA checklist, test report |
| Demo | S7 | 1 – 5 Feb 2027 | 5-minute live demo in German + video |

Today: module logic is implemented and passes all SIL tests. `hw.py` is not yet tested on hardware (sprint S1).

## How we work

1. Every task is a [GitHub issue](https://github.com/mdgg97/cleansense/issues) in a sprint milestone and names its requirement IDs.
2. One branch per issue → pull request → one review → squash merge. Rules: [CONTRIBUTING.md](CONTRIBUTING.md).
3. Requirements change only in `requirements.json` (via a change request), then `python tools/build_docs.py` regenerates the docs and the ALM tool.
4. Tests come first: the test engineer writes the test for sprint *n + 1* while sprint *n* is coded.

## Team

| Role | Owns | Cross-cutting |
|---|---|---|
| Developer | firmware architecture, modules A/B/C, Bluetooth LE, C and C++ cores, ML | protocol, code reviews |
| Test Engineer | requirements, HIL tests, FMEA, tests for module C | traceability, test plan, wiring |
| QA Engineer | CI, test automation, tests for module B, fuzzing | pytest, back-to-back tests, reports |

## Documentation

| Document | Content |
|---|---|
| [SPECIFICATION](docs/SPECIFICATION.md) | component choice, alternatives, languages (MicroPython, C, C++) |
| [REQUIREMENTS](docs/REQUIREMENTS.md) | all 103 requirements, generated |
| [ROADMAP](docs/ROADMAP.md) | 2027 topics (BLE, security / CRA, edge ML), calendar, work packages |
| [WORKFLOW](docs/WORKFLOW.md) | how a card goes from requirement to verified, with diagrams |
| [PLAN](docs/PLAN.md) · [TEAM](docs/TEAM.md) | sprints, V-model, Definition of Done, roles |
| [TESTPLAN](docs/TESTPLAN.md) | test levels, techniques, entry and exit criteria |
| [HARDWARE](docs/HARDWARE.md) | wiring, bill of materials (34.36 €), flashing, drain test rig |
| [GESTURE_WORKFLOW](docs/GESTURE_WORKFLOW.md) | module B data flow, state machine, sequence |

## Repository layout

```
requirements.json     single source of truth for all requirements (EN + DE)
firmware/             MicroPython: usage.py, temp_ui.py, drain.py, app.py, proto.py, hw.py, main.py
tests/                FakeSensors + system tests (software in the loop)
tools/alm/            the ALM web tool (template + generated index.html)
tools/build_docs.py   regenerates docs/REQUIREMENTS.md and the ALM tool
tools/host.py         PC script for hardware-in-the-loop runs (pyserial)
tools/github_setup.py labels, sprint milestones and backlog issues
docs/                 specification, plans, test plan, hardware, diagrams
```

## Open source only

| Purpose | Tool | Licence |
|---|---|---|
| Firmware | MicroPython 1.29 | MIT |
| Flashing | Thonny, mpremote, esptool | MIT, MIT, GPL-2.0 |
| Tests | pytest, Unity, GoogleTest | MIT, MIT, BSD-3 |
| C / C++ build | GCC, CMake | GPL-3.0, BSD-3 |
| HIL | pyserial | BSD-3 |
| Requirements / ALM | own tool in this repo | MIT |
| Diagrams | Mermaid | MIT |
| CI and hosting | GitHub Actions, GitHub Pages | free for public repos |

Third-party sensor drivers must be open source (MIT preferred).

## License

MIT, see [LICENSE](LICENSE).

---

<a id="deutsch"></a>
# CleanSense (Deutsch)

**Ein berührungsloser, vernetzter und vorausschauender Waschraumsensor, gebaut von einem Dreierteam mit vollständigem Entwicklungsprozess.**

**[Live-ALM-Werkzeug](https://mdgg97.github.io/cleansense/)** · [Sprint-Board (Issues)](https://github.com/mdgg97/cleansense/issues) · [Meilensteine S1–S7](https://github.com/mdgg97/cleansense/milestones) · [Anforderungen](docs/REQUIREMENTS.md) · [Roadmap](docs/ROADMAP.md)

## Warum CleanSense

Öffentliche Waschräume haben drei wiederkehrende Probleme. Menschen fassen Armaturen und Tasten an, niemand weiß, wie oft ein WC wirklich genutzt wird, und verstopfte Abflüsse fallen erst auf, wenn das Wasser überläuft. Ab dem 11.12.2027 verlangt der EU Cyber Resilience Act außerdem Security by Design für jedes vernetzte Produkt.

CleanSense löst alle drei mit einem kleinen Modul auf einem **ESP32-C3 SuperMini**:

| Funktion | Was sie tut | Sensor / Technik | Priorität |
|---|---|---|---|
| **Nutzungserkennung** | erkennt Betreten, Nutzung und Verlassen; `USE_START` / `USE_END` | VL53L0X Time-of-Flight + HC-SR501 PIR, Median-Filter, Hysterese | Must |
| **Temperatur per Geste** | Wischen wählt KALT / WARM / HEISS, Wischen nach oben bestätigt, LEDs zeigen den Zustand | APDS-9960 + 3 LEDs | Must |
| **Verstopfungsalarm** | warnt, solange der Pegel erst steigt; Hysterese 70 / 50 %, 5 s Entprellung | HC-SR04 Ultraschall | Must |
| **Bluetooth LE** | Ereignisse ans Smartphone, Befehle zurück | GATT-Dienst (`aioble`) | Should |
| **Security by Design** | keine Standardgeheimnisse, HMAC-signierte Befehle, Eingabeprüfung, SBOM | nach CRA ausgerichtet, Fuzz-getestet | Must / Should |
| **Edge ML** | unterscheidet *Nutzung*, *Vorbeigehen* und *Reinigung* auf dem Gerät | Entscheidungsbaum, exportiert nach C und MicroPython | Should |

Architektur und Ereignisprotokoll: siehe Diagramm und Tabelle im englischen Teil oben. Jedes Modul liest seinen Sensor, filtert, entscheidet mit einer Zustandsmaschine und meldet eine Zeile pro Ereignis: `<Modul>;<seq>;<Ereignis>;<Wert>`.

## Schnellstart

1. **Tests am PC, ohne Hardware:** `pip install -r requirements-dev.txt`, dann `python -m pytest -v tests` (schreibt `build/traceability.csv`).
2. **ALM-Werkzeug:** die [Live-Version](https://mdgg97.github.io/cleansense/) öffnen oder [`tools/alm/index.html`](tools/alm/index.html) lokal. Anforderungsmodule im DOORS-Stil, Traceability-Matrix, FMEA, V-Modell, Sprint-Board, Live-Simulation und ein **GitHub-Reiter** mit Sprintfortschritt, mit Anforderungen verknüpften Issues und den letzten CI-Ergebnissen. Deutsch und Englisch.
3. **Auf dem Board:** nach [docs/HARDWARE.md](docs/HARDWARE.md) verdrahten, `firmware/*.py` aufs Board kopieren (Thonny oder `mpremote`), dann `python tools/host.py COM5`.

## Qualität in Zahlen

| | |
|---|---|
| Anforderungen | **103** in [`requirements.json`](requirements.json): 70 Stakeholder-, System-, Hardware- und Softwareanforderungen + 33 Testfälle, Deutsch und Englisch |
| Traceability | jede Anforderung ist nach unten mit einem Test verknüpft; `tools/build_docs.py` meldet Lücken (aktuell keine) |
| Automatisierte Tests | **23** pytest-SIL-Tests, jeder nennt die geprüften Anforderungs-IDs → `build/traceability.csv` |
| CI | jeder Push prüft, ob die Doku zu `requirements.json` passt, führt alle Tests aus und veröffentlicht das ALM-Werkzeug mit aktuellen Ergebnissen |
| Methoden | V-Modell, ISTQB-Verfahren (Äquivalenzklassen, Grenzwerte, Zustandsübergänge, Fehlerinjektion), FMEA mit RPZ, Testdokumentation nach ISO/IEC/IEEE 29119-3 |

## Projektstand

Sieben einwöchige Sprints vom 17.12.2026 bis zur Demo am **05.02.2027**. Live-Fortschritt: [Meilensteine](https://github.com/mdgg97/cleansense/milestones).

| Phase | Sprints | Zeitraum | Ziel |
|---|---|---|---|
| Bau | S1–S4 | 17.12.2026 – 17.01.2027 | Sensoren am Board, Bluetooth LE, Security, C- und C++-Kerne, ML-Klassifikator |
| Test | S5–S6 | 18. – 31.01.2027 | HIL-Kampagne, Fehlerinjektion, Systemtests, CRA-Checkliste, Testbericht |
| Demo | S7 | 01. – 05.02.2027 | 5-Minuten-Live-Demo auf Deutsch + Video |

Heute: Die Modullogik ist implementiert und besteht alle SIL-Tests. `hw.py` ist noch nicht an der Hardware getestet (Sprint S1).

## Arbeitsweise

1. Jede Aufgabe ist ein [GitHub-Issue](https://github.com/mdgg97/cleansense/issues) in einem Sprint-Meilenstein und nennt ihre Anforderungs-IDs.
2. Ein Branch pro Issue → Pull Request → ein Review → Squash-Merge. Regeln: [CONTRIBUTING.md](CONTRIBUTING.md).
3. Anforderungen ändern sich nur in `requirements.json` (per Change Request), danach erzeugt `python tools/build_docs.py` Doku und ALM-Werkzeug neu.
4. Test zuerst: Der Testingenieur schreibt den Test für Sprint *n + 1*, während Sprint *n* programmiert wird.

## Team

| Rolle | Verantwortet | Querschnitt |
|---|---|---|
| Entwickler | Firmware-Architektur, Module A/B/C, Bluetooth LE, C- und C++-Kerne, ML | Protokoll, Code-Reviews |
| Testingenieur | Anforderungen, HIL-Tests, FMEA, Tests für Modul C | Traceability, Testplan, Verdrahtung |
| QA-Ingenieur | CI, Testautomatisierung, Tests für Modul B, Fuzzing | pytest, Back-to-Back-Tests, Berichte |

## Dokumentation und Werkzeuge

Die Dokumente sind zweisprachig (EN/DE), siehe Tabelle im englischen Teil. Alle Werkzeuge sind kostenlos und Open Source: MicroPython (MIT), Thonny / mpremote (MIT), esptool (GPL-2.0), pytest (MIT), Unity (MIT), GoogleTest (BSD-3), pyserial (BSD-3), Mermaid (MIT), GitHub Actions und GitHub Pages (kostenlos für öffentliche Repos). Fremde Sensortreiber müssen eine Open-Source-Lizenz haben (bevorzugt MIT).

## Lizenz

MIT, siehe [LICENSE](LICENSE).
