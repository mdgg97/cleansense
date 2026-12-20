import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "firmware"))

import csv
import re

_rows = []
_ids = re.compile(r"\b(?:TC|SYS|SW[ABCI]|STK|HW)-\d+\b")


def pytest_runtest_logreport(report):
    """Writes build/traceability.csv: test -> verified requirement IDs -> result."""
    if report.when != "call":
        return
    import importlib
    mod, _, name = report.nodeid.partition("::")
    try:
        m = importlib.import_module(os.path.splitext(os.path.basename(mod))[0])
        doc = getattr(m, name).__doc__ or ""
    except Exception:
        doc = ""
    _rows.append((name, " ".join(_ids.findall(doc)), report.outcome))


def pytest_sessionfinish(session, exitstatus):
    out = os.path.join(os.path.dirname(__file__), "..", "build")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "traceability.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["test", "requirements", "result"])
        w.writerows(_rows)
