# Staff Baseline

Staff iPads reach email, drives and classroom tools that hold **student education records (FERPA)**, so they need a passcode and data-flow controls even if they're less locked down than student devices.

## Passcode profile

| Setting | Value |
|---|---|
| Require passcode | On |
| Minimum length | 6 digits; disallow simple values |
| Auto-lock | 5 minutes or less |
| Grace period | Immediately |
| Max failed attempts | 10 |

## Restrictions

| Restriction | Notes |
|---|---|
| Erase All Content and Settings | Block |
| Manual installation of configuration profiles | Block |
| Trusting new enterprise app authors | Block |
| Documents from managed apps → unmanaged apps (managed open-in) | Block, so school data stays in managed apps |
| iCloud Backup, Drive, Photos, Keychain, app sync | Block |
| Find My / Find My Friends | Block (device location goes through MDM Lost Mode only) |
| VPN creation by unmanaged apps | Block |
| Nearby Device Setup, NFC, Apple personalized ads | Block |
| Automatic date & time | Force on |
| Touch ID/Face ID modification | **Allow** if staff use biometrics to unlock. It makes a strong passcode easier to live with |
| App Store | Prefer deploying apps through MDM. If allowed, managed open-in limits data leakage |

> **Changing an existing profile:** Mosyle Free can't duplicate profiles. Build a new profile by hand, test it, then swap group assignments in one change. Never leave both assigned, because the most restrictive value wins.
