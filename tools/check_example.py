"""Check the fictional cart against a dated snapshot, without contacting Mosyle."""
import json
import sys
from datetime import date
from pathlib import Path

STATES = ('restricted', 'gap', 'unknown')


def parse_date(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError('Use YYYY-MM-DD.')
    return parsed


def problems(data, roster):
    if not isinstance(data, dict):
        return ['Expected a cart record.']
    try:
        as_of = parse_date(data.get('as_of'))
    except (TypeError, ValueError):
        return ['Use YYYY-MM-DD for the review date.']
    max_age = data.get('stale_after_days')
    if type(max_age) is not int or max_age < 0:
        return ['Set the inventory cutoff to a nonnegative number of whole days.']
    rows = data.get('devices')
    if not isinstance(rows, list) or any(
        not isinstance(row, list) or len(row) != 3 or not isinstance(row[0], str)
        for row in rows
    ):
        return ['Each device needs an ID, a state and a last inventory date or null.']
    if len(rows) != len(roster) or {row[0] for row in rows} != roster:
        return ['Check for duplicate, missing or unexpected devices.']
    evidence = data.get('restriction_reported')
    if not isinstance(evidence, dict) or set(evidence) != roster:
        return ['Each roster ID needs a restriction observation or null.']
    found = []
    counts = dict.fromkeys(STATES, 0)
    for device, state, seen in rows:
        result = evidence[device]
        if result is not None and type(result) is not bool:
            found.append(f'{device}: use true, false or null for the restriction.')
            continue
        try:
            age = None if seen is None else (as_of - parse_date(seen)).days
        except (TypeError, ValueError):
            found.append(f'{device}: invalid inventory date.')
            continue
        if age is not None and age < 0:
            found.append(f'{device}: inventory is dated after the review.')
            continue
        expected = 'unknown'
        if age is not None and age <= max_age and result is not None:
            expected = 'restricted' if result else 'gap'
        if state != expected:
            found.append(f'{device}: inventory and restriction evidence indicate {expected}.')
        counts[expected] += 1
    if counts != data.get('counts') or any(type(v) is not int for v in data['counts'].values()):
        found.append('Summary differs from the device records.')
    return found


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1] / 'examples' / 'cart.json'
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (ValueError, OSError) as exc:
        sys.exit(f'Cannot read cart.json: {exc}')
    errors = problems(data, {f'ipad-{n}' for n in range(1, 25)})
    if errors:
        sys.exit('\n'.join(errors))
    print('Devices requiring follow-up:', data['counts']['gap'] + data['counts']['unknown'])
