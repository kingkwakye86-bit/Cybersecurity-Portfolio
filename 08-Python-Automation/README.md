# 🐍 Python Security Automation

**Domain:** Security Operations & Engineering Automation  
**Core Libraries:** Python Standard Library (`os`, `re`, `hashlib`, `json`, `csv`), Scapy, Pandas

## 📋 Overview

This directory showcases Python scripts and automation workflows developed to reduce repetitive Security Operations Center (SOC) tasks, parse security logs, verify file integrity, and identify network anomalies.

The projects illustrate practical applications of Python in security monitoring, investigation, and workflow automation.

## 📂 Automation Projects

| Project Folder | Security Use Case | Key Techniques |
|---|---|---|
| **[Log-Parsing](Log-Parsing/)** | Automated authentication and system log triage | Regular expression matching, failed-login frequency counting, CSV/JSON alert export |
| **[File-Automation](File-Automation/)** | Batch log ingestion and file integrity verification | Recursive directory traversal, SHA-256 baseline hashing, automated sanitization |
| **[Security-Scripts](Security-Scripts/)** | Reconnaissance and indicator of compromise (IOC) utilities | Socket-based port scanning, IP/URL extraction, automated enrichment |
| **[Threat-Detection-Automation](Threat-Detection-Automation/)** | Real-time network packet inspection and alerting | Scapy packet capture, network-flow feature extraction, threshold-based alerting |

## 🛠️ Technical Skills Demonstrated

- **Log analysis:** Parse events and extract indicators relevant to authentication and system security.
- **File integrity monitoring:** Generate and compare SHA-256 hashes to identify unexpected changes.
- **Security scripting:** Automate repetitive investigation and IOC-processing tasks.
- **Network monitoring:** Analyze packet and traffic characteristics to identify suspicious activity.
- **Data handling:** Organize and export results in CSV and JSON formats for easier review.

## 🎯 Security Operations Relevance

These projects demonstrate Python automation skills applicable to **SOC Analyst, Security Analyst, and junior Security Engineer** roles, particularly in log triage, file integrity checking, network traffic monitoring, and alert preparation.

> **Usage note:** Run network scanning and packet-capture utilities only on systems and networks where you have authorization.

---

*Explore the project folders above for the individual scripts, documentation, and lab findings.*
