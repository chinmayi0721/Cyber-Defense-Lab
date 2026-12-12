# Python Security Scripts

Both tools are for use **only inside the isolated lab** (192.168.75.0/24).

## `port_checker.py`

Checks TCP ports 21, 22, 23, 80, 443, 445, 3389 and 8080 on one target (1 second timeout per port). It refuses any IP address outside 192.168.75.0/24 and exits before opening a socket.

```
python3 scripts/port_checker.py              # default target 192.168.75.128
python3 scripts/port_checker.py 8.8.8.8      # REFUSED
```

## `scan_detector.py`

Reads a PCAP file **offline** with tshark (it sends nothing to the network). It counts the distinct destination ports that each source reaches with first-step TCP SYN packets, and raises an alert when the count reaches the threshold (default 5). Alerts are appended to `scan_alerts.log`.

```
python3 scripts/scan_detector.py captures/twodevice.pcap       # no alert
python3 scripts/scan_detector.py captures/scan_test.pcap 5     # ALERT
```

Limitations: it is a batch detector, not real-time, and its positive test used a loopback scan. The captures are kept locally (see `captures/README.md`).
