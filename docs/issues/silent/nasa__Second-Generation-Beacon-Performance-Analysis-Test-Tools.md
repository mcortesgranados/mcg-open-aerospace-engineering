# nasa/Second-Generation-Beacon-Performance-Analysis-Test-Tools

> Status `silent` · score 1/4 · MATLAB · 5 stars · last push 2026-10-13 20:52:55

- Repository: https://github.com/nasa/Second-Generation-Beacon-Performance-Analysis-Test-Tools
- License: Not specified
- Issue tracker: open
- Guide source: none
- Screened: 2026-11-29

## Why it is silent

Four probes ran against the default branch: `CONTRIBUTING.md` (plus `.github/` and `docs/` variants), `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, and the GitHub issue flag. None of the three files exists and the README contains no imperative contribution guidance, while the issue tracker is open — hence `silent` rather than `closed`.

## What is particular here

- **No root license.** GitHub reports no license, so the default is all rights reserved: the code cannot be reused and a maintainer cannot cleanly accept your patch. A license file is a prerequisite, not a nicety.
- **Issue tracker open**, which is why this is `silent` and not `closed`: there is a channel, just no published process behind it.
- **Active** (47 days since last push).
- **No description**, so an outsider cannot tell from the listing what the project is for.

## Recommended action

File the license issue first: without a root license the repository is all rights reserved, which blocks reuse and blocks accepting contributions at all. Offer the contribution guide only as a second, smaller ask.

## Draft issue

```text
Title: No repository-level LICENSE file

`nasa/Second-Generation-Beacon-Performance-Analysis-Test-Tools` has no LICENSE at its root, so GitHub reports no license and reuse
defaults to all rights reserved. Anyone reading or forking the MATLAB code cannot
tell what they are allowed to do with it.

Could a root LICENSE be added (Apache-2.0, MIT, or NOSA 1.3 as appropriate), or —
if the release is covered by an SRA — could the terms be stated in the README?

This also gates contributions: without a license, a pull request cannot be
accepted cleanly.
```

## What was not checked

- The git tree (so a license living in a subdirectory is invisible here),
- the pull-request history (whether outside contributors are actually merged),
- the funding line (whether SPD-41a binds this repository at all).

Treat this as a screening document. Confirm those three points before filing.
