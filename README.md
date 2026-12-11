# Cyber-Defense-Lab
End-to-End Cyber Defense Lab – Semester III Cybersecurity Skill Lab Project 25.
1. Project Overview

The Cyber-Defense-Lab is an academic cybersecurity project designed to demonstrate practical cyber-defence concepts through an isolated virtual laboratory environment.

The project focuses on monitoring network traffic, analysing packets, identifying reconnaissance activities, developing Python-based security tools, and understanding security threats through the STRIDE threat-modelling framework.

The laboratory uses Kali Linux and VMware to create a controlled environment for conducting authorised security experiments.

2. Project Objectives

The main objectives of this project are:

To establish an isolated cybersecurity testing environment.

To monitor and analyse network traffic.

To understand port scanning and reconnaissance activities.

To inspect network packets using Wireshark and TShark.

To develop Python-based security tools.

To understand network protocols and HTTP communication.

To perform STRIDE-based threat modelling.

To identify security risks and recommend appropriate controls.

To demonstrate preventive, detective and corrective security measures.

3. Lab Environment

The project uses the following technical environment:

Component

Configuration

Hypervisor

VMware

Operating System

Kali Linux

Network Mode

Host-only

Lab IP Address

192.168.75.128

Network Subnet

192.168.75.0/24

Packet Analysis

Wireshark and TShark

Programming Language

Python

HTTP Test Service

Python SimpleHTTPServer

The Host-only network configuration provides an isolated environment for conducting laboratory experiments without exposing the testing environment directly to external networks.

4. System Architecture

The project follows a virtualised cybersecurity laboratory architecture.

The major components include:

Virtual Environment: VMware provides the virtual machine infrastructure.

Kali Linux: Acts as the primary cybersecurity testing and monitoring system.

Network Interface: Provides communication within the isolated host-only network.

Traffic Monitoring: Wireshark and TShark capture and analyse network packets.

Python Security Tool: The port checker performs authorised TCP port checks within the configured lab subnet.

Documentation and Analysis: Experiment results, security observations and threat assessments are documented.

The current HTTP experiment includes communication with a local test service. Genuine communication between two separate devices remains a planned experiment.

5. Repository Structure

The repository is organised into the following directories:

Cyber-Defense-Lab/
│
├── captures/
│   └── README.md
│
├── diagrams/
│   └── README.md
│
├── docs/
│   ├── lab_setup.md
│   └── diagrams/
│
├── screenshots/
│   ├── 11_scan_detected.png
│   ├── 12_cleartext_http.png
│   ├── 13_protocol_hierarchy.png
│   └── README.md
│
├── scripts/
│   ├── port_checker.py
│   └── README.md
│
└── README.md

Directory descriptions:

captures/ – Documentation related to network traffic captures.

diagrams/ – Project architecture and diagram documentation.

docs/ – Laboratory setup instructions and supporting documentation.

screenshots/ – Evidence collected from completed experiments.

scripts/ – Python-based cybersecurity utilities.

README.md – Main project documentation.

6. Implemented Experiments

The following experiments have been conducted:

Experiment 1: Port Reconnaissance Analysis

Simulated port reconnaissance activity was examined using packet analysis tools.

The experiment demonstrates how TCP SYN activity can be observed and analysed to understand reconnaissance behaviour.

The existing evidence includes a local loopback capture, so it does not demonstrate communication between two separate devices.

Experiment 2: HTTP Traffic Inspection

HTTP communication was examined using Wireshark and TShark.

The experiment involved a Python-based HTTP test service running on port 8080.

The captured traffic demonstrated:

HTTP GET requests.

HTTP 200 OK responses.

Client and server communication.

Visibility of HTTP application-layer information.

Server software banner disclosure.

This experiment demonstrates why unencrypted HTTP traffic can expose information.

Experiment 3: Protocol Hierarchy Analysis

Network traffic was analysed using Wireshark and TShark protocol hierarchy statistics.

The baseline capture contained:

IPv4

TCP

UDP

DNS

HTTP

ICMP

ARP

The analysis helped identify the protocols present in the captured traffic and understand their distribution.

7. Python Port Checker

The project includes a Python-based tool named port_checker.py.

The tool is designed to check TCP ports within an authorised laboratory network.

Main functionality:

Performs TCP port checks.

Restricts testing to the configured authorised subnet.

Helps identify accessible ports.

Supports basic network security assessment.

The subnet restriction helps prevent accidental testing outside the intended laboratory environment.

The existing implementation is maintained in the scripts/ directory.

8. STRIDE Threat Modelling

STRIDE is a threat-modelling methodology used to identify and classify potential security threats.

The project uses all six STRIDE categories:

Threat

Description

Spoofing

Pretending to be another user or system.

Tampering

Unauthorised modification of data.

Repudiation

Denying an action without sufficient evidence to establish accountability.

Information Disclosure

Exposure of confidential or sensitive information.

Denial of Service

Disrupting the availability of a system or service.

Elevation of Privilege

Obtaining permissions beyond the authorised access level.

The threat-modelling exercise helps identify potential risks and understand how security controls can reduce their impact.

Further threat-to-component mapping and final diagram review are part of the remaining documentation work.

9. Security Controls

Security controls are categorised into three major types.

Preventive Controls

These controls aim to prevent security incidents before they occur.

Examples:

Network isolation.

Access restrictions.

Subnet-based testing limitations.

Secure communication protocols.

Detective Controls

These controls help identify suspicious activities and security incidents.

Examples:

Network traffic monitoring.

Packet inspection.

Port activity analysis.

Security event logging.

Corrective Controls

These controls help restore normal operation and address identified security issues.

Examples:

Blocking unauthorised access.

Correcting insecure configurations.

Applying security updates.

Reviewing and improving security policies.

These controls provide a foundation for improving the security of the laboratory environment.

10. Screenshots - provided in readme files of screenshots folder

11. Installation and Setup

Prerequisites

VMware Workstation or a compatible VMware hypervisor.

Kali Linux virtual machine.

Python.

Wireshark.

TShark.

Git (for repository access).

Laboratory Configuration

Set up the Kali Linux virtual machine in VMware.

Configure the virtual network using Host-only mode.

Verify the laboratory IP address.

Ensure the testing environment remains isolated.

Install or verify the required packet analysis tools.

Navigate to the project directory.

Review the existing Python security scripts before execution.

Running the Python Tool

The main Python utility is located at:

scripts/port_checker.py

Run the tool from the project directory using Python, following the arguments and usage instructions defined in the existing script.

All testing must remain within the authorised laboratory subnet.

12. Project Limitations

The current implementation has certain limitations:

The reconnaissance evidence currently includes local loopback testing.

Genuine two-device communication has not yet been demonstrated.

Automated threshold-based port scan detection is still pending.

The baseline packet capture requires final privacy review before any public release.

Final architecture diagrams and threat-to-component mapping require completion.

HTTPS traffic analysis and comparison are planned enhancements.

13. Future Enhancements

The project can be extended through the following improvements:

Implement genuine two-device network communication.

Develop automated port scan detection.

Introduce threshold-based suspicious activity alerts.

Improve security event logging and reporting.

Demonstrate HTTPS and TLS communication.

Study server banner disclosure and mitigation.

Improve STRIDE threat-to-component mapping.

Add more network traffic analysis experiments.

Expand the project documentation and security assessment.

14. Conclusion

The Cyber-Defense-Lab project provides practical exposure to network monitoring, packet analysis, basic security testing, Python-based security utilities and threat modelling.

By combining an isolated virtual environment with network analysis tools and security assessment techniques, the project demonstrates important cybersecurity concepts in a controlled laboratory setting.

The project also provides a foundation for further improvements in automated threat detection, secure communication and network defence.

Project: Project 25 – End-to-End Cyber Defense Lab
Course: Semester III – Cybersecurity Skill Lab
