# nasa/Baseball-Avoidance-Multirotor-BAM

> Status `silent` · score 1/4 · C++ · 6 stars · last push 2026-01-21 20:51:03

- Repository: https://github.com/nasa/Baseball-Avoidance-Multirotor-BAM
- License: Other
- Issue tracker: open
- Guide source: none
- Screened: 2026-11-29

## Why it is silent

Four probes ran against the default branch: `CONTRIBUTING.md` (plus `.github/` and `docs/` variants), `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, and the GitHub issue flag. None of the three files exists and the README contains no imperative contribution guidance, while the issue tracker is open — hence `silent` rather than `closed`.

## What is particular here

- **License file present but unclassified** (GitHub reports Other). A file exists but its terms could not be identified, so reuse is neither clearly permitted nor clearly forbidden — read it before touching the code.
- **Issue tracker open**, which is why this is `silent` and not `closed`: there is a channel, just no published process behind it.
- **Active** (304 days since last push).
- **No description**, so an outsider cannot tell from the listing what the project is for.

## Recommended action

Offer a contribution guide. The license already permits reuse, so the only missing piece is the process; a short PR is the natural form.

## Draft issue

```text
Title: Would you accept a short CONTRIBUTING.md?

`nasa/Baseball-Avoidance-Multirotor-BAM` is licensed (Other) and the issue tracker is open, but there is no
CONTRIBUTING.md or CODE_OF_CONDUCT.md, so it is not obvious whether outside pull
requests are welcome or what a review looks like.

I can draft a short CONTRIBUTING.md (fork, branch, PR, what you look for in a
review) and, if useful, a CODE_OF_CONDUCT.md, and send it as a PR so you can
accept, edit or decline.

If the answer is "no external contributions", a single line in the README saying
so would be just as useful — it saves people the guesswork. (6 stars, C++.)
```

## What was not checked

- The git tree (so a license living in a subdirectory is invisible here),
- the pull-request history (whether outside contributors are actually merged),
- the funding line (whether SPD-41a binds this repository at all).

Treat this as a screening document. Confirm those three points before filing.
