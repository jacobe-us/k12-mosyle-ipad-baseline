# K-12 Mosyle iPad Baseline

One of the first things I check in Mosyle is what happens when I enroll another iPad. Does it pick up the right restrictions, Wi-Fi and apps, or do I have to go back and add it to each profile by hand?

I put this together after reviewing a K–8 school's shared iPads. The examples use Mosyle Manager Free. I've marked the items that require Premium and replaced school-specific details with examples or placeholders.

## Where I'd start

On a spare iPad, compare the [enrollment settings](docs/enrollment-ade.md) with Apple's [Automated Device Enrollment guide](https://support.apple.com/guide/deployment/automated-device-enrollment-dep73069dd57/web). Then check the device itself. If a restriction is missing, confirm the group assignment and check [Apple's restrictions table](https://support.apple.com/guide/deployment/restrictions-for-supervised-devices-dep6b5ae23e9/1/web/1.0) for supervision and OS requirements before changing the entire group's profile.

## Choose a task

| Task | Guide | What to record privately |
|---|---|---|
| Prepare, reassign or retire an iPad | [Device lifecycle](checklists/lifecycle.md) | Assignment, test results and custody |
| Review an existing fleet | [Audit checklist](checklists/audit-checklist.md) and [worked assessment](docs/assessment.md) | Coverage, exceptions and owner |
| Investigate a failed deployment | [Troubleshooting](docs/troubleshooting.md) | Last check-in, assignment and device behavior |
| Plan Apple service renewals | [Renewal register](checklists/renewals.md) | Owner, expiry and successful service check |

For network-side checks, compare the device's actual network with the [UniFi example](https://github.com/jacobe-us/k12-unifi-network-reference/blob/main/example-school/03-wifi.md).

## What's here

| Path | Purpose |
|---|---|
| [docs/baseline-overview.md](docs/baseline-overview.md) | Recommended group structure and a profile-per-group design |
| [docs/student-restrictions.md](docs/student-restrictions.md) | Baseline restrictions for student shared iPads |
| [docs/staff-restrictions.md](docs/staff-restrictions.md) | Baseline restrictions and passcode policy for staff iPads |
| [docs/network-and-filtering.md](docs/network-and-filtering.md) | Wi-Fi, DNS filtering and web filter guidance (CIPA) |
| [docs/enrollment-ade.md](docs/enrollment-ade.md) | Automated Device Enrollment profile settings and renewals |
| [docs/apps-and-privacy.md](docs/apps-and-privacy.md) | App governance, COPPA/FERPA, and Minnesota student data privacy notes |
| [docs/common-findings.md](docs/common-findings.md) | Typical problems found in small-school Mosyle tenants |
| [checklists/audit-checklist.md](checklists/audit-checklist.md) | Checklist for an annual review |
| [template/](template/) | Blank documentation template to copy for each school |

## How to use it

1. Copy `template/` into a **private** repo, one folder per school.
2. Record the current assignments in Mosyle under Management and the Apple connections under My School → Basic Setup.
3. Work through the [audit checklist](checklists/audit-checklist.md). Mark anything you couldn’t confirm for follow-up.
4. Record changes in the school's `CHANGELOG.md`.

## Never commit

Wi-Fi passwords, Apple School/Business Manager tokens, APNs certificates, Apps and Books (VPP) tokens, admin credentials, Activation Lock bypass codes, internal IPs and hostnames, device serials, and student or staff names. Use placeholders like `<WIFI_PSK>` and `<FILTER_DNS_IP>`.

## Frameworks referenced

[CIS Apple mobile device benchmarks](https://www.cisecurity.org/benchmark/apple_ios) (Level 1, Institutionally Owned), [CIS Critical Security Controls v8.1](https://www.cisecurity.org/controls/v8-1), CIPA, FERPA, COPPA, Minnesota Statutes 13.32 (student data privacy), NIST SP 800-88.

> Not legal advice. Have school administration or counsel confirm compliance decisions.

## License

MIT

## Why I check the cart roster first

A teacher says six iPads on a cart can still open an app. I’d start by comparing the cart roster with the devices that actually got the restriction. A device that hasn’t checked in needs a separate follow-up.

[Try the sample checks](examples/README.md) with `python tools/check_example.py`. The data is fictional.
