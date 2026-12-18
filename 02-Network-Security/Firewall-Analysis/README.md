# 🔥 Perimeter Firewall Architecture & Suricata IDS/IPS Defense (OPNsense)

**Domain:** Network Security | Perimeter Defense & Intrusion Prevention  
**Tools & Platforms:** OPNsense Firewall, Suricata IDS/IPS (Emerging Threats Open), Kali Linux, Nmap, hping3, Wireshark, Windows 10, VMware Workstation

## 📋 Executive Summary

This hands-on lab documents the deployment and hardening of an **OPNsense perimeter firewall** separating two internal subnets (`LAN_A` and `LAN_B`) behind a NAT-connected WAN interface.

The environment was used to validate DHCP addressing, stateful firewall policies, controlled inter-subnet access, and Suricata-based intrusion detection and prevention. Traffic inspection was assessed through network scanning and simulated high-volume traffic in an isolated virtual lab, with observations collected in Wireshark and from the Windows 10 test host.

## 🏗️ 1. Multi-Segment Network Topology

**Logical traffic path:** WAN (NAT) → OPNsense → LAN_A / LAN_B

| Component | Configuration |
|---|---|
| **Firewall VM** | OPNsense; 2 vCPU, 4 GB RAM, 20 GB disk; VMware guest tools |
| **Network interfaces** | WAN (NAT), LAN_A, LAN_B |
| **LAN_A DHCP range** | `192.168.1.100`–`192.168.1.200` |
| **LAN_B DHCP range** | `192.168.2.100`–`192.168.2.200` |
| **Windows 10 reservation** | `192.168.1.11` (MAC-based static DHCP reservation) |
| **DHCP service** | Kea DHCPv4 |

### Network Segmentation & Access Control

- Validated default-deny behavior for traffic between the internal subnets.
- Added an explicit allow rule for controlled ICMP diagnostics across the subnets.
- Used the segmented topology to evaluate traffic filtering and inspection behavior.

## 🛡️ 2. Stateful Firewall Policy Enforcement

Configured LAN_A rules to restrict unencrypted web traffic while allowing HTTPS connections.

| Priority | Interface | Action | Protocol | Source | Destination | Port | Purpose |
|---|---|---|---|---|---|---|---|
| **1 (Quick)** | LAN_A | Block | TCP | LAN_A net | Any | `80` (HTTP) | Block cleartext HTTP traffic |
| **2** | LAN_A | Pass | TCP | LAN_A net | Any | `443` (HTTPS) | Permit HTTPS connections |

**Validation:** Browser tests showed the HTTP test page timing out while the HTTPS test page loaded successfully. Firewall decisions were reviewed in **Firewall → Log Files → Live View**.

> **Scope:** These are the tested web-port controls; they do not, on their own, establish that all outbound traffic is encrypted.

## 🚨 3. Attack Simulation & Network Traffic Analysis

The isolated VMware lab was used to compare normal traffic with simulated high-volume SYN traffic directed at a Windows 10 host.

### Assessment Activities

1. **Reconnaissance:** Conducted an Nmap SYN scan against a designated lab host and observed port-filtering results.
2. **SYN traffic simulation:** Generated high-volume test traffic to TCP port 443 and reviewed packet activity in Wireshark.
3. **Host impact analysis:** Compared baseline Windows 10 resource utilization with measurements collected during the simulation.

### Recorded Lab Observations

| Metric | Observation |
|---|---|
| **Initial packet capture** | More than 451,784 packets observed |
| **Second packet capture** | 666,677 packets observed |
| **Frame size noted** | Approximately 1,514 bytes |
| **Wireshark capture drops** | Approximately 0.7% |
| **Windows 10 CPU baseline** | Approximately 3% |
| **Windows 10 CPU during test** | Approximately 40–50%+ |
| **Active threads** | 1,625 |
| **Handles** | 63,310 |

These measurements document the behavior observed in the test environment. They do not, by themselves, establish successful mitigation or blocking by Suricata.

## 🔍 4. Suricata IDS/IPS Deployment & Tuning

### Engine Configuration

- Enabled Suricata IDS/IPS inspection for the internal lab networks.
- Configured the internal **Home Networks** definitions.
- Selected the **Aho-Corasick** pattern-matching engine.
- Enabled **Emerging Threats Open** rule categories:
  - `emerging-dos`
  - `emerging-scan`
  - `emerging-exploit`
  - `emerging-malware`
  - `emerging-policy`
- Reviewed inline inspection prerequisites and interface behavior.

### Troubleshooting & Engineering Insights

**Cross-subnet connectivity:** Investigated `Network is unreachable` messages and addressed missing client routing paths through OPNsense.

**Virtual NIC offloading:** Adjusted CRC/checksum, TCP Segmentation Offload (TSO), and Large Receive Offload (LRO) settings to improve compatibility with packet inspection in the virtual environment.

**Detection validation:** Packet captures and host metrics supported traffic analysis. A confirmed IDS alert or IPS drop event would require accompanying Suricata alert logs or drop counters, which are not included in this summary.

## 🛡️ 5. Security & Operational Takeaways

- **Network segmentation:** Independent LAN interfaces support more deliberate trust boundaries and controlled cross-subnet access.
- **Stateful policy enforcement:** Ordered firewall rules can implement targeted service restrictions.
- **Detection engineering:** Suricata rules and network captures provide a foundation for investigating suspicious traffic.
- **Operational verification:** Firewall logs, packet captures, and host telemetry should be correlated during testing and troubleshooting.
- **Hardening awareness:** Virtual network adapter and offloading settings can affect IDS/IPS visibility.

## 🎯 Skills Demonstrated

- OPNsense interface and segmentation configuration
- Kea DHCPv4 and static address reservations
- Stateful firewall rule design and verification
- Suricata IDS/IPS configuration and rule selection
- Wireshark traffic analysis
- Network troubleshooting and host resource monitoring
- Security lab documentation and evidence-based validation

**Portfolio relevance:** This lab highlights practical network security skills relevant to **SOC Analyst, Security Analyst, Network Security Analyst, and junior Security Engineer** roles.

---

> **Lab safety:** All scanning and high-volume traffic tests should be limited to isolated, explicitly authorized environments.
