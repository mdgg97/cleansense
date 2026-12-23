# Lifecycle plan / Lebenszyklusplan

## V-model / V-Modell

| Left side (design) / Entwurf | Artefact | Right side (verification) / Verifikation | Tests |
|---|---|---|---|
| Stakeholder requirements / Stakeholder-Anforderungen | STK-1…7 | Acceptance, demo / Abnahme, Demo | TC-19, final demo |
| System requirements / Systemanforderungen | SYS-1…15 | System test / Systemtest | TC-14…16 (SIL), HIL runs |
| Architecture + hardware / Architektur + Hardware | HW-1…9, SWI-1…5 | Integration test / Integrationstest | TC-17, TC-18 |
| Module design / Moduldesign | SWA, SWB, SWC | Unit test / Unit-Test | TC-01…13, TC-20 |
| Implementation / Implementierung | `firmware/*.py` | | |

## Sprints (one week each / je eine Woche)

Details and work packages per person: [ROADMAP.md](ROADMAP.md). / Details und Arbeitspakete pro Person: [ROADMAP.md](ROADMAP.md).

| Sprint | Dates / Termine | Goal (EN) | Ziel (DE) |
|---|---|---|---|
| S1 | 17–23 Dec 2026 | Build: sensors on the board, data recorder, CI with SBOM | Bau: Sensoren am Board, Datenrekorder, CI mit SBOM |
| S2 | 28 Dec – 3 Jan | Build: Bluetooth LE + BLE test client | Bau: Bluetooth LE + BLE-Testclient |
| S3 | 4–10 Jan 2027 | Build: security, C and C++ cores | Bau: Security, C- und C++-Kerne |
| S4 | 11–17 Jan | Build: edge ML classifier; baseline BL-0.2 | Bau: Edge-ML-Klassifikator; Baseline BL-0.2 |
| S5 | 18–24 Jan | Test: HIL campaign, fault injection, fixes | Test: HIL-Kampagne, Fehlerinjektion, Fixes |
| S6 | 25–31 Jan | Test: system tests, CRA checklist, test report | Test: Systemtests, CRA-Checkliste, Testbericht |
| S7 | 1–5 Feb | 5-minute demo in German + video | 5-Minuten-Demo auf Deutsch + Video |

## Requirement workflow / Anforderungs-Workflow

`Draft → Review → Approved → Implemented → Verified`

* **Approved**: in a baseline; changes only via change request.
* **Implemented**: code merged, unit test exists.
* **Verified**: linked test passed (SIL in CI or HIL protocol).

## Definition of Done

* Code on GitHub, requirement ID in the commit message / Anforderungs-ID in der Commit-Nachricht
* At least one linked test, green in CI / mindestens ein verlinkter Test, grün in der CI
* Reviewed by another team member / von einem anderen Teammitglied reviewt
* No `sleep()` in modules, `poll()` under 30 ms / kein `sleep()` in Modulen
* Status in `requirements.json` updated / Status aktualisiert

## Baselines and change requests / Baselines und Change Requests

| ID | Date | Content |
|---|---|---|
| BL-0.1 | 16.12.2026 | STK, SYS, HW approved / freigegeben |
| CR-001 | 16.12.2026 | IR obstacle module out of stock → HC-SR501 PIR. Impact: HW-5, SYS-3, TC-05 (suspect). / IR-Hindernismodul nicht lieferbar → PIR. |
| CR-002 | 16.12.2026 | GPIO2 is a strapping pin (must be high at boot) → red LED moved to GPIO20; HW-7 now lists GPIO2, 8, 9. Impact: HW-6, HW-7, TC-18. / Rote LED auf GPIO20. |
| BL-0.2 | planned end of S2 | software requirements approved |

## FMEA (short / kurz)

| ID | Failure mode → effect | S | O | D | RPN | Mitigation |
|---|---|---|---|---|---|---|
| R-1 | Shiny surface fools the ToF → false use | 6 | 4 | 5 | 120 | SYS-3 (PIR), SWA-2 |
| R-2 | HC-SR04 ECHO at 5 V → GPIO damage | 9 | 3 | 2 | 54 | HW-4, TC-18 |
| R-3 | Misread gesture → wrong temperature | 5 | 5 | 3 | 75 | SYS-5 (confirm) |
| R-4 | One module blocks → all freeze | 6 | 5 | 4 | 120 | SYS-15, SWA-7, TC-17 |
| R-5 | I2C bus hangs (SDA low) → A and B dead | 7 | 3 | 5 | 105 | SYS-13 + bus recovery |
| R-6 | Splashing water hits the ultrasonic sensor | 7 | 3 | 4 | 84 | mount ≥ 5 cm above max level |
| R-7 | USB disconnect → lost events | 4 | 4 | 3 | 48 | SYS-11 seq gap detection |
