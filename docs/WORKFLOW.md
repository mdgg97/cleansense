# Workflow / Arbeitsablauf

How the three of us turn a requirement into verified, working code from 17 Dec 2026 to 5 Feb 2027. All diagrams are Mermaid and render on GitHub.
So machen wir zu dritt aus einer Anforderung verifizierten, laufenden Code. Die Diagramme sind Mermaid und werden auf GitHub dargestellt.

Roles / Rollen: **DEV** = Developer · **TE** = Test Engineer (Mustafa) · **QA** = QA Engineer (Ömer) · **CI** = GitHub Actions · **Board** = ESP32-C3 kit

---

## 1. The big picture / Gesamtbild

```mermaid
gantt
    title CleanSense 17 Dec 2026 - 5 Feb 2027
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section DEV
    S1 bring-up and recorder     :d1, 2026-12-17, 7d
    Christmas                    :crit, 2026-12-24, 4d
    S2 Bluetooth LE              :d2, 2026-12-28, 7d
    S3 security, C and C++       :d3, 2027-01-04, 7d
    S4 edge ML                   :d4, 2027-01-11, 7d
    S5-S6 bug fixing             :d5, 2027-01-18, 14d
    section TE (Mustafa)
    Not available                :crit, 2026-12-17, 4d
    S2 BLE client and HIL tests  :t2, 2026-12-28, 7d
    S3 Unity and auth tests      :t3, 2027-01-04, 7d
    S4 dataset and ML tests      :t4, 2027-01-11, 7d
    S5-S6 system test campaign   :t5, 2027-01-18, 14d
    section QA (Oemer)
    S1 CI SBOM C and C++ jobs    :q1, 2026-12-17, 7d
    S2 APDS and I2C trace        :q2, 2026-12-28, 7d
    S3 back-to-back GoogleTest   :q3, 2027-01-04, 7d
    S4 fuzz and target timing    :q4, 2027-01-11, 7d
    S5-S6 module B and regression:q5, 2027-01-18, 14d
    section Team
    Demo in German               :milestone, 2027-02-05, 0d
```

**EN.**

* **Build phase:** S1–S4. The developer codes, and the tests are written one sprint ahead.
* **Test phase:** S5–S6. Everyone tests on the board, and the developer fixes.
* The kit stays with the developer until 17 Jan. Every Saturday all three meet for HIL.

**DE.**

* **Bauphase:** S1–S4. Der Entwickler programmiert, die Tests entstehen einen Sprint vorher.
* **Testphase:** S5–S6. Alle testen am Board, der Entwickler behebt.
* Das Kit bleibt bis 17.01. beim Entwickler. Jeden Samstag gibt es ein gemeinsames HIL-Treffen.

---

## 2. One card from requirement to "Verified" / Eine Karte von der Anforderung bis „Verified“

```mermaid
flowchart TD
    R["Requirement approved<br/>requirements.json"] --> I["Issue K-nn in the sprint<br/>owner assigned"]
    I --> DoR{"Definition of Ready?<br/>req ID, acceptance criteria,<br/>test case ID, hardware available"}
    DoR -- no --> CL["Clarify in the thread<br/>or change request (CR)"] --> R
    DoR -- yes --> T["TE / QA write the test first<br/>pytest, Unity, GoogleTest, bleak<br/>one sprint ahead"]
    T --> B["DEV: branch feature/K-nn-short-name"]
    B --> C["Code + local tests<br/>python -m pytest -q / ctest"]
    C --> PR["Pull request<br/>Closes the issue, req IDs, how tested"]
    PR --> CI{"CI green?<br/>pytest · Unity · GoogleTest ·<br/>back-to-back · SBOM · gitleaks"}
    CI -- no --> C
    CI -- yes --> RV{"Review OK?<br/>1 approval, 24 h"}
    RV -- changes --> C
    RV -- yes --> M["Squash merge to main<br/>req status: Implemented"]
    M --> H{"HIL on the board<br/>Saturday meeting"}
    H -- fail --> BUG["Bug issue<br/>log + steps"] --> C
    H -- pass --> V["Req status: Verified<br/>traceability.csv updated"]
```

**Definition of Ready / Bereit, wenn:**

* Requirement ID and measurable acceptance criteria. / Anforderungs-ID und messbare Abnahmekriterien.
* A linked test case ID (TC-xx) exists, and its script is written or at least outlined. / Verknüpfte TC-ID existiert, das Skript ist geschrieben oder skizziert.
* The hardware needed is available that week. / Die nötige Hardware ist in der Woche verfügbar.

**Definition of Done / Fertig, wenn:** see [PLAN.md](PLAN.md):

* Code merged via PR.
* Linked test green in CI.
* One review.
* `requirements.json` status updated.

---

## 3. Who does what in one sprint / Wer macht was in einem Sprint

Example / Beispiel: **S2, card K22 Bluetooth LE** (BLE-1…3, TC-26/27).

```mermaid
sequenceDiagram
    autonumber
    participant TE as TE (Mustafa)
    participant DEV as DEV
    participant QA as QA (Oemer)
    participant CI as CI
    participant HW as Board
    Note over TE: Week before (S1): TE not available, so DEV writes the TC-26 outline
    TE->>TE: Mon: write bleak test TC-26/27 (expects UUID, notify, version)
    DEV->>DEV: Mon-Thu: GATT service with aioble on branch feature/K22-ble
    DEV->>HW: try on the kit
    DEV->>CI: push + pull request (Closes issue K22)
    CI-->>DEV: pytest, lint, SBOM, gitleaks
    QA->>DEV: Wed: code review (does BLE block the 50 ms loop?)
    DEV->>CI: fixes, squash merge
    TE->>HW: Sat HIL: run TC-26/27 with the bleak client
    HW-->>TE: 20 events, latency, reconnect times
    alt all pass
        TE->>TE: set BLE-1..3 to Verified, attach log to the issue
    else a test fails
        TE->>DEV: bug issue with log and steps
    end
    Note over TE,QA: Sat: 20 min review + 15 min retro, then plan S3
```

| Day / Tag | DEV | TE (Mustafa) | QA (Ömer) |
|---|---|---|---|
| Mon | planning, start the card | planning, write the tests for *next* sprint | planning, CI tasks |
| Tue–Thu | code, small PRs | finish test scripts, review test PRs | review code PRs, own cards |
| Wed | — | — | **review day**: all open PRs looked at |
| Daily | 3 lines in German: gestern / heute / Blocker | same | same |
| Sat | brings the kit | runs HIL, writes the protocol | runs HIL for own cards |
| Sat end | review + retro | leads review + retro | review + retro |

---

## 4. States / Zustände

```mermaid
stateDiagram-v2
    direction LR
    state "Issue (GitHub Projects)" as I {
        [*] --> Todo
        Todo --> InProgress: owner starts, branch created
        InProgress --> Review: PR opened
        Review --> InProgress: changes requested / CI red
        Review --> Done: merged
        InProgress --> Blocked: label blocked
        Blocked --> InProgress: blocker removed (max 48 h)
    }
    state "Requirement (requirements.json)" as Q {
        state "Review" as ReviewR
        [*] --> Draft
        Draft --> ReviewR: written
        ReviewR --> Approved: baseline BL-x
        Approved --> Implemented: PR merged + unit test
        Implemented --> Verified: linked TC passed
        Approved --> Draft: change request (CR)
    }
```

---

## 5. Topic workflows / Themen-Abläufe

### 5.1 Bluetooth LE (S2)

```mermaid
flowchart LR
    A["BLE-1 GATT service<br/>events notify · command write · version read"] --> B["aioble on the board<br/>BLE task never blocks the 50 ms loop"]
    B --> C["TC-26 bleak client on PC<br/>discover, read, 20 events, latency"]
    C --> D["TC-27 disconnect 10x<br/>advertising back within 2 s"]
    D --> E["Loop time check (TC-17)<br/>still under 50 ms"]
```

### 5.2 Security, Cyber Resilience Act (S1 CI, S3 code, S6 check)

```mermaid
flowchart LR
    TM["Threat list (FMEA row)<br/>fake commands, replay, bad input"] --> RQ["SEC-1..4"]
    RQ --> K["Key in secrets.py<br/>never in git"]
    RQ --> H["HMAC-SHA256 + counter<br/>on BLE commands"]
    RQ --> V["Input validation<br/>64 bytes, known keywords"]
    RQ --> S["CI: SBOM (CycloneDX)<br/>+ gitleaks + SECURITY.md"]
    H --> N["TC-28 negative tests<br/>wrong tag, replay, no tag"]
    V --> F["TC-29 fuzz 1000 frames<br/>USB + BLE, no crash"]
    K --> I["TC-30 inspection"]
    S --> I
    N --> CRA["S6: CRA checklist<br/>in the test report"]
    F --> CRA
    I --> CRA
```

### 5.3 Edge ML (S1 recorder, S4 model)

```mermaid
flowchart LR
    R1["S1: REC ON/OFF + tools/record.py<br/>CSV per visit"] --> L["S4 Mon-Tue: record 200+ visits<br/>3 people x USE / PASS_BY / CLEANING"]
    L --> LB["Label in the CSV<br/>70 % train / 30 % test, split by person"]
    LB --> TR["Train decision tree<br/>scikit-learn, depth max 4"]
    TR --> EX1["Export to C (emlearn)"]
    TR --> EX2["Export to MicroPython"]
    EX1 --> BB["TC-32 back-to-back<br/>same class for every test row"]
    EX2 --> BB
    TR --> ACC["TC-31 accuracy at least 90 %<br/>+ confusion matrix in CI"]
    EX2 --> TT["TC-33 on board<br/>inference under 5 ms"]
```

### 5.4 C and C++ cores (S3)

```mermaid
flowchart LR
    PY["Python logic (reference)<br/>drain.py · usage.py"] --> VEC["tests/vectors/*.json<br/>inputs + expected events"]
    DC["drain_core.c (C99)"] --> U["TC-21 Unity"]
    UC["usage_core.hpp (C++17)"] --> G["TC-22 GoogleTest"]
    VEC --> BB["TC-23 back-to-back runner"]
    PY --> BB
    DC --> BB
    UC --> BB
    BB --> R{"all equal?"}
    R -- no --> W["Which one differs?<br/>code bug or unclear requirement"]
```

---

## 6. When something goes wrong / Wenn etwas schiefgeht

| Situation | Who / Wer | What happens / Was passiert |
|---|---|---|
| Test fails on the board / Test schlägt am Board fehl | TE opens a **bug** issue (template) | Log, steps, violated requirement. DEV fixes it in the current sprint if it is *Must*, otherwise it goes to the backlog. |
| Requirement unclear or wrong / Anforderung unklar oder falsch | anyone | **Change request** issue. TE decides, and linked tests become *suspect* and are run again. |
| Card late by > 2 days / Karte > 2 Tage verspätet | Mustafa | Ask privately, split the card, merge the finished part. |
| Kit not available / Kit nicht verfügbar | DEV | Work with FakeSensors (SIL). HIL moves to Saturday. |
| CI red on `main` / CI auf `main` rot | whoever merged last | Fix it first, before any new work. |

---

## 7. Hand-off rules / Übergaberegeln

1. **Tests one sprint ahead.** TE writes the test for sprint *n + 1* during sprint *n*. Exception: in S1, DEV outlines the tests while Mustafa is not available.
2. **Small pull requests.** One card is one or more PRs of about 200 lines at most, and none stays open longer than 2 days.
3. **Every merge names the requirement**, for example `SEC-2: add HMAC check`.
4. **HIL only with a script.** Every hardware test is a pytest or bleak script with a saved log, so it can be repeated.
5. **Saturday is the only HIL day** while there is one kit. Everyone brings a list of what to run.
6. **Status lives in one place.** Issue status lives in GitHub Projects, requirement status in `requirements.json`, and the ALM page is regenerated with `python tools/build_docs.py`.
