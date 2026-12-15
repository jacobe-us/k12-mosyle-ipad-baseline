# Annual Mosyle iPad Audit Checklist

## Apple connections
- [ ] APNs certificate valid; expiry recorded; renewed with the same Apple Account
- [ ] ASM/ABM server token valid; expiry recorded
- [ ] Apps and Books (VPP) token valid; license counts OK

## Enrollment
- [ ] Every device enrolled through ADE and supervised (dashboard "Not supervised" = 0)
- [ ] ADE profile: MDM removal blocked, Mac pairing off for students, minimum OS set
- [ ] Setup Assistant panes reviewed for new iPadOS releases

## Scoping
- [ ] Every profile assigned to groups, not individual devices
- [ ] Every device in exactly one shared group
- [ ] No empty groups or orphaned profiles

## Security baseline
- [ ] Student restrictions match [student-restrictions.md](../docs/student-restrictions.md)
- [ ] Staff passcode and restrictions match [staff-restrictions.md](../docs/staff-restrictions.md)
- [ ] Software Update profile in place; devices within one major version of current
- [ ] Unsupported-OS devices listed in the replacement plan

## Network and filtering
- [ ] Wi-Fi profile on all groups; PSK rotated within policy
- [ ] DNS filter on all student groups; no public fallback resolver
- [ ] Web filter floor on student groups
- [ ] Off-site filtering tested

## Apps and privacy
- [ ] Approved-app register current; DPAs on file for student apps
- [ ] Student allowlists contain only approved apps
- [ ] AUP or device agreement gives advance notice of filtering, logging and any monitoring (MN 13.32)
- [ ] Lost Mode / location access procedure documented

## Inventory and admin
- [ ] Asset tags filled in; naming convention followed
- [ ] Devices not seen in 90+ days investigated
- [ ] Admin accounts reviewed; named accounts only; MFA on
- [ ] Documentation and CHANGELOG updated
