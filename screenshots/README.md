# Lab Screenshots

Evidence from experiments performed in the isolated Project 25 virtual lab (Kali VM, Host-only network 192.168.75.0/24).

| File | Shows |
|---|---|
| `01_kali_baseline.png` | Kali RAM, disk and IP address (192.168.75.128) |
| `02_routes_ports.png` | Route table with no default route, and `ss -tulnp` showing only port 8080 listening |
| `03_isolation.png` | `ping 8.8.8.8` failing with "Network is unreachable" |
| `10_python_script.png` | `port_checker.py` scan (only 8080 open) and the REFUSED message for 8.8.8.8 |
| `11_scan_detected.png` | 8 TCP SYN packets to 8 ports captured with TShark (loopback) |
| `12_cleartext_http.png` | Cleartext HTTP request and response with the server banner (loopback) |
| `13_protocol_hierarchy.png` | Protocol hierarchy of the baseline capture: 91 frames |
| `twodevice_pcp_http_output.png` | Two-device HTTP from Windows (192.168.75.1) to Kali, conversation table and browser User-Agent |
| `detector_no_alert.png` | `scan_detector.py` on normal browsing: 1 port, no alert |
| `alert_kali-kaliip.png` | `scan_detector.py` ALERT on the 8-port scan, and the log entry |

Screenshots of terminal output were taken on the Kali VM clock (11 December 2026).


