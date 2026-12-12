# Network Captures

This folder documents the packet captures collected during Project 25. The raw `.pcap` files are **not published**: they contain MAC addresses, IP addresses and browser details (the Host header and User-Agent). A `.gitignore` rule keeps them out of the repository.

## Captures collected (kept locally on the lab VM)

| File | What it holds | Key figures |
|---|---|---|
| `baseline.pcap` | Baseline traffic on all interfaces, 55 s | 91 frames: IPv4 89 (TCP 60, UDP/DNS 24, ICMP 5), ARP 2. HTTP is 10 frames inside TCP (loopback) |
| `twodevice.pcap` | Windows host (192.168.75.1) browsing the Kali test service, captured on eth0 for 45 s | 145 packets. 5 `GET /` (200 OK) and 5 `GET /favicon.ico` (404). Top conversation 119 frames, 16 kB |
| `scan_test.pcap` | `port_checker.py` scanning the lab target (Kali to its own IP, loopback) | 8 ports touched, used as the positive test for `scan_detector.py` |

Statistics and analysis are in [`docs/lab-analysis.md`](../docs/lab-analysis.md). Screenshots of the tshark output are in [`screenshots/`](../screenshots).

## Handling

Only capture traffic inside the isolated host-only lab (192.168.75.0/24). Never capture on the campus network. Review every capture for personal information or unrelated traffic before sharing it.
