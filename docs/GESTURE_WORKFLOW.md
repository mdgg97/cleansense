# Gesture workflow (module B) / Gesten-Ablauf (Modul B)

`firmware/temp_ui.py` · owner: QA Engineer · requirements SYS-4…7, SYS-13, SWB-1…7 · tests TC-07, TC-08, TC-09, TC-20

**EN** – The user picks the water temperature without touch: swipe left/right to change the level, swipe up to confirm. Nothing changes until the user confirms, and an unconfirmed choice is dropped after 10 s.

**DE** – Der Nutzer wählt die Wassertemperatur berührungslos: Wischen nach links/rechts ändert die Stufe, Wischen nach oben bestätigt. Erst die Bestätigung ändert etwas; eine unbestätigte Wahl verfällt nach 10 s.

## 1. Data flow / Datenfluss

```mermaid
flowchart LR
    H([Hand / Hand]) -->|IR reflection| S[APDS-9960<br/>gesture engine]
    S -->|INT falling edge<br/>GPIO10| IRQ[IRQ handler<br/>sets flag only]
    IRQ --> P["poll(now) every 50 ms"]
    P -->|I2C 0x39 read| G{gesture?}
    G -->|LEFT / RIGHT| SM[state machine<br/>pending level]
    G -->|UP| SM
    G -->|NEAR / FAR / none| X[ignore<br/>SWB-6]
    G -->|3 × OSError| F[SENSOR_FAULT B<br/>SYS-13]
    SM --> L[LEDs<br/>blue / yellow / red]
    SM -->|on confirm| E["B;seq;TEMP_SET;HOT"]
    E -->|USB serial| PC[(PC / host.py)]
```

## 2. State machine / Zustandsautomat

```mermaid
stateDiagram-v2
    [*] --> CONFIRMED: boot, level = WARM (SWB-2)
    CONFIRMED --> PENDING: LEFT / RIGHT<br/>pending = level ± 1 (SYS-4)
    PENDING --> PENDING: LEFT / RIGHT<br/>pending ± 1, timer restarts
    PENDING --> CONFIRMED: UP<br/>level = pending, send TEMP_SET (SYS-5)
    PENDING --> CONFIRMED: 10 s without UP<br/>discard pending (SYS-6)
    CONFIRMED --> CONFIRMED: UP / NEAR / FAR<br/>no effect
    CONFIRMED --> FAULT: 3 failed reads
    PENDING --> FAULT: 3 failed reads
    FAULT --> CONFIRMED: read OK again
```

| State / Zustand | LEDs (SYS-7) | Event / Ereignis |
|---|---|---|
| CONFIRMED | level LED steady / Dauerlicht | — |
| PENDING | pending LED blinks 2 Hz / blinkt mit 2 Hz | — |
| CONFIRMED after UP | new level steady | `TEMP_SET;<level>` |
| FAULT | all off / alle aus | `SENSOR_FAULT;1` (once / einmal) |

Levels saturate: RIGHT at HOT stays HOT, LEFT at COLD stays COLD. / Die Stufen sind begrenzt: RECHTS bei HOT bleibt HOT.

## 3. Example sequence / Beispielablauf (TC-07)

```mermaid
sequenceDiagram
    actor U as User / Nutzer
    participant A as APDS-9960
    participant B as temp_ui.py
    participant L as LEDs
    participant P as PC
    Note over B: level = WARM
    U->>A: swipe RIGHT
    A-->>B: INT → flag → read RIGHT
    B->>L: HOT blinks (pending)
    U->>A: swipe RIGHT
    A-->>B: RIGHT (HOT is max, stays HOT)
    U->>A: swipe UP
    A-->>B: UP
    B->>L: HOT steady
    B->>P: B#59;12#59;TEMP_SET#59;HOT
```

## 4. Timing / Zeitverhalten

| Step / Schritt | Limit | Requirement |
|---|---|---|
| INT → gesture read | next `poll()`, ≤ 50 ms | SWB-1, SYS-15 |
| UP → `TEMP_SET` on serial | ≤ 200 ms | SYS-5 |
| Pending timeout | 10 s after last LEFT/RIGHT | SYS-6 |
| Blink period | 500 ms (2 Hz) | SYS-7 |
| Fault detection | 3 failed reads | SYS-13 |

## 5. Test mapping / Testzuordnung

| Path / Pfad | Test |
|---|---|
| CONFIRMED → PENDING → CONFIRMED via UP, saturation | TC-07 `test_tc07_saturates_at_hot` |
| PENDING → CONFIRMED via timeout | TC-08 `test_tc08_timeout_discards_pending` |
| NEAR / FAR ignored | TC-20 `test_near_far_ignored` |
| Blink logic | TC-20 `test_pending_led_blinks`; real LED: TC-09 (HIL, video) |
| FAULT | TC-20 `test_apds_missing` |

Every transition of the state machine is covered by at least one test (state transition testing, ISTQB). / Jeder Übergang des Automaten ist durch mindestens einen Test abgedeckt.
