# Cyber-Defense-Lab

**End-to-End Cyber Defense Lab - Project 25, Semester III Cybersecurity Skill Lab**
BMS College of Engineering, Bengaluru

> **Team 2 – Trojan:** Chinmayi M (1BM25CB010), Ishika A B (1BM25CB016), Grantha Raj (1BM25CB014), Jaanhvi R Singh (1BM25CB017)

## 1. Project Overview

An isolated virtual cybersecurity laboratory used to practise defensive security: monitoring and analysing network traffic, checking ports, detecting port-scan behaviour, and modelling threats with STRIDE. The lab is the foundation for later semesters (VAPT, SOC monitoring, hardening).

All experiments were performed **only inside the isolated Host-only lab network (192.168.75.0/24)**. The real campus network and public IP addresses were never scanned or captured.

## 2. Objectives

- Build an isolated lab and prove its isolation.
- Capture and analyse baseline traffic with TShark and Wireshark.
- Write a safe Python port checker restricted to the lab subnet.
- Write a Python scan detector that alerts on port-scan behaviour in a capture.
- Document assets, ports, communication paths and the attack surface.
- Build a STRIDE model, a risk table (Likelihood x Impact) and preventive, detective and corrective controls.

## 3. Lab Environment

| Component | Configuration |
|---|---|
| Host | Windows 11 laptop (8 GB RAM), VMware Workstation |
| Lab VM | Kali Linux (1 VM, 2 GB RAM) |
| Network mode | VMware **Host-only**, 192.168.75.0/24 |
| Kali IP | 192.168.75.128/24 (DHCP-assigned) |
| Windows host adapter | 192.168.75.1 (used as a second device) |
| Test service | Python `http.server` on port 8080, a **local test service on Kali, not a second VM** |
| Tools | Wireshark, TShark, Python 3.14.7 |

**Isolation proof:** `ip route` shows no default route, and `ping 8.8.8.8` returns "Network is unreachable".
A VMware snapshot was taken before the network change.

## 4. Architecture

- Diagram: [`diagrams/network-architecture.png`](diagrams/network-architecture.png)
- Data-flow diagram with trust boundaries: [`diagrams/stride-data-flow.png`](diagrams/stride-data-flow.png)

## 5. Repository Structure

```text
Cyber-Defense-Lab/
├── README.md
├── captures/        (documentation only; PCAP files are not published)
├── diagrams/        network-architecture.png, stride-data-flow.png
├── docs/            lab_setup.md, lab-analysis.md, scan_alerts.log
├── scripts/         port_checker.py, scan_detector.py
└── screenshots/     evidence images
```

## 6. Experiments and Results

| # | Experiment | Result |
|---|---|---|
| 1 | Isolation check | No default route; `ping 8.8.8.8` fails |
| 2 | Service verification | `ss -tulnp` before: no listening ports. After: only 8080/tcp (`python3`) |
| 3 | Baseline capture (`any` interface) | 91 frames, 55 s. IPv4 89 (TCP 60, UDP/DNS 24, ICMP 5), ARP 2. HTTP is 10 frames inside TCP |
| 4 | Cleartext HTTP (loopback) | GET / answered 200 OK; response banner `SimpleHTTP/0.6 Python/3.14.7` readable |
| 5 | **Two-device HTTP** | Windows (192.168.75.1) to Kali (192.168.75.128): 5 GET `/` (200) and 5 GET `/favicon.ico` (404). Top conversation 119 frames, 16 kB. Request exposes the Host header and browser User-Agent |
| 6 | Port checker | 8 ports checked; only 8080 open. Addresses outside the lab (for example 8.8.8.8) are refused |
| 7 | Scan detector, negative test | Normal browsing, 1 port: **no alert** |
| 8 | Scan detector, positive test | `port_checker.py` scan, 8 ports from one source: **ALERT**, logged in `docs/scan_alerts.log` |

Honest notes:
- The baseline HTTP and the scan detector's positive test ran **Kali to its own IP (loopback)**. Genuine two-device HTTP is experiment 5.
- ICMP echo and DNS requests to 192.168.75.1 received no replies in the captures. The likely cause is the Windows firewall, which was not verified.

## 7. Python Tools

### `scripts/port_checker.py`
Checks TCP ports 21, 22, 23, 80, 443, 445, 3389 and 8080 on one target. It **refuses any IP outside 192.168.75.0/24** and exits before opening any socket.
```bash
python3 scripts/port_checker.py              # default target 192.168.75.128
python3 scripts/port_checker.py 8.8.8.8      # REFUSED
```

### `scripts/scan_detector.py`
Reads a PCAP **offline** with tshark (sends nothing to the network), counts distinct destination ports targeted by TCP SYN packets from each source, and alerts when the count reaches the threshold (default 5). Alerts are appended to `scan_alerts.log`.
```bash
python3 scripts/scan_detector.py captures/twodevice.pcap      # no alert
python3 scripts/scan_detector.py captures/scan_test.pcap 5    # ALERT
```
Limitation: it is a batch detector, not real-time.

## 8. STRIDE and Risk (summary)

Risk = Likelihood x Impact (each 1 to 5). Scores are analyst estimates. Full tables are in [`docs/lab-analysis.md`](docs/lab-analysis.md).

| STRIDE | Threat | Asset | L x I |
|---|---|---|---|
| Information Disclosure | Cleartext HTTP exposes Host, User-Agent and server banner | HTTP test service | 4 x 3 = 12 |
| Denial of Service | Connection flood on port 8080 | HTTP test service | 3 x 3 = 9 |
| Repudiation | Server log only on a terminal, no persistent record | Test service / Kali | 4 x 2 = 8 |
| Tampering | Page or script changed with no integrity check | Service, scripts | 2 x 4 = 8 |
| Elevation of Privilege | Capture tools run as root | Kali VM | 2 x 4 = 8 |
| Spoofing | Fake ARP replies on the host-only segment | Kali to host path | 2 x 3 = 6 |

Threats are modelled conceptually. No attack was carried out against any asset.

## 9. Security Controls

| Type | Implemented | Planned |
|---|---|---|
| Preventive | Host-only isolation; subnet guard in `port_checker.py` | HTTPS/TLS; hide server banner; least privilege |
| Detective | TShark/Wireshark analysis; offline `scan_detector.py` with alert log | Persistent logging; real-time detection |
| Corrective | VMware snapshot restore | Patching; configuration review |

## 10. Screenshots and Evidence

Stored in [`screenshots/`](screenshots/):

| File | Shows |
|---|---|
| `01_kali_baseline.png` | Kali RAM, disk and IP |
| `02_routes_ports.png` | Route table (no default route) and `ss` showing only 8080 |
| `03_isolation.png` | `ping 8.8.8.8` unreachable |
| `10_python_script.png` | Port checker scan and refusal |
| `11_scan_detected.png` | 8 SYN packets on loopback |
| `12_cleartext_http.png` | Cleartext HTTP request/response and banner (loopback) |
| `13_protocol_hierarchy.png` | Protocol hierarchy, 91 frames |
| `twodevice_pcp_http_output.png` | Two-device HTTP, conversations and User-Agent |
| `detector_no_alert.png` | Detector: normal traffic, no alert |
| `alert_kali-kaliip.png` | Detector: ALERT and log entry |
| `server_log.png` | HTTP server log with requests from 192.168.75.1 |

## 11. Setup

1. Install VMware Workstation and a Kali Linux VM.
2. Set the VM network adapter to **Host-only** and confirm `ip route` has no default route.
3. Confirm the Kali IP (`ip a show eth0`). If it is not 192.168.75.128, update `LAB_NET` and `DEFAULT_TARGET` in `scripts/port_checker.py`.
4. Start the test service:
   `cd webroot && python3 -m http.server 8080 --bind <kali-ip>`
5. Capture traffic (tshark under sudo cannot write to the home folder, so capture to `/tmp` and copy):
   `sudo tshark -i any -a duration:60 -w /tmp/test.pcap`
6. Run the tools from the repository root (see section 7).

## 12. Limitations

- One VM only; the web service is local to Kali.
- The scan detector is offline and its positive test was a loopback scan.
- HTTPS/TLS comparison is not implemented.
- Raw PCAP files are **not published**: they contain MAC addresses, IPs and browser details.

## 13. Roadmap

| Semester | Focus | Validation |
|---|---|---|
| III (this work) | Lab, baseline, STRIDE, risk | Isolation proven; captures analysed; 6 STRIDE categories mapped |
| IV | Authorised VAPT | Findings report; retest after fixes |
| V | SOC monitoring and incident response | Alerts for test attacks; response time recorded |
| VI | Hardening and secure Azure deployment | Re-scan shows fewer findings; deployment checklist passed |

## 14. Conclusion

The lab shows, with real evidence, that a small isolated environment can support traffic analysis, safe port checking, scan detection and threat modelling. It is the base for authorised VAPT, SOC monitoring and hardening in later semesters.

---
Project 25 - End-to-End Cyber Defense Lab | Semester III - Cybersecurity Skill Lab | Repository: https://github.com/chinmayi0721/Cyber-Defense-Lab
