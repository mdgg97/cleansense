## What / Was
<!-- One or two sentences. Closes #<issue> -->

Closes #

## Requirements / Anforderungen
<!-- e.g. SWA-3, SWA-5 -->

## How tested / Wie getestet
- [ ] `pytest` green locally / lokal grün
- [ ] New or changed test linked to the requirement (docstring `TC-xx -> IDs`)
- [ ] HIL on the real board (if hardware changed) / am echten Board

## Checklist
- [ ] Commit messages start with the requirement ID (`SWA-3: ...`)
- [ ] No `sleep()` in modules, `poll()` stays under 30 ms
- [ ] `requirements.json` status updated
