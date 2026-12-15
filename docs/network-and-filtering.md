# Network and Filtering

## Wi-Fi profile

| Setting | Recommendation |
|---|---|
| Assignment | **All groups**, so erased or new iPads rejoin automatically (needed for Return to Service) |
| Security | WPA2/WPA3 Personal at minimum; 802.1X with device certificates where available |
| PSK | `<WIFI_PSK>` kept in a password vault. Rotate on a schedule and after staff turnover |
| Auto Join | On |
| Return to Service | On (iPadOS 17+) |
| Segmentation | Student SSID/VLAN separate from staff, admin and server networks |
| Lock WiFi | Consider for student groups once Wi-Fi is fully MDM-delivered (only MDM networks can be joined) |

## DNS filtering (CIPA)

If the school receives E-Rate, CIPA requires a technology protection measure for minors. A network filter alone only covers on-site traffic.

| Setting | Recommendation |
|---|---|
| DNS Settings profile | Point to the school's filter (`<FILTER_DNS_IP>` or `<FILTER_DNS_HOSTNAME>`) |
| Fallback servers | **Never** add a public resolver such as `8.8.8.8`. It's an unfiltered bypass |
| Protocol | DoH or DoT with a **hostname** that matches the filter's TLS certificate |
| Prohibit disablement | On (supervised) |
| Assignment | All student groups, after testing on the test group |

## Web filter profile (floor)

- Use **"Built-in: Limit Adult Content"** as a minimum for student groups, especially if the DNS filter isn't reachable off-site.
- Domain blocklists (for example, a social media list) are fine for targeted blocks but aren't a substitute for a filter.
- Web filter profiles are exclusive. Only one can be installed on a device at a time, so plan one per audience.

## Printing

AirPrint profile with `ipps://<PRINTER_HOST>/ipp/print`, assigned to staff groups.
