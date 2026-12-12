# Diagrams

| File | Shows |
|---|---|
| `network-architecture.png` | System architecture of the isolated host-only lab (192.168.75.0/24): the Kali VM and its tools, the VMware host-only network, and the Windows host adapter |
| `stride-data-flow.png` | Data-flow diagram with two trust boundaries (isolated lab and Windows host), used for the STRIDE threat model |

Both diagrams show only what was verified in the lab. HTTPS/TLS and real-time detection are marked as planned, not implemented. The threat table and risk scores are in [`docs/lab-analysis.md`](../docs/lab-analysis.md).
