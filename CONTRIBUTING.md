# Contributing / Mitarbeit

One repository, one branch per task, pull requests into `main`. / Ein Repository, ein Branch pro Aufgabe, Pull Requests nach `main`.

1. Pick an issue of the current sprint and assign yourself. / Issue aus dem aktuellen Sprint nehmen und sich zuweisen.
2. `git switch -c feature/K6-usage-sm` (issue number + short name).
3. Small commits, requirement ID first: `SWA-3: add LEAVING state`.
4. `python -m pytest -q` before every push. / vor jedem Push.
5. Open a pull request with `Closes #<issue>`; the template asks for requirements and tests.
6. One approval from another team member + green CI → squash merge. The developer merges to `main`.
7. Reviews within 24 hours. Comment on the code, not the person. / Reviews innerhalb von 24 Stunden.

Changes to an approved requirement go through a *Change request* issue first. / Änderungen an freigegebenen Anforderungen nur über einen Change Request.

Full workflow with diagrams: [docs/WORKFLOW.md](docs/WORKFLOW.md).

First setup of labels, milestones and issues: `python tools/github_setup.py` (see the file header).
