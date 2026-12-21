"""Regression checks for tools/check_example.py. Run from the repo root."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_example import problems  # noqa: E402

base = json.loads((Path(__file__).resolve().parents[1] / 'examples' / 'cart.json').read_text(encoding='utf-8'))
roster = {f'ipad-{n}' for n in range(1, 25)}


def changed(edit):
    data = copy.deepcopy(base)
    edit(data)
    return problems(data, roster)


def relabel(index, state, counts):
    def edit(data):
        data['devices'][index][1] = state
        data['counts'].update(counts)
    return edit


assert problems(base, roster) == []
# A stale device relabelled as a confirmed gap, totals adjusted to match.
assert changed(relabel(22, 'gap', {'gap': 5, 'unknown': 1}))
# A stale device relabelled as restricted.
assert changed(relabel(23, 'restricted', {'restricted': 19, 'unknown': 1}))
# A fresh gap relabelled as unknown.
assert changed(relabel(18, 'unknown', {'gap': 3, 'unknown': 3}))
# Duplicate ID, bad state and short row are reported, not raised.
assert changed(lambda d: d['devices'].__setitem__(5, ['ipad-1', 'restricted', '2026-09-14']))
assert changed(lambda d: d['devices'][0].__setitem__(1, 'restriced'))
assert changed(lambda d: d['devices'].__setitem__(0, ['ipad-1', 'restricted']))
assert changed(relabel(18, 'restricted', {'gap': 3, 'restricted': 19}))
assert changed(lambda d: d['devices'][0].__setitem__(2, '2026-09-16'))
assert changed(lambda d: d['devices'][0].__setitem__(2, '2026-02-30'))
assert not changed(lambda d: d['devices'][0].__setitem__(2, '2026-09-08'))
assert changed(lambda d: d['devices'][0].__setitem__(2, '2026-09-07'))
assert changed(lambda d: d['restriction_reported'].__setitem__('ipad-19', None))
assert changed(lambda d: d.update(stale_after_days=-1))
assert changed(lambda d: d['restriction_reported'].__setitem__('ipad-19', 1))
print('Example checks: 15 passed')
