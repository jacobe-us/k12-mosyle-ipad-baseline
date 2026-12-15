# Student Restrictions Baseline (shared iPads)

Supervised devices, application time Fulltime (24x7), assigned to all student groups.

## Restrict

| Category | Restriction | Why |
|---|---|---|
| Device integrity | Erase All Content and Settings | Prevents students wiping devices |
| | Manual installation of configuration profiles | CIS: blocks profile-based bypasses |
| | Trusting new enterprise app authors | CIS |
| | Modifying account settings, device name, passcode, wallpaper | Keeps shared devices consistent |
| | Modifying Touch ID/Face ID | Shared devices |
| | Pairing with a Mac/PC (ADE "Allow iPads to connect to a Mac" **off**) | CIS: stops data copying and untrusted pairing |
| | USB accessories while locked | CIS |
| Apps | App Store installation, removal of apps, removal of system apps | Apps come from MDM only |
| | VPN creation by unmanaged apps | Stops filter bypass |
| Communication | iMessage, FaceTime | Unmonitored communication on shared devices |
| | AirDrop (or force AirDrop as unmanaged) | Unsupervised file sharing |
| | Nearby Device Setup / data transfer | |
| iCloud | iCloud Backup, Drive, Photos, Keychain, app sync, shared albums | Student data stays in the school's productivity suite |
| Siri and search | Siri web queries, Spotlight web search, Siri on Lock Screen | Unfiltered search paths |
| Content | Explicit books, media and music, News, Game Center (multiplayer, friends) | Age appropriateness |
| AI (iPadOS 18+) | External intelligence integrations, Writing Tools, Image Playground, Genmoji | COPPA and age appropriateness, data leaving the device. Allow only if approved |
| Passwords | Password AutoFill, password sharing | Shared devices |
| Lock Screen | Control Center, notifications, Today View | |

## Force on

| Setting | Why |
|---|---|
| Automatic date & time | Certificate validation and filter reliability |
| Siri profanity filter (if Siri is allowed) | |

## Pair with

- **Allowed Apps (allowlist)** for each group: only approved apps are visible.
- **DNS filter + web filter floor:** see [network-and-filtering.md](network-and-filtering.md).
- **Home Screen Layout** (optional) for younger grades.
