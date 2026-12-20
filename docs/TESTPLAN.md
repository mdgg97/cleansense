# Test plan / Testplan

## Test levels / Teststufen

| Level | Where / Wo | Tool | Who / Wer | Tests |
|---|---|---|---|---|
| Unit (SIL) | PC, CI | pytest + FakeSensors | module owner / Modulverantwortliche | TC-20 and module tests |
| System (SIL) | PC, CI | `tests/fakes.py::Bench` with simulated clock | QA | TC-01…08, 10…16 |
| Integration (HIL) | real board | `tools/host.py`, multimeter | TE | TC-17, TC-18 |
| System (HIL) | real board + bottle | `tools/host.py`, `SIM` command | TE + team | TC-06, 09, 13 and repeats of SIL cases |
| Acceptance | demo | video | team | TC-19, demo |

## Techniques / Testverfahren (ISTQB)

* **Boundary value analysis / Grenzwertanalyse** – TC-02 (0.8 s vs 1.0 s), TC-11 (3 s vs 5 s).
* **State transition testing / Zustandsübergangstest** – TC-03, TC-04, TC-12 cover every transition of the three state machines.
* **Equivalence partitioning / Äquivalenzklassen** – distances near / band / far, levels below 50 / 50–70 / above 70 %.
* **Fault injection / Fehlerinjektion** – TC-06, TC-13, SWB-7 test (broken sensor, missing chip).
* **Mutation check / Mutationsprüfung** – change `TOF_NEAR_MM` to 200 in `config.py`: 4 tests fail. The ALM tool has the same button.

## Entry and exit criteria / Eingangs- und Endekriterien

* **Entry**: requirement Approved, code merged, CI green.
* **Exit S6**: all Must requirements Verified, no open defect with RPN ≥ 100, traceability report without gaps.

## Traceability / Rückverfolgbarkeit

Each test's docstring names the IDs it verifies, e.g. `"""TC-10 -> SYS-8, SYS-9"""`. `tests/conftest.py` collects them into `build/traceability.csv` (test, requirements, result), which CI uploads after every run.

Der Docstring jedes Tests nennt die verifizierten IDs. `tests/conftest.py` sammelt sie in `build/traceability.csv`; die CI lädt die Datei nach jedem Lauf hoch.
