"""Single source of truth: requirements.json
Generates docs/REQUIREMENTS.md and tools/alm/index.html (the ALM web tool).
Usage:  python tools/build_docs.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
req = json.load(open(os.path.join(ROOT, "requirements.json"), encoding="utf-8"))

# --- ALM tool ---
tpl = open(os.path.join(ROOT, "tools", "alm", "template.html"), encoding="utf-8").read()
data = json.dumps(req, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(ROOT, "tools", "alm", "index.html"), "w", encoding="utf-8").write(tpl.replace("__REQ__", data))

# --- Markdown ---
MODS = [("STK", "Stakeholder requirements", "Stakeholder-Anforderungen"),
        ("SYS", "System requirements", "Systemanforderungen"),
        ("HW", "Hardware & interfaces", "Hardware & Schnittstellen"),
        ("SWA", "Software A: usage.py", "Software A: usage.py"),
        ("SWB", "Software B: temp_ui.py", "Software B: temp_ui.py"),
        ("SWC", "Software C: drain.py", "Software C: drain.py"),
        ("SWI", "Software integration", "Software-Integration"),
        ("ARC", "Architecture, languages, toolchain", "Architektur, Sprachen, Toolchain"),
        ("BLE", "Connectivity: Bluetooth LE", "Konnektivität: Bluetooth LE"),
        ("SEC", "Security (Cyber Resilience Act)", "Security (Cyber Resilience Act)"),
        ("ML", "Edge machine learning", "Edge Machine Learning"),
        ("TC", "Test cases", "Testfälle")]
OWN = {"TE": "Test Engineer", "DEV": "Developer", "QA": "QA Engineer", "Team": "Team"}
incoming = {}
for r in req:
    for l in r["links"]:
        incoming.setdefault(l, []).append(r["id"])

md = ["# Requirements / Anforderungen", "",
      "> Generated from `requirements.json` by `tools/build_docs.py`. Do not edit by hand.",
      "> Generiert aus `requirements.json` mit `tools/build_docs.py`. Nicht von Hand bearbeiten.", "",
      "Baseline **BL-0.1** · 16.12.2026 · %d objects" % len(req), ""]
for k, en, de in MODS:
    rows = [r for r in req if r["id"].split("-")[0] == k]
    md += ["## %s / %s" % (en, de), "",
           "| ID | Requirement (EN) | Anforderung (DE) | Prio | Owner | Status | Verif. | Links → | ← Linked from |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["id"], r["text"]["en"].replace("|", "\\|"), r["text"]["de"].replace("|", "\\|"), r["pri"], OWN[r["own"]],
            r["st"], r["ver"], " ".join(r["links"]), " ".join(incoming.get(r["id"], [])) or "—"))
    md.append("")
gaps = [r["id"] for r in req if not r["id"].startswith("TC") and r["id"] not in incoming]
md += ["## Coverage gaps / Abdeckungslücken", "", ", ".join(gaps) if gaps else "None / Keine", ""]
open(os.path.join(ROOT, "docs", "REQUIREMENTS.md"), "w", encoding="utf-8").write("\n".join(md))
print("ok: %d requirements, gaps: %s" % (len(req), gaps or "none"))
