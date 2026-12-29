# 🌐 02 — Network Security & Perimeter Defense

**Domain:** Network Defense | Infrastructure Security | Intrusion Detection | Traffic Analysis

## 📋 Overview

This section showcases hands-on network security projects covering **Cisco IOS infrastructure auditing, perimeter firewall configuration, packet analysis, DDoS detection, and machine learning-based intrusion detection**.

The labs combine traditional security controls, such as ACLs, VLAN segmentation and IDS/IPS rules, with data-driven approaches to identifying suspicious network behavior.

## 📂 Featured Projects

| Project | Focus Area | Tools & Technologies | Key Outcomes |
|---|---|---|---|
| **[Cisco IOS Router & Switch Audit](Cisco-IOS-Security-Audit/)** | Infrastructure configuration and segmentation audit | Cisco IOS CLI, OSPF, ACLs, NAT/PAT, QoS, VLANs | Inspected interface status, routing, translations, QoS and VLAN membership; documented **five reported security gaps** and a remediation roadmap for management access, ACL coverage and switchport hardening. |
| **[AI-Driven DDoS Detection](AI-DDoS-Detection/)** | Supervised ML classification and packet monitoring | Python, Random Forest, SMOTE, Scapy, CICDDoS2019 | Engineered flow features across **3.59M+ records**, reported **1.000 ROC-AUC** in the lab evaluation, and developed a Scapy-based monitoring pipeline. |
| **[ML Intrusion Detection (SPN)](ML-Intrusion-Detection-SPN/)** | Probabilistic anomaly-based intrusion detection | Python, custom Sum-Product Network, CIC-IDS-2017 | Developed a Gaussian-leaf, log-sum-exp SPN model; reported **98.20% accuracy** on held-out DDoS flow data. |
| **[Firewall & IDS Rule Analysis](Firewall-Analysis/)** | Perimeter filtering, segmentation and traffic inspection | OPNsense, Suricata (ET Open), Wireshark, Nmap, hping3 | Segmented two LANs, tested HTTP-block/HTTPS-allow policies, configured Suricata inspection and analyzed controlled SYN traffic. |
| **[Custom Network Sensor & ML Anomaly Detection](Custom-Network-IDPS-ML-Detection/)** | Packet capture, flow extraction and unsupervised anomaly detection | Scapy, tcpdump, NTLFlowLyzer, Pandas, scikit-learn Isolation Forest | Built a custom packet sensor and evaluated an Isolation Forest prototype on **six flows**, with **50% reported label agreement**. |

## 🛡️ Core Competencies Demonstrated

### 1. Network Infrastructure Auditing

- Inspected Cisco IOS interfaces, OSPF routing information and NAT/PAT translation tables.
- Reviewed standard and extended ACL rules, match counters and potential interface binding gaps.
- Analyzed DiffServ QoS classes for voice and video traffic.
- Assessed VLAN assignments, management access, switchport security and firmware hardening opportunities.

### 2. Perimeter Security & Defense in Depth

- Configured OPNsense network segmentation across WAN and internal LAN interfaces.
- Tested stateful firewall rules for HTTP and HTTPS traffic.
- Configured Suricata IDS/IPS inspection with Emerging Threats Open rules.
- Examined controlled high-volume traffic using Wireshark and endpoint telemetry.

### 3. Threat Detection & Traffic Analysis

- Investigated network traffic patterns associated with DDoS activity, reconnaissance and unusual TCP behavior.
- Captured PCAP data and extracted statistical flow features.
- Applied Python and Scapy to network monitoring workflows.
- Compared signature-based inspection with behavioral and probabilistic anomaly detection.

### 4. Machine Learning for Network Defense

- Prepared and analyzed intrusion-detection datasets.
- Used Random Forest and SMOTE for supervised DDoS classification.
- Implemented a custom Sum-Product Network for probabilistic detection.
- Experimented with Isolation Forest and evaluated the limitations of very small samples.

## 🧰 Tools & Technologies

| Category | Tools / Methods |
|---|---|
| **Infrastructure** | Cisco IOS, OSPF, ACLs, NAT/PAT, QoS, VLANs |
| **Firewall & IDS/IPS** | OPNsense, Suricata, Emerging Threats Open |
| **Traffic Analysis** | Wireshark, Nmap, tcpdump, hping3, Scapy |
| **Programming** | Python, Pandas, NumPy |
| **Machine Learning** | Random Forest, SMOTE, Sum-Product Networks, Isolation Forest, scikit-learn |
| **Datasets** | CICDDoS2019, CIC-IDS-2017 |

## 📁 Repository Structure

```text
02-Network-Security/
├── README.md
├── Cisco-IOS-Security-Audit/
├── AI-DDoS-Detection/
├── ML-Intrusion-Detection-SPN/
├── Firewall-Analysis/
└── Custom-Network-IDPS-ML-Detection/
```

## 🎯 Portfolio Relevance

These projects demonstrate hands-on experience relevant to **SOC Analyst, Network Security Analyst, Security Analyst and junior Detection Engineer** roles, particularly in network monitoring, security control assessment, threat detection and technical documentation.

> **Evaluation note:** Reported model metrics are specific to their respective lab evaluations and are not guarantees of production performance. Similarly, configured IDS/IPS inspection and observed traffic do not alone prove that malicious traffic was blocked. The Cisco audit findings are based on the supplied configuration review and require supporting device evidence for independent confirmation.

> **Repository note:** Project links use relative folder paths and will work when those folders exist with the exact names shown.

---

*Explore the individual project READMEs for methodologies, findings, results and lessons learned.*
