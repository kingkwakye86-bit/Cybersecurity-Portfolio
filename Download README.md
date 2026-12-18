# 🛡️ Cybersecurity Lab Portfolio

**Kingsley | Aspiring SOC Analyst • Security Analyst • Entry-Level Cybersecurity Professional**

Welcome to my hands-on cybersecurity portfolio. This repository documents practical security labs and technical investigations spanning **Security Operations (SOC), Network Security, Cloud Security, Digital Forensics, Vulnerability Management, Python Automation, and Governance, Risk & Compliance (GRC)**.

My projects focus on building operational skills: analyzing logs and packets, implementing security controls, investigating artifacts, automating repeatable tasks, and translating technical findings into actionable security recommendations.

## 📂 Portfolio Directory

| Domain | Focus Areas | Status |
| :--- | :--- | :--- |
| **[01 - Security Operations & SIEM](./01-Security-Operations-SIEM)** | Splunk Log Analysis, Alert Triage, Incident Investigation | 🟢 Active |
| **[02 - Network Security](./02-Network-Security)** | Nmap Scanning, Wireshark Traffic Analysis, Firewall Rules | 🟢 Active |
| **[03 - Vulnerability Assessment](./03-Vulnerability-Assessment)** | Vulnerability Scanning, System Hardening, Risk Scoring | ⚪ Planned |
| **[04 - Web Application Security](./04-Web-Application-Security)** | OWASP Top 10, SQLi, XSS, BeEF Framework | ⚪ Planned |
| **[05 - Malware Analysis](./05-Malware-Analysis)** | Dynamic Analysis, Process Monitor, Sandbox Triage | 🟡 In Progress |
| **[06 - Incident Response & Forensics](./06-Incident-Response-Forensics)** | Log Investigation, Digital Forensics, Incident Reports | 🟡 In Progress |
| **[07 - Cloud Security](./07-Cloud-Security)** | AWS/Azure Security, IAM Policies, Cloud Monitoring | 🟡 In Progress |
| **[08 - Python Automation](./08-Python-Automation)** | Log Parsing, File Automation, Threat Detection Scripts | 🟡 In Progress |
| **[09 - GRC, Risk & Compliance](./09-GRC-Risk-Compliance)** | NIST CSF, CIS Benchmarks, Privacy & Audit Reports | 🟡 In Progress |

> **Link setup:** Relative links assume the folder names shown in the links above. If your GitHub folders use different names (for example, earlier plans placed Cloud Security under `03-Cloud-Security/`), adjust the link targets to match your published repository. Planned domains will become accessible after their folders are created.

> **Status key:** 🟢 Labs documented = project summaries or README material prepared; 🟡 In progress = portfolio content still being assembled. These statuses do not assert that every linked lab or artifact is published yet.

## 🌟 Featured Hands-On Projects

### 🛡️ Security Operations & Detection
- **Splunk SIEM labs:** Log investigation, monitoring, and security event analysis.
- **AWS EC2 Security Group monitoring:** CloudTrail event capture, EventBridge filtering and input transformation, SNS alert delivery.

### 🌐 Network Defense & Machine Learning
- **OPNsense & Suricata:** Segmented dual-LAN firewall architecture, HTTP/HTTPS rule validation, packet inspection, and controlled SYN traffic testing.
- **AI DDoS Detection:** Random Forest and Scapy workflow using CICDDoS2019; reported analysis of 3.59M+ flows and ROC-AUC of 1.000 in the lab evaluation.
- **SPN Intrusion Detection:** Probabilistic anomaly detection with a custom Sum-Product Network; reported 98.20% accuracy on held-out DDoS flows.
- **Custom Network Sensor:** Python packet capture, NTLFlowLyzer feature extraction and an Isolation Forest prototype evaluated on six lab flows; reported 50.00% label agreement.

### ☁️ Cloud Security
- **AWS vs. Google Cloud:** Comparative analysis of key management, storage encryption, IAM, WAF/edge protection, governance and logging.
- **AWS Security Alerting:** Event-driven detection for selected EC2 Security Group modifications using CloudTrail, EventBridge and SNS.

### 🔬 Digital Forensics & Incident Response
- **Forensic Disk Imaging:** Evidence image conversion, MD5 checksum documentation, file-system inspection and file-signature sorting.
- **Email & USB Artifact Analysis:** OSForensics email indexing, header review, and Autopsy keyword triage.
- **Windows Artifact Forensics:** NTFS boot sector interpretation, magic-number validation, timestamp analysis, Recycle Bin `$I`/`$R` artifacts, and credential exposure review.

### 🐍 Automation & Vulnerability Management
- **Python automation:** Security logs, file hashing, IOC processing and network monitoring.
- **Vulnerability assessment:** Scanning, security baseline auditing, CVSS risk prioritization and remediation verification.

## 🧰 Skills & Tools

| Area | Technologies / Methods |
|---|---|
| **SIEM & SOC** | Splunk, log triage, incident investigation |
| **Network Security** | OPNsense, Suricata, Wireshark, Nmap, tcpdump, Scapy |
| **Cloud Security** | AWS CloudTrail, EventBridge, SNS, IAM, KMS; Google Cloud IAM, Cloud KMS, Cloud Armor |
| **Forensics** | Autopsy, The Sleuth Kit, OSForensics, ProDiscover, Hex Workshop |
| **Programming & ML** | Python, Pandas, NumPy, scikit-learn, Random Forest, Isolation Forest, SPNs |
| **Vulnerability & GRC** | CVSS v3.1, CIS Benchmarks, OWASP Top 10, NIST CSF, risk assessment |

## 🎯 Portfolio Objective

I am pursuing **SOC Analyst, Security Analyst, and other entry-level cybersecurity opportunities**. This portfolio is intended to demonstrate hands-on experience, analytical thinking, troubleshooting ability, security documentation and a commitment to continuous learning.

## 📌 How to Explore

Browse the numbered domain folders to review individual lab READMEs, findings and supporting artifacts. Each project summary explains its purpose, tools, methodology, results and lessons learned. Reported ML metrics and detection outcomes are specific to their respective lab evaluations.

---

**Responsible-use note:** Scanning, security testing, traffic simulation and forensic examination described here were performed for educational purposes and should only be reproduced in authorized environments. Sensitive credentials and private evidence should not be published.
