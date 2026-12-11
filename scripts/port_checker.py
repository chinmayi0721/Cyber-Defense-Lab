#!/usr/bin/env python3
"""Lab TCP port checker - Project 25 (Semester III).
Checks a few common TCP ports on ONE target inside the isolated lab.
Refuses any address outside 192.168.75.0/24 (the lab network)."""

import ipaddress
import socket
import sys
from datetime import datetime

LAB_NET = ipaddress.ip_network("192.168.75.0/24")
DEFAULT_TARGET = "192.168.75.128"
TIMEOUT = 1.0
PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    80: "HTTP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
    8080: "HTTP-alt (lab test service)",
}


def is_lab_ip(text):
    """True only if text is a valid IP inside the lab network."""
    try:
        return ipaddress.ip_address(text) in LAB_NET
    except ValueError:
        return False


def port_is_open(ip, port):
    """Try a TCP connection; return True if it succeeds."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(TIMEOUT)
        return s.connect_ex((ip, port)) == 0


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_TARGET

    if not is_lab_ip(target):
        print(f"REFUSED: {target} is outside the lab network {LAB_NET}.")
        print("This tool only works inside the isolated lab.")
        sys.exit(1)

    print(f"Lab port check - target {target} - {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("-" * 50)
    open_ports = []
    for port, name in PORTS.items():
        state = "OPEN" if port_is_open(target, port) else "closed"
        print(f"{port:<6}{name:<30}{state}")
        if state == "OPEN":
            open_ports.append(port)
    print("-" * 50)
    print(f"Open ports found: {open_ports if open_ports else 'none'}")


if __name__ == "__main__":
    main()
