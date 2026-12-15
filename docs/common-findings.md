# Common Findings in Small-School Mosyle Tenants

From a real review of a ~50-iPad K-8 tenant on Mosyle Free. Details are generalized.

| # | Finding | Risk | Fix |
|---|---|---|---|
| 1 | Main student restrictions assigned to hand-picked devices (about 45% of iPads) | New and re-enrolled devices get no restrictions | Assign to groups |
| 2 | Wi-Fi and DNS-filter profiles only on one test device | iPads don't rejoin Wi-Fi after erase; no off-site filtering | Roll out to all groups after testing |
| 3 | Public resolver (`8.8.8.8`) listed as a second DNS server | Filter bypass | Remove it; use a second filtered resolver |
| 4 | About half the fleet on iPadOS 9–12 | No security updates, current apps won't run | Replacement plan; retire devices |
| 5 | About a third of devices hadn't checked in for a year or more | Inaccurate inventory and alerts | Retire or remove them |
| 6 | No passcode on staff iPads with access to student records | FERPA exposure if lost | Staff passcode profile |
| 7 | Front-office apps allowed on student iPads through a shared allowlist | Inappropriate apps for students | Separate allowlists |
| 8 | No Software Update profile; no minimum enrollment OS | Patch lag | Add both |
| 9 | ADE allows pairing with a Mac on student devices | Data copying, untrusted host | Turn off |
| 10 | Location Services pane not skipped, most devices have Location off | Lost Mode less useful, and routine tracking is restricted in MN anyway | Decide policy first, then configure |
| 11 | Empty groups, sample users, typos, inconsistent profile names | Confusion, errors | Housekeeping and a naming convention |
| 12 | Profiles can't be duplicated on Free | Risky in-place edits | Build new profiles by hand, test, then swap assignments |
