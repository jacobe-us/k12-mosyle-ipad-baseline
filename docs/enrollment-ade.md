# Enrollment (Automated Device Enrollment)

## Apple connections — track renewal dates

| Item | Renewal | Notes |
|---|---|---|
| APNs push certificate | Yearly | **Renew with the same Apple Account** every time. A different account breaks MDM for every device. Use a shared IT mailbox with limited access |
| Apple School/Business Manager server token | Yearly | Download from ASM/ABM and upload to Mosyle |
| Apps and Books (VPP) token | Yearly | |

Put reminders on the calendar about 30 days before each expiry.

## ADE profile settings (shared student iPads)

| Setting | Recommendation |
|---|---|
| Device type | Devices for Shared Device Groups |
| Supervise | On |
| Prevent MDM removal | On |
| Allow pairing with a Mac | **Off** for student devices |
| User-initiated Activation Lock | Off (Mosyle escrows bypass codes on supervised devices) |
| Minimum OS required | Set it (for example, current major version minus one) |
| Return to Service retry (iPadOS 27+) | On |
| Default profile for new devices | On |

## Setup Assistant panes

Skip the panes that don't make sense for shared school devices: Apple Account, passcode (students), Touch ID/Face ID, Apple Pay, Siri, restore from backup, device-to-device migration, Screen Time, analytics, Terms and Conditions, iMessage/FaceTime, Apple Intelligence, age-assurance panes, Appearance.

**Location Services:** see the Minnesota note in [apps-and-privacy.md](apps-and-privacy.md). Location may be needed for Lost Mode, but routine tracking is restricted.

## Other enrollment methods

Apple Configurator 2 and manual (Safari) enrollment can leave devices **unsupervised or removable**. Check the dashboard's "Not supervised" count and re-enroll those devices through ADE.
