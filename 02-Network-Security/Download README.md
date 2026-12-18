# 🌐 Network Security & Intrusion Detection

**Domain:** Network Defense | Perimeter Security, Traffic Analysis & ML Intrusion Detection  
**Core Tools & Technologies:** OPNsense, Suricata IDS/IPS, Wireshark, Nmap, hping3, Python (Scapy, Scikit-Learn, Pandas, NumPy), CICDDoS2019, CIC-IDS-2017

## 📋 Domain Overview

This directory showcases hands-on projects spanning perimeter network architecture, stateful firewall policy enforcement, signature-based intrusion detection and prevention, and machine learning-driven anomaly and DDoS detection.

Together, these labs demonstrate a layered approach to protecting network infrastructure, combining traditional packet-filtering controls with behavioral network-flow analytics and Python-based security automation.

## 📂 Completed Labs & Projects

| Lab / Project | Focus Area | Tools & Datasets | Key Outcomes |
|---|---|---|---|
| **[AI-DDoS-Detection](AI-DDoS-Detection/)** | Supervised ML DDoS classification and live packet monitoring | Python, Random Forest, SMOTE, Scapy, CICDDoS2019 | Engineered `Packet_Rate` and `Source_IP_Entropy` across 3.59M+ flows; achieved **1.000 ROC-AUC** in the reported evaluation; developed a live Scapy detection pipeline. |
| **[ML-Intrusion-Detection-SPN](ML-Intrusion-Detection-SPN/)** | Probabilistic anomaly-based intrusion detection | Custom Sum-Product Network (SPN), Python, CIC-IDS-2017 | Developed a dependency-free SPN detector using Gaussian leaves and log-sum-exp calculations; achieved **98.20% accuracy** on held-out DDoS traffic flows. |
| **[Firewall-Analysis](Firewall-Analysis/)** | Multi-segment perimeter firewall and inline IDS/IPS defense | OPNsense, Suricata (ET Open), Wireshark, Nmap, hping3 | Segmented two LANs behind NAT, enforced HTTP-block/HTTPS-allow policies, and tuned NIC offloading settings (CRC/TSO/LRO) for Suricata inspection during controlled SYN flood testing. |

## 🛡️ Core Competencies Demonstrated

### 1. Perimeter Segmentation & Firewall Policy Engineering

- Designed a virtual network architecture with WAN, `LAN_A`, and `LAN_B` interfaces.
- Configured DHCP addressing and static reservations.
- Applied default-deny segmentation and targeted allow rules.
- Validated stateful HTTP and HTTPS filtering using firewall logs and client testing.

### 2. Deep Packet Inspection & Network Traffic Analysis

- Captured and analyzed simulated high-volume SYN traffic with Wireshark.
- Configured Suricata IDS/IPS with Emerging Threats Open rule categories.
- Investigated network routing and virtual NIC offloading behavior affecting packet inspection.
- Correlated observed packet traffic with endpoint resource utilization.

### 3. AI-Driven Threat Detection

- Prepared and analyzed large-scale intrusion-detection datasets.
- Addressed imbalanced classification data using SMOTE.
- Engineered network-flow features such as `Packet_Rate` and `Source_IP_Entropy`.
- Evaluated supervised and probabilistic detection approaches using reported performance metrics.
- Developed Python and Scapy-based packet monitoring workflows.

## 🧰 Technologies & Skills

| Category | Tools / Methods |
|---|---|
| **Firewalls & IDS/IPS** | OPNsense, Suricata, Emerging Threats Open |
| **Network Analysis** | Wireshark, Nmap, hping3, Scapy |
| **Programming & Data Processing** | Python, Pandas, NumPy |
| **Machine Learning** | Scikit-Learn, Random Forest, SMOTE, Sum-Product Networks |
| **Datasets** | CICDDoS2019, CIC-IDS-2017 |
| **Security Practices** | Network segmentation, traffic inspection, intrusion detection, firewall policy validation |

## 🎯 Portfolio Relevance

These projects demonstrate technical capabilities relevant to **SOC Analyst, Security Analyst, Network Security Analyst, and Entry-Level Detection Engineer** positions, including network monitoring, security control implementation, anomaly detection, and evidence-driven investigation.

> **Evaluation note:** Reported model scores reflect the described lab evaluations and should not be interpreted as guaranteed performance on new network environments. IDS/IPS deployment and traffic observation do not independently confirm that malicious traffic was blocked.

> **Lab safety:** Network scans and traffic simulations were conducted for educational testing and should be performed only in isolated or explicitly authorized environments.

---

*Explore the linked project folders for individual lab details, implementation notes, and results.*
