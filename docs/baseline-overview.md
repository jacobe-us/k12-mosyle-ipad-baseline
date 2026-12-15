# Baseline Overview

## Design principles

1. **Assign every profile to groups, never to hand-picked devices.** New and re-enrolled iPads then inherit the right configuration automatically.
2. **One audience, one profile per type.** For example, one student restrictions profile, one staff restrictions profile. Restrictions stack, and iPadOS applies the most restrictive value, so overlapping profiles cause confusing results.
3. **Supervise everything through Automated Device Enrollment (ADE).** Most useful restrictions need supervision.
4. **Test on a dedicated test group first**, then roll out one group at a time.
5. **Name things consistently:** `<SCHOOL> - <Type> - <Audience>`, for example `SCH - Restrictions - Students`.

## Recommended shared device groups

| Group | Audience | Notes |
|---|---|---|
| `Students - Classroom` | General classroom carts | Main student baseline |
| `Students - Specials` (Art, Music, etc.) | Subject carts | Student baseline plus subject allowlist |
| `Students - SPED` | Special education | Student baseline with accessibility adjustments |
| `Staff` | Teacher and staff iPads | Staff baseline plus passcode |
| `Front Office` | Office/kiosk iPads | Staff baseline, own allowlist |
| `Test` | 1–2 IT test devices | Gets every new profile first |

## Profile-by-group matrix (target state)

| Profile | Classroom | Specials | SPED | Staff | Front Office | Test |
|---|---|---|---|---|---|---|
| Restrictions — Students | ✔ | ✔ | ✔* | | | ✔ |
| Restrictions — Staff | | | | ✔ | ✔ | |
| Passcode — Staff | | | | ✔ | ✔ | |
| Allowed Apps — group-specific | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| Wi-Fi | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| DNS filter | ✔ | ✔ | ✔ | optional | optional | ✔ |
| Web filter (floor) | ✔ | ✔ | ✔ | | | ✔ |
| Software Update | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| Wallpaper / Web Clips | ✔ | ✔ | ✔ | optional | optional | |

\* Use a SPED variant only if accommodations require it, and assign it to the whole SPED group.
