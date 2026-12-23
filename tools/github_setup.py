"""Creates labels, sprint milestones and backlog issues on GitHub from this repo.

Uses the free, open-source GitHub CLI (https://cli.github.com, MIT licence).
Requirements stay in requirements.json (single source); every issue links to them.

    gh auth login                                   # once
    python tools/github_setup.py                    # dry run: prints what it would do
    python tools/github_setup.py --apply --repo OWNER/cleansense \
        --assign TE=your-login DEV=dev-login QA=qa-login
    python tools/github_setup.py --apply --with-requirements   # also one issue per SYS/HW/SW requirement

Run --apply only once: a second run creates duplicate issues.
"""
import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SPRINTS = {  # milestone title -> (due date, goal)
    "S1": ("2026-12-23", "Build: sensors on the board, data recorder, CI"),
    "S2": ("2027-01-03", "Build: Bluetooth LE + BLE test client"),
    "S3": ("2027-01-10", "Build: security, C and C++ cores"),
    "S4": ("2027-01-17", "Build: edge ML classifier"),
    "S5": ("2027-01-24", "Test: HIL campaign, fault injection, fixes"),
    "S6": ("2027-01-31", "Test: system tests, CRA checklist, report"),
    "S7": ("2027-02-05", "Demo in German + video"),
}
# id, owner, sprint, title EN, title DE, requirement links (cards already done are skipped)
BACKLOG = [
    ("K2", "DEV", "S1", "Bring-up VL53L0X + PIR on the board (hw.py)", "Inbetriebnahme VL53L0X + PIR am Board (hw.py)", ["SWA-1", "SYS-3"]),
    ("K4", "DEV", "S1", "Bring-up HC-SR04 + divider, measure GPIO7", "Inbetriebnahme HC-SR04 + Teiler, GPIO7 messen", ["SWC-1", "HW-4"]),
    ("K20", "DEV", "S1", "Data recorder REC ON/OFF + tools/record.py", "Datenrekorder REC ON/OFF + tools/record.py", ["ML-1"]),
    ("K21", "QA", "S1", "CI: SBOM, secret scan, C/C++ build jobs", "CI: SBOM, Secret-Scan, C/C++-Build-Jobs", ["SEC-4", "TC-30"]),
    ("K22", "DEV", "S2", "Bluetooth LE GATT service (aioble)", "Bluetooth-LE-GATT-Dienst (aioble)", ["BLE-1", "BLE-2", "BLE-3"]),
    ("K23", "TE", "S2", "BLE test client (bleak) + HIL scripts for S1", "BLE-Testclient (bleak) + HIL-Skripte für S1", ["TC-26", "TC-27"]),
    ("K3", "QA", "S2", "Bring-up APDS-9960 + I2C trace with logic analyzer", "Inbetriebnahme APDS-9960 + I2C-Mitschnitt mit Logikanalysator", ["SWB-1", "SWB-7"]),
    ("K24", "DEV", "S3", "Command authentication + input validation", "Befehlsauthentifizierung + Eingabeprüfung", ["SEC-1", "SEC-2", "SEC-3"]),
    ("K16", "DEV", "S3", "drain_core in C99", "drain_core in C99", ["ARC-2", "TC-21"]),
    ("K17", "DEV", "S3", "usage_core in C++17", "usage_core in C++17", ["ARC-3", "TC-22"]),
    ("K25", "TE", "S3", "Unity tests for drain_core + auth negative tests", "Unity-Tests für drain_core + Auth-Negativtests", ["TC-21", "TC-28"]),
    ("K18", "QA", "S3", "Back-to-back runner + GoogleTest for usage_core", "Back-to-Back-Runner + GoogleTest für usage_core", ["ARC-4", "TC-23", "TC-22"]),
    ("K26", "DEV", "S4", "Usage classifier: train, export to C + MicroPython", "Nutzungsklassifikator: trainieren, nach C + MicroPython exportieren", ["ML-2", "ML-3"]),
    ("K27", "TE", "S4", "Record + label dataset, accuracy test", "Datensatz aufnehmen + labeln, Genauigkeitstest", ["TC-31"]),
    ("K28", "QA", "S4", "Fuzz test + ML back-to-back + on-board timing", "Fuzz-Test + ML-Back-to-Back + Zeitmessung am Board", ["TC-29", "TC-32", "TC-33"]),
    ("K13", "TE", "S5", "Fault injection on hardware", "Fehlerinjektion an Hardware", ["TC-06", "TC-13"]),
    ("K14", "TE", "S5", "HIL: loop time measurement", "HIL: Messung der Schleifenzeit", ["TC-17"]),
    ("K29", "QA", "S5", "Improve module B from test findings", "Modul B anhand der Testbefunde verbessern", ["SWB-5", "SWB-6"]),
    ("K30", "DEV", "S5", "Fix bugs from test reports", "Fehler aus Testberichten beheben", []),
    ("K31", "TE", "S6", "System test campaign, CRA checklist, test report", "Systemtestkampagne, CRA-Checkliste, Testbericht", ["TC-19", "TC-30"]),
    ("K19", "TE", "S6", "Could: drain_core as native .mpy on the board", "Could: drain_core als natives .mpy auf dem Board", ["ARC-6", "TC-25"]),
    ("K15", "Team", "S7", "5-minute demo in German + video", "5-Minuten-Demo auf Deutsch + Video", []),
]
LABELS = {
    "task": ("0e8a16", "Backlog task / Aufgabe"),
    "requirement": ("1d76db", "Requirement from requirements.json"),
    "change-request": ("d93f0b", "Change to an approved requirement"),
    "bug": ("b60205", "Something does not work / Fehler"),
    "blocked": ("000000", "Waiting on something / blockiert"),
    "role:TE": ("c5def5", "Test Engineer"),
    "role:DEV": ("c5def5", "Developer"),
    "role:QA": ("c5def5", "QA Engineer"),
    "role:Team": ("c5def5", "Whole team"),
    "prio:Must": ("e99695", "MoSCoW Must"),
    "prio:Should": ("f9d0c4", "MoSCoW Should"),
    "prio:Could": ("fef2c0", "MoSCoW Could"),
}
DOD = """### Definition of Done
- [ ] Code on a branch, pull request opened, requirement ID in commit messages
- [ ] At least one linked test, green in CI
- [ ] Reviewed and approved by one other team member
- [ ] `requirements.json` status updated
"""


def load_reqs():
    with open(os.path.join(ROOT, "requirements.json"), encoding="utf-8") as f:
        return {r["id"]: r for r in json.load(f)}


def gh(args, apply, repo):
    cmd = ["gh"] + args + (["--repo", repo] if repo and args[0] != "api" else [])
    print(("RUN  " if apply else "DRY  ") + " ".join(a if " " not in a else repr(a[:60]) for a in cmd))
    if apply:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            print("     ! " + (r.stderr.strip() or r.stdout.strip())[:200])
        return r.stdout.strip()
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="really create things (default: dry run)")
    ap.add_argument("--repo", help="OWNER/NAME; default: the repo of the current folder")
    ap.add_argument("--assign", nargs="*", default=[], help="ROLE=github-login, e.g. TE=alice DEV=bob QA=carol")
    ap.add_argument("--with-requirements", action="store_true", help="also one issue per SYS/HW/SW requirement")
    a = ap.parse_args()
    who = dict(x.split("=", 1) for x in a.assign)
    reqs = load_reqs()
    repo_path = a.repo or "{owner}/{repo}"

    for name, (color, desc) in LABELS.items():
        gh(["label", "create", name, "--color", color, "--description", desc, "--force"], a.apply, a.repo)
    for title, (due, goal) in SPRINTS.items():
        gh(["api", f"repos/{repo_path}/milestones", "-f", f"title={title}", "-f", f"due_on={due}T23:59:00Z",
            "-f", f"description={goal}"], a.apply, a.repo)

    if a.with_requirements:
        for r in reqs.values():
            if r["id"].split("-")[0] in ("STK", "TC"):
                continue
            body = (f"**{r['id']}** · owner {r['own']} · status {r['st']} · verify by {r['ver']}\n\n"
                    f"EN: {r['text']['en']}\n\nDE: {r['text']['de']}\n\n"
                    f"Links: {', '.join(r['links']) or '-'}\n\n"
                    "Source of truth: `requirements.json`. Change it only through a change request.")
            gh(["issue", "create", "--title", f"{r['id']}: {r['text']['en'][:70]}", "--body", body,
                "--label", f"requirement,prio:{r['pri']},role:{r['own']}"], a.apply, a.repo)

    for kid, own, sprint, en, de, links in BACKLOG:
        lines = [f"**{kid}** · sprint {sprint} · owner role {own}", "", f"EN: {en}", f"DE: {de}", "", "### Requirements"]
        for rid in links:
            r = reqs.get(rid)
            lines.append(f"- **{rid}**: {r['text']['en']}" if r else f"- {rid}")
        if not links:
            lines.append("- (none)")
        body = "\n".join(lines) + "\n\n" + DOD
        args = ["issue", "create", "--title", f"{kid}: {en}", "--body", body, "--label", f"task,role:{own}",
                "--milestone", sprint]
        if own in who:
            args += ["--assignee", who[own]]
        gh(args, a.apply, a.repo)
    if not a.apply:
        print("\nDry run only. Add --apply to create everything.")


if __name__ == "__main__":
    sys.exit(main())
