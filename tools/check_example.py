"""Validate the fictional example offline."""
import json
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[1] / 'examples' / 'cart.json').read_text())
roster = {f'ipad-{n}' for n in range(1, 25)}
rows = data['devices']
if len(rows) != len(roster) or {device for device, state in rows} != roster:
    raise SystemExit('Check for duplicate, missing or unexpected devices.')
counts = {state: 0 for state in ('restricted', 'gap', 'unknown')}
for device, state in rows:
    counts[state] += 1
if counts != data['counts']:
    raise SystemExit('Summary differs from the device records.')
print('Devices requiring follow-up:', counts['gap'] + counts['unknown'])
