"""Put the consolidated tables back in numeric order (1..5).

Successive inserts left them as 5, 4, 1, 2, 3. The blocks are self-contained, so
slicing on the headings and re-emitting in order is safer than moving each one by
hand.
"""

import re
from pathlib import Path

path = Path("src/pages/StatsPage.tsx")
lines = path.read_text(encoding="utf-8").split("\n")

starts = [i for i, l in enumerate(lines) if l.startswith('      <h2 className="sub">Consolidated table')]
if len(starts) != 5:
    raise SystemExit(f"expected 5 table headings, found {len(starts)}")
note = next(i for i, l in enumerate(lines) if l.startswith('      <p className="note">'))

blocks = []
for k, start in enumerate(starts):
    end = starts[k + 1] if k + 1 < len(starts) else note
    heading = lines[start]
    number = int(re.search(r"table (\d+)", heading).group(1))
    blocks.append((number, lines[start:end]))

blocks.sort(key=lambda b: b[0])
order = [n for n, _ in blocks]

rebuilt = lines[: starts[0]] + [l for _, block in blocks for l in block] + lines[note:]
path.write_text("\n".join(rebuilt), encoding="utf-8")

print("order now:", order)
for n, block in blocks:
    print(f"  table {n}: {len(block)} lines, starts '{block[0].strip()[:60]}'")
