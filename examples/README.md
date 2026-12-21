# Six iPads to check

The fictional cart has 24 iPads. In [cart.json](cart.json), 18 report the restriction, four checked in without it and two haven't checked in. All six need follow-up. Counting the last two as unrestricted would overstate what we know.

1. For the four reporting a gap, compare group assignment with the cart roster. Check for a conflicting profile.
2. For the other two, locate the devices and request fresh inventory before changing scope.
3. After a pilot, check that the app is blocked and the required classroom apps still open.

Run `python tools/check_example.py` from the repo root. It checks the sample for duplicate IDs, missing devices and incorrect totals. Only inventory from the last seven days can confirm a restriction or a gap. Older or missing inventory must be recorded as unknown. Try changing one ID to match another and rerun it. No Mosyle connection is used.

Each row lists the iPad, the assessment and the inventory date. Compare the assessment against the separate `restriction_reported` entry for that iPad. True means the restriction was present, false means it was missing and null means there was no usable observation. Even a recent check-in leaves the result unknown if the restriction wasn't reported.

The seven-day cutoff is a choice for this example. A record exactly seven days old counts as current. The script checks consistency within the sample. It can't verify the source data or whether the app actually opens. Run `python tools/test_check_example.py` to try the failure cases.
