# Team, roles and responsibilities / Team, Rollen und Verantwortung

Every person owns **one firmware module end to end** (requirements → code → unit tests) and **one cross-cutting area**. Owners are recorded per requirement in `requirements.json` (`TE`, `DEV`, `QA`, `Team`).

Jede Person verantwortet **ein Firmware-Modul von Anfang bis Ende** (Anforderung → Code → Unit-Tests) und **einen Querschnittsbereich**. Die Verantwortlichen stehen pro Anforderung in `requirements.json`.

| | Test Engineer (TE) | Developer (DEV) | QA Engineer (QA) |
|---|---|---|---|
| Background / Hintergrund | hardware & software testing | computer science graduate / Informatik-Absolvent | 5 years software QA / 5 Jahre Software-QA |
| Module / Modul | C · `drain.py` (HC-SR04) | A · `usage.py` (VL53L0X + PIR) | B · `temp_ui.py` (APDS-9960 + LEDs) |
| Cross-cutting (EN) | requirements & traceability owner, test plan, wiring and HW inspection, FMEA, HIL bench (`tools/host.py`) | firmware architecture, `app.py` / `proto.py` / `main.py`, code review of every PR | test automation framework (FakeSensors, pytest, CI), traceability report, test data |
| Querschnitt (DE) | Anforderungen & Traceability, Testplan, Verdrahtung und HW-Prüfung, FMEA, HIL-Prüfstand | Firmware-Architektur, Integration, Protokoll, Code-Review jedes PR | Testautomatisierung (FakeSensoren, pytest, CI), Traceability-Report, Testdaten |
| Approves / Gibt frei | requirement baselines, HIL results | merges to `main` | test reports, CI changes |

## Build phase 17 Dec – 17 Jan / Bauphase

* **EN** – The developer implements the hardware adapters, Bluetooth LE, security, the C/C++ cores and the ML classifier. The test engineer writes the test scripts one sprint ahead (from S2). The QA engineer (Ömer) owns CI, module B and target-side robustness tests, with a learning path in [ROADMAP.md](ROADMAP.md).
* **DE** – Der Entwickler implementiert Hardware-Adapter, Bluetooth LE, Security, die C/C++-Kerne und den ML-Klassifikator. Der Testingenieur schreibt die Testskripte einen Sprint voraus (ab S2). Der QA-Ingenieur (Ömer) verantwortet CI, Modul B und Robustheitstests am Target, mit Lernpfad in [ROADMAP.md](ROADMAP.md).

## Why this split / Warum diese Aufteilung

* **EN** – Each person learns hardware, firmware and testing, and the cross-cutting area uses what they already do best. The person who writes a module never is the only reviewer of its tests.
* **DE** – Jede Person lernt Hardware, Firmware und Test, und der Querschnittsbereich nutzt die vorhandene Stärke. Wer ein Modul schreibt, ist nie der einzige Reviewer der zugehörigen Tests.

## Rules / Regeln

1. Branch per task (`feature/K6-usage-sm`), pull request, one review, CI green, then merge.
2. Commit messages name the requirement: `SWA-3: add LEAVING state`.
3. A changed approved requirement needs a change request (CR) in `docs/PLAN.md`; linked tests become *suspect* and are run again.
4. One board: during the week everyone works with FakeSensors (SIL); once a week the team meets for HIL on the real board.
