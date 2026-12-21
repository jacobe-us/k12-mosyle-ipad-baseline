# Six iPads to check

The fictional cart has 24 iPads. In [cart.json](cart.json), 18 report the restriction, four checked in without it and two haven't checked in. All six need follow-up. Counting the last two as unrestricted would overstate what we know.

1. For the four reporting a gap, compare group assignment with the cart roster. Check for a conflicting profile.
2. For the other two, locate the devices and request fresh inventory before changing scope.
3. After a pilot, check that the app is blocked and the required classroom apps still open.

Run `python tools/check_example.py` from the repo root. It checks the sample for duplicate IDs, missing devices and incorrect totals. Try changing one ID to match another and rerun it. No Mosyle connection is used.
