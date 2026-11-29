# nasa/COTS-Star-Tracker

> Status `silent` · score 1/4 · Python · 128 stars · last push 2026-11-27 03:51:12

- Repository: https://github.com/nasa/COTS-Star-Tracker
- License: BSD 3-Clause "New" or "Revised" License
- Issue tracker: open
- Guide source: none
- Screened: 2026-11-29

## Why it is silent

Four probes ran against the default branch: `CONTRIBUTING.md` (plus `.github/` and `docs/` variants), `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, and the GitHub issue flag. None of the three files exists and the README contains no imperative contribution guidance, while the issue tracker is open — hence `silent` rather than `closed`.

## What is particular here

- **License present** (BSD 3-Clause "New" or "Revised" License) — reuse is permitted under those terms, so the gap is procedural rather than legal.
- **Issue tracker open**, which is why this is `silent` and not `closed`: there is a channel, just no published process behind it.
- **Very active** (3 days since last push) — an issue filed now will be seen.
- **No description**, so an outsider cannot tell from the listing what the project is for.

## Recommended action

Offer a contribution guide. The license already permits reuse, so the only missing piece is the process; a short PR is the natural form.

## Draft issue

```text
Title: Would you accept a short CONTRIBUTING.md?

`nasa/COTS-Star-Tracker` is licensed (BSD 3-Clause "New" or "Revised" License) and the issue tracker is open, but there is no
CONTRIBUTING.md or CODE_OF_CONDUCT.md, so it is not obvious whether outside pull
requests are welcome or what a review looks like.

I can draft a short CONTRIBUTING.md (fork, branch, PR, what you look for in a
review) and, if useful, a CODE_OF_CONDUCT.md, and send it as a PR so you can
accept, edit or decline.

If the answer is "no external contributions", a single line in the README saying
so would be just as useful — it saves people the guesswork. (128 stars, Python.)
```

## What was not checked

- The git tree (so a license living in a subdirectory is invisible here),
- the pull-request history (whether outside contributors are actually merged),
- the funding line (whether SPD-41a binds this repository at all).

Treat this as a screening document. Confirm those three points before filing.
