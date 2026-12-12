# Lab Analysis: Assets, Network, STRIDE and Risk

Project 25 - End-to-End Cyber Defense Lab (Semester III). All work was done only inside the isolated Host-only lab (192.168.75.0/24). Every entry is marked as **Verified** (seen in real command output or capture) or **Planned / Not verified**.

## 1. IP and subnet plan

| Device | Role | IP address | Verified how |
|---|---|---|---|
| Kali Linux VM | Analyst machine + local test service | 192.168.75.128/24 (DHCP-assigned, may change) | `ip a show eth0` |
| Windows 11 host (VMware Host-only adapter) | Host-side lab interface | 192.168.75.1 | ARP reply: 00:50:56:c0:00:01 |
| Unknown lab device | Seen in ARP in an early capture; role not confirmed (possibly VMware DHCP) | 192.168.75.254 | ARP only; **not verified** |

- Subnet: 192.168.75.0/24 (host-only, no default route, no internet path).
- Isolation proof: `ip route` shows no `default via` line, and `ping 8.8.8.8` returns "Network is unreachable".
- The project uses **one VM**. The HTTP service is a local test service on Kali, not a second VM.

## 2. Asset inventory

| Asset | Type | Owner | Data held | C | I | A |
|---|---|---|---|---|---|---|
| Kali Linux VM | Virtual machine | Student | Tools, scripts, captures, notes | High | High | Medium |
| HTTP test service (port 8080) | Local service (Python `http.server`) | Student | Static test page only | Low | Medium | Medium |
| `port_checker.py` | Security script | Student | Source code, scan logic | Low | High | Low |
| `baseline.pcap`, `twodevice.pcap`, `scan_test.pcap` | Packet captures | Student | Lab traffic, IPs, MAC addresses | Medium | High | Low |
| Windows 11 host | Physical laptop / hypervisor host | Student | Personal files, VM files | High | High | High |
| GitHub repository | Public cloud repo | Student | Docs, scripts, screenshots | Low | High | Medium |

C = Confidentiality, I = Integrity, A = Availability. Ratings are the team's own judgement for this lab.

## 3. Ports, services and communication paths

| Item | Detail | Status |
|---|---|---|
| Kali listening ports before the test service | None (`ss -tulnp` was empty) | Verified |
| Kali listening ports after the test service | 8080/tcp, `python3`, bound to 192.168.75.128 | Verified |
| Banner | `SimpleHTTP/0.6 Python/3.14.7` | Verified in the capture |
| Ports checked by `port_checker.py` | 21, 22, 23, 80, 443, 445, 3389, 8080 | Script source |
| Kali to itself (loopback) | HTTP GET / and 200 OK, 5 pairs, client curl | Verified in the capture |
| Kali to 192.168.75.1 | ARP (answered), ICMP echo (no reply seen), DNS queries (no reply seen) | Verified in the capture |
| Windows (192.168.75.1) to Kali HTTP | 5 `GET /` (200 OK) + 5 `GET /favicon.ico` (404), browser Chrome/158 on Windows; `twodevice.pcap` | Verified |

## 4. Baseline capture summary

`baseline.pcap`: 91 frames, 55.067 seconds, captured on `any` with Dumpcap (Wireshark) 4.6.6.

| Protocol | Frames | Note |
|---|---|---|
| IPv4 | 89 | |
| TCP | 60 | HTTP (10 frames) is carried inside TCP |
| UDP | 24 | All DNS |
| DNS | 24 | |
| HTTP | 10 | 5 requests + 5 responses; do not add to the total |
| ICMP | 5 | Echo requests |
| ARP | 2 | |

In `baseline.pcap` the HTTP traffic is **loopback** (192.168.75.128 to itself). Two-device HTTP is shown separately in `twodevice.pcap` (below).
The raw PCAP is **not published** pending a privacy review.

### Second capture: two-device HTTP (`twodevice.pcap`)

- 145 packets, captured on `eth0` for 45 seconds while a Windows browser loaded `http://192.168.75.128:8080`.
- Top conversation: 192.168.75.128 and 192.168.75.1, 119 frames, 16 kB (51 frames Windows to Kali, 68 Kali to Windows).
- 20 HTTP frames: 5 requests for `/` answered 200 OK, and 5 for `/favicon.ico` answered 404 (the browser asks for a tab icon automatically).
- The cleartext request exposes the Host header (`192.168.75.128:8080`) and the User-Agent (Windows NT 10.0, Chrome/158).
- Background multicast and DHCP-like traffic (224.0.0.22, 224.0.0.251, 224.0.0.252, 192.168.75.254) was observed; roles not verified.
- This PCAP is also **not published** because it contains browser details.

## 5. Attack surface

| Category | Finding | Status |
|---|---|---|
| Exposed services | HTTP on 8080/tcp (cleartext, no authentication) | Verified |
| Other open ports | None seen with `ss -tulnp` | Verified |
| User entry points | Kali terminal (operator), HTTP port 8080 | Verified |
| Weak configuration | Cleartext HTTP (Host and User-Agent readable); server version in banner; capture tools run as root | Verified in the capture and tool warning |
| Not in scope | Real campus network, internet, other people's devices | Rule |

## 5a. Scan detector test results

`scripts/scan_detector.py` reads a PCAP offline with tshark, groups first-step TCP SYN packets by source and destination, counts distinct destination ports, and alerts when the count reaches the threshold (default 5).

| Test | Capture | Result |
|---|---|---|
| Negative (normal browsing) | `twodevice.pcap`: Windows 192.168.75.1 to Kali, 1 port (8080) | `ok`, no alert |
| Positive (scan) | `scan_test.pcap`: `port_checker.py` against 192.168.75.128, 8 ports | **ALERT**, logged in `scan_alerts.log` |

The positive test ran from Kali to its own IP (loopback), so it validates the detection logic, not detection of a scan from a separate machine. The detector is offline (batch), not real-time.

## 6. STRIDE mapping and risk assessment

Risk rating = Likelihood x Impact (each scored 1 to 5). Scores are analyst estimates for this lab, not measured values.

| # | STRIDE | Threat | Asset | L | I | Risk | Level |
|---|---|---|---|---|---|---|---|
| 1 | Information Disclosure | Cleartext HTTP, server banner, Host header and browser User-Agent readable by anyone who can capture traffic (shown in `twodevice.pcap`) | HTTP test service | 4 | 3 | 12 | Medium |
| 2 | Repudiation | Server activity is only printed to a terminal, so there is no persistent log of who did what | HTTP test service / Kali | 4 | 2 | 8 | Medium |
| 3 | Elevation of Privilege | Capture tools run as root (tshark warned "Running as user root"); misuse could affect the whole VM | Kali VM | 2 | 4 | 8 | Medium |
| 4 | Tampering | Test page or `port_checker.py` modified without detection (no integrity check) | HTTP service, script | 2 | 4 | 8 | Medium |
| 5 | Denial of Service | Flood of connections to port 8080 makes the test service unavailable | HTTP test service | 3 | 3 | 9 | Medium |
| 6 | Spoofing | Fake ARP replies on the host-only segment redirect Kali's traffic | Kali to host path | 2 | 3 | 6 | Low |

Levels used: 1-5 Low, 6-12 Medium, 15-25 High.
Threats are modelled conceptually. No attack was carried out for these entries.

## 7. Security controls

| Type | Control | Status |
|---|---|---|
| Preventive | Host-only isolation with no default route | Implemented |
| Preventive | Subnet guard in `port_checker.py` (refuses IPs outside 192.168.75.0/24) | Implemented |
| Preventive | HTTPS/TLS instead of HTTP; hide or shorten the server banner | Planned |
| Preventive | Run tools with least privilege | Planned |
| Detective | Packet capture and protocol analysis with TShark/Wireshark | Implemented |
| Detective | Offline SYN-scan detector `scripts/scan_detector.py` (threshold 5 distinct ports, writes `scan_alerts.log`) | Implemented and tested (see section 5a) |
| Detective | Persistent server and event logging | Planned |
| Corrective | VMware snapshot restore (snapshot `01-before-hostonly` taken before the network change) | Implemented |
| Corrective | Restore files from GitHub; apply updates; review configuration | Planned |

## 8. Four-semester roadmap

| Semester | Focus | Measurable validation |
|---|---|---|
| III (now) | Isolated lab, baseline capture, STRIDE, risk | Isolation proven; PCAP analysed; 6 STRIDE categories mapped; repo with docs |
| IV | Authorised VAPT in the lab | Scan report with findings; each finding rated and retested |
| V | SOC monitoring and incident response | Alerts generated for test attacks; response time recorded |
| VI | Hardening and secure Azure deployment | Re-scan shows fewer findings; deployment checklist passed |

## 9. Honest limitations

- One VM only. The web service runs locally on Kali.
- `baseline.pcap` HTTP is loopback; two-device HTTP is in `twodevice.pcap` (one browser, one session).
- ICMP and DNS to 192.168.75.1 got no replies; the cause (likely the Windows firewall) is not verified.
- The scan detector is offline and was tested only with a loopback scan; real-time alerting is not implemented.
- HTTPS comparison is not implemented.
