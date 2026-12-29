# 🌐 02 — Network Security & Perimeter Defense

**Domain:** Network Infrastructure Security | Perimeter Defense | Intrusion Detection | Machine Learning

## 📋 Domain Overview

This section showcases hands-on network security projects covering **Cisco IOS infrastructure auditing, OPNsense firewall hardening, Suricata IDS/IPS, packet inspection, DDoS detection, and machine learning-based anomaly analysis**.

The portfolio combines traditional network defense controls with data-driven threat detection, including supervised classification, probabilistic modeling, and unsupervised outlier detection. Each project documents tools, findings, technical limitations, and lessons relevant to security operations.

## 📂 Featured Projects

| Project | Focus Area | Tools & Technologies | Key Outcomes |
|---|---|---|---|
| **[Cisco IOS Router & Switch Security Audit](Cisco-Router-Switch-Audit/)** | Infrastructure configuration and segmentation auditing | Cisco IOS, OSPF, ACLs, NAT/PAT, QoS, VLANs | Reviewed interfaces, routing, translations, QoS and VLAN assignments; developed a **five-finding remediation roadmap** covering management security, ACLs, firmware, QoS and access ports. |
| **[AI-Driven DDoS Detection](AI-DDoS-Detection/)** | Supervised DDoS classification and packet monitoring | Python, Random Forest, SMOTE, Scapy, CICDDoS2019 | Engineered features across **3.59M+ network flows** and reported **1.000 ROC-AUC** in the lab evaluation; developed a Scapy monitoring workflow. |
| **[ML Intrusion Detection with SPN](ML-Intrusion-Detection-SPN/)** | Probabilistic intrusion and anomaly detection | Python, custom Sum-Product Network, CIC-IDS-2017 | Developed a Gaussian-leaf SPN with log-sum-exp calculations; reported **98.20% accuracy** on held-out DDoS flow data. |
| **[Firewall & Suricata IDS/IPS Analysis](Firewall-Analysis/)** | Perimeter filtering, segmentation and network inspection | OPNsense, Suricata ET Open, Wireshark, Nmap, hping3 | Configured dual-LAN segmentation, validated HTTP/HTTPS firewall policies, tuned virtual NIC offloading, and inspected controlled SYN traffic. |
| **[Custom Network Sensor & Isolation Forest](IDPS-Sensor-and-ML-Anomaly-Detection/)** | Packet capture, flow extraction and unsupervised anomaly detection | Python, Scapy, tcpdump, NTLFlowLyzer, scikit-learn | Built a custom sensor and evaluated an Isolation Forest prototype on **6 flows**, with **50% reported label agreement**. |
| **[IoT Telemetry Anomaly Detection](IoT-Telemetry-Anomaly-Detection/)** 🆕 | Supervised IoT device anomaly classification | Python, Decision Tree, Random Forest, Pandas, scikit-learn | Analyzed **3,000 IoT records**; reported **85.50% vs. 85.67% accuracy**, but **0% anomaly recall** for both models, highlighting 86 missed anomalies in the test set. |

## 🌟 Featured Learning: IoT Detection Accuracy Paradox

The new **IoT Telemetry Anomaly Detection** project compares Decision Tree and Random Forest models on temperature, humidity, device usage and signal-strength features.

| Evaluation Metric | Decision Tree | Random Forest |
|---|---:|---:|
| Test accuracy | **85.50%** | **85.67%** |
| Anomaly recall | **0%** | **0%** |
| False negatives | **86** | **86** |
| True positives | **0** | **0** |

**Security lesson:** Both classifiers missed every anomalous test event. Their overall accuracy closely matches the majority-class baseline and does not indicate useful anomaly detection. This project demonstrates the importance of **recall, false-negative analysis, confusion matrices, and class-imbalance mitigation**.

## 🛡️ Core Competencies Demonstrated

### 1. Network Infrastructure Auditing

- Reviewed Cisco IOS interface states, OSPF routing information and NAT/PAT translations.
- Inspected ACL rules, match counters, QoS policy attachment and VLAN membership.
- Evaluated management-plane hardening, firmware exposure and switch access-port security.

### 2. Perimeter Security & Intrusion Prevention

- Configured OPNsense segmentation across WAN and internal networks.
- Tested stateful HTTP-block and HTTPS-allow firewall policies.
- Configured Suricata IDS/IPS inspection with Emerging Threats Open rules.
- Used Wireshark to investigate controlled network traffic and host impact.

### 3. Network Traffic & Flow Analysis

- Captured and inspected PCAP traffic using Wireshark, tcpdump and Scapy.
- Extracted statistical flow features using NTLFlowLyzer.
- Analyzed packet timing, port distributions, reset patterns and anomalous traffic behavior.

### 4. Machine Learning for Threat Detection

- Applied Random Forest and class-imbalance techniques to DDoS classification.
- Implemented a probabilistic Sum-Product Network for network-flow analysis.
- Tested Isolation Forest for unsupervised anomaly detection.
- Compared Decision Tree and Random Forest classifiers on IoT telemetry.
- Interpreted precision, recall, F1, confusion matrices and false-negative rates rather than accuracy alone.

## 🧰 Tools, Technologies & Datasets

| Category | Tools / Methods |
|---|---|
| **Infrastructure** | Cisco IOS, OSPF, ACLs, NAT/PAT, QoS, VLANs |
| **Firewalls & IDS/IPS** | OPNsense, Suricata, Emerging Threats Open |
| **Packet Analysis** | Wireshark, Nmap, tcpdump, hping3, Scapy |
| **Programming & Data** | Python, Pandas, NumPy, NTLFlowLyzer |
| **Machine Learning** | Decision Tree, Random Forest, SMOTE, Isolation Forest, Sum-Product Networks, scikit-learn |
| **Datasets** | CICDDoS2019, CIC-IDS-2017, `IoT_data.csv` |

## 📁 Repository Structure

```text
02-Network-Security/
├── README.md
├── Cisco-Router-Switch-Audit/
├── AI-DDoS-Detection/
├── ML-Intrusion-Detection-SPN/
├── Firewall-Analysis/
├── IDPS-Sensor-and-ML-Anomaly-Detection/
└── IoT-Telemetry-Anomaly-Detection/
```

## 🎯 Portfolio Relevance

These projects demonstrate skills applicable to **SOC Analyst, Security Analyst, Network Security Analyst, IoT Security Analyst, and junior Detection Engineer** roles.

**Portfolio focus:** Network defense configuration, security control assessment, packet and flow analysis, machine learning evaluation, and evidence-based security reporting.

> **Evaluation note:** Reported model metrics come from individual lab evaluations and are not guarantees of performance on new traffic. The IoT models' failure to detect anomalies is documented explicitly. Suricata configuration and observed traffic do not independently confirm successful traffic blocking.

> **GitHub navigation:** All six project names link to relative subfolders. Ensure the corresponding directories and project READMEs exist with the exact names shown.

---

*Explore the individual project READMEs for implementation details, evidence, results, and lessons learned.*
