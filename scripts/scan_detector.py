#!/usr/bin/env python3
"""Lab scan detector - Project 25 (Semester III).
Reads a PCAP file OFFLINE (no network traffic is sent) and flags any source
that sends TCP SYN packets to many different ports on one target."""

import subprocess
import sys
from collections import defaultdict
from datetime import datetime

DEFAULT_THRESHOLD = 5          # distinct ports from one source -> alert
LOG_FILE = "scan_alerts.log"


def read_syns(pcap):
    """Use tshark to list the (src, dst, dst port) of every first-step SYN."""
    cmd = ["tshark", "-r", pcap, "-Y", "tcp.flags.syn==1 && tcp.flags.ack==0",
           "-T", "fields", "-e", "ip.src", "-e", "ip.dst", "-e", "tcp.dstport"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("tshark failed:", result.stderr.strip())
        sys.exit(1)
    return result.stdout.splitlines()


def main():
    if len(sys.argv) < 2:
        print("Usage: scan_detector.py <file.pcap> [threshold]")
        sys.exit(1)
    pcap = sys.argv[1]
    threshold = int(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_THRESHOLD

    ports_seen = defaultdict(set)          # (src, dst) -> set of ports
    for line in read_syns(pcap):
        parts = line.split("\t")
        if len(parts) == 3 and all(parts):
            ports_seen[(parts[0], parts[1])].add(int(parts[2]))

    print(f"Scan detector - file {pcap} - threshold {threshold} ports")
    print("-" * 60)
    alerts = 0
    for (src, dst), ports in sorted(ports_seen.items()):
        flagged = len(ports) >= threshold
        status = "ALERT: possible port scan" if flagged else "ok"
        print(f"{src} -> {dst}: {len(ports)} distinct port(s) {sorted(ports)}  [{status}]")
        if flagged:
            alerts += 1
            with open(LOG_FILE, "a") as log:
                log.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} ALERT {src} -> {dst} "
                          f"ports={sorted(ports)} file={pcap}\n")
    print("-" * 60)
    print(f"Alerts raised: {alerts}" if alerts else "No scan detected.")


if __name__ == "__main__":
    main()
