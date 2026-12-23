# CleanSense

**English** · [Deutsch](#deutsch)

A three-person embedded project on one **ESP32-C3 SuperMini** with MicroPython: touchless usage detection, gesture-based water temperature selection and a drain blockage alarm, connected over Bluetooth LE, secured along the EU Cyber Resilience Act and with an on-device ML classifier. The focus is not only the firmware but the whole engineering lifecycle: requirements with traceability, a V-model, sprints, FMEA, software-in-the-loop tests in CI and hardware-in-the-loop tests on the real board.

| | |
|---|---|
| **Usage detection** | VL53L0X time-of-flight + HC-SR501 PIR (sensor fusion), median filter, hysteresis |
| **Temperature by gesture** | APDS-9960, COLD / WARM / HOT with confirm step, LED feedback |
| **Drain blockage** | HC-SR04 ultrasonic above a bottle, 70 / 50 % hysteresis, 5 s debounce |
| **Interface** | one line per event over USB serial: `<mod>;<seq>;<event>;<value>` |
| **Quality** | 74 requirements, 20 test cases, 23 automated pytest tests, traceability report |

## Try it

* **ALM tool** – open [`tools/alm/index.html`](tools/alm/index.html) in a browser (DOORS-style requirement modules, traceability matrix, FMEA, V-model, sprint board and a live simulation with automated tests, English and German).
* **Tests on your PC, no hardware needed**

  ```bash
  pip install -r requirements-dev.txt
  python -m pytest -v tests          # writes build/traceability.csv
  ```
* **On the board** – see [docs/HARDWARE.md](docs/HARDWARE.md), then copy `firmware/*.py` to the board and run `python tools/host.py COM5`.

## Repository layout

```
requirements.json        single source of truth for all requirements (EN + DE)
docs/REQUIREMENTS.md     generated from requirements.json
docs/TEAM.md             roles and responsibilities
docs/PLAN.md             sprints, V-model, workflow, Definition of Done
docs/TESTPLAN.md         test levels, techniques, entry/exit criteria
docs/GESTURE_WORKFLOW.md module B data flow, state machine, sequence (Mermaid)
docs/HARDWARE.md         wiring, bill of materials, flashing
docs/SPECIFICATION.md    component choice and programming languages (MicroPython, C, C++)
docs/WORKFLOW.md         how a card goes from requirement to verified (diagrams)
docs/ROADMAP.md          2027 topics (BLE, security/CRA, edge ML), calendar, work packages per person
firmware/                MicroPython: usage.py, temp_ui.py, drain.py, app.py, proto.py, main.py, hw.py
tests/                   FakeSensors + system tests (software-in-the-loop)
tools/alm/               the ALM web tool (template + generated index.html)
tools/build_docs.py      regenerates docs and the tool from requirements.json
tools/host.py            PC script for hardware-in-the-loop runs (pyserial)
tools/github_setup.py    creates labels, sprint milestones and backlog issues (GitHub CLI)
CONTRIBUTING.md          branch, pull request and review rules
```

## Tools: free and open source only

Everything in this project runs on free, open-source software. No paid licences are needed.

| Purpose | Tool | Licence |
|---|---|---|
| Firmware runtime | MicroPython 1.29 | MIT |
| Flash / copy files | Thonny, mpremote, esptool | MIT, MIT, GPL-2.0 |
| Tests (SIL) | pytest | MIT |
| C / C++ cores (planned, S3) | GCC, CMake, Unity, GoogleTest | GPL-3.0, BSD-3, MIT, BSD-3 |
| HIL monitor | pyserial | BSD-3-Clause |
| Requirements / ALM | `requirements.json` + `tools/build_docs.py` + `tools/alm/` (own, runs in any browser) | MIT (this repo) |
| Diagrams | Mermaid (rendered by GitHub), `tools/wiring_svg.py` | MIT |
| Version control, CI | Git, GitHub Actions (free for public repos) | GPL-2.0 / free tier |

Sensor drivers from third parties must have an open-source licence (MIT preferred); note the licence in `firmware/lib/`.

## Workflow in one sentence

Change `requirements.json` → run `python tools/build_docs.py` → write code and a test whose docstring names the requirement IDs → push → CI checks that the docs are in sync and that all tests pass, and uploads the traceability report.

## Team

| Role | Module | Cross-cutting responsibility |
|---|---|---|
| Test Engineer | C · `drain.py` | requirements and traceability, test plan, wiring, FMEA, HIL tests |
| Developer (computer science) | A · `usage.py`, `app.py`, `main.py` | firmware architecture, protocol, code reviews |
| QA Engineer | B · `temp_ui.py` | test automation: pytest, FakeSensors, CI, reports |

Status: requirements baseline BL-0.1 (16 Dec 2026). Module logic is implemented and passes the SIL tests; `hw.py` is not yet tested on hardware (sprint S1).

---

<a id="deutsch"></a>
# CleanSense (Deutsch)

Ein Embedded-Projekt für drei Personen auf einem **ESP32-C3 SuperMini** mit MicroPython: berührungslose Nutzungserkennung, Wahl der Wassertemperatur per Geste und ein Alarm bei Abflussverstopfung, vernetzt über Bluetooth LE, abgesichert nach dem EU Cyber Resilience Act und mit einem ML-Klassifikator auf dem Gerät. Im Mittelpunkt steht nicht nur die Firmware, sondern der gesamte Entwicklungsprozess: Anforderungen mit Traceability, V-Modell, Sprints, FMEA, Software-in-the-Loop-Tests in der CI und Hardware-in-the-Loop-Tests am echten Board.

| | |
|---|---|
| **Nutzungserkennung** | VL53L0X Time-of-Flight + HC-SR501 PIR (Sensorfusion), Median-Filter, Hysterese |
| **Temperatur per Geste** | APDS-9960, KALT / WARM / HEISS mit Bestätigung, LED-Rückmeldung |
| **Abflussverstopfung** | HC-SR04 Ultraschall über einer Flasche, Hysterese 70 / 50 %, 5 s Entprellung |
| **Schnittstelle** | eine Zeile pro Ereignis über USB-Seriell: `<mod>;<seq>;<event>;<value>` |
| **Qualität** | 74 Anforderungen, 20 Testfälle, 23 automatisierte pytest-Tests, Traceability-Report |

## Ausprobieren

* **ALM-Werkzeug**: [`tools/alm/index.html`](tools/alm/index.html) im Browser öffnen (Anforderungsmodule im DOORS-Stil, Traceability-Matrix, FMEA, V-Modell, Sprint-Board und Live-Simulation mit automatisierten Tests, auf Deutsch und Englisch).
* **Tests am PC, ohne Hardware**

  ```bash
  pip install -r requirements-dev.txt
  python -m pytest -v tests          # schreibt build/traceability.csv
  ```
* **Auf dem Board**: siehe [docs/HARDWARE.md](docs/HARDWARE.md), dann `firmware/*.py` auf das Board kopieren und `python tools/host.py COM5` starten.

## Werkzeuge: nur kostenlos und Open Source

Das Projekt nutzt ausschließlich kostenlose Open-Source-Software, ohne kostenpflichtige Lizenzen: MicroPython (MIT), Thonny / mpremote (MIT), esptool (GPL-2.0), pytest (MIT), pyserial (BSD-3), Mermaid (MIT), Git (GPL-2.0) und GitHub Actions (kostenlos für öffentliche Repos). Das Anforderungs- und ALM-Werkzeug ist selbst gebaut (`requirements.json`, `tools/build_docs.py`, `tools/alm/`) und läuft in jedem Browser. Fremde Sensortreiber müssen eine Open-Source-Lizenz haben (bevorzugt MIT).

## Arbeitsablauf in einem Satz

`requirements.json` ändern → `python tools/build_docs.py` ausführen → Code und einen Test schreiben, dessen Docstring die Anforderungs-IDs nennt → pushen → die CI prüft, ob die Dokumente aktuell sind und alle Tests bestehen, und lädt den Traceability-Report hoch.

## Team

| Rolle | Modul | Querschnittsaufgabe |
|---|---|---|
| Testingenieur | C · `drain.py` | Anforderungen und Traceability, Testplan, Verdrahtung, FMEA, HIL-Tests |
| Entwickler (Informatik) | A · `usage.py`, `app.py`, `main.py` | Firmware-Architektur, Protokoll, Code-Reviews |
| QA-Ingenieur | B · `temp_ui.py` | Testautomatisierung: pytest, FakeSensoren, CI, Reports |

Stand: Anforderungs-Baseline BL-0.1 (16.12.2026). Die Modullogik ist implementiert und besteht die SIL-Tests; `hw.py` ist noch nicht an der Hardware getestet (Sprint S1).

## License / Lizenz

MIT, see [LICENSE](LICENSE).
