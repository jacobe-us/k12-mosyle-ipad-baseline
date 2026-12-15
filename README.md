# K-12 Mosyle iPad Baseline

A sanitized, reusable baseline for documenting and hardening **school-owned, shared iPads** managed in **Mosyle Manager** (written for the Free tier, with Premium-only items marked).

It comes from a real review of a small K-8 school's Mosyle tenant. All school names, network addresses, hostnames, device serials, people and secrets have been removed or replaced with placeholders.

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
2. Fill it in from the Mosyle console (Management → each profile type, My School → Basic Setup).
3. Compare against the baseline docs and `checklists/audit-checklist.md`.
4. Record changes in the school's `CHANGELOG.md`.

## Never commit

Wi-Fi passwords, Apple School/Business Manager tokens, APNs certificates, Apps and Books (VPP) tokens, admin credentials, Activation Lock bypass codes, internal IPs and hostnames, device serials, and student or staff names. Use placeholders like `<WIFI_PSK>` and `<FILTER_DNS_IP>`.

## Frameworks referenced

CIS Apple iPadOS Benchmark (Level 1, Institutionally Owned), CIS Critical Security Controls v8, CIPA, FERPA, COPPA, Minnesota Statutes 13.32 (student data privacy), NIST SP 800-88.

> Not legal advice. Have school administration or counsel confirm compliance decisions.

## License

MIT
