# 🔍 Enterprise Vulnerability Scan & System Hardening

![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

**Domain:** Vulnerability Management | Linux Security | System Hardening  
**Target Environment:** Metasploitable 2 (Linux training VM)  
**Tools & Frameworks:** Tenable Nessus Essentials, CVSS v3.1, Linux System Administration  
**Project Status:** 🟡 In Progress — Lab Execution & Verification

## 📋 Project Overview

This project is designed to demonstrate the **end-to-end vulnerability management lifecycle** in an isolated training environment. The planned workflow includes an authenticated vulnerability scan, prioritization of identified weaknesses, targeted Linux hardening, and a follow-up assessment to measure remediation effectiveness.

The target is **Metasploitable 2**, an intentionally vulnerable Linux virtual machine used for security training. All assessment and remediation activities are intended for an isolated, authorized lab network.

> **Progress note:** This README describes the project plan. Baseline findings, remediation results, and scan-to-scan improvements have **not yet been documented or verified**.

## 🎯 Project Objectives

1. Configure a credentialed Nessus scan against the Linux target.
2. Identify and categorize vulnerabilities by CVSS v3.1 severity, exploitability, exposure, and service criticality.
3. Develop and apply a prioritized system-hardening plan.
4. Run a post-remediation scan to evaluate which findings were resolved or remain open.
5. Document reproducible evidence and lessons learned.

## 🛠️ Planned Lab Workflow

### Phase 1 — Baseline Authenticated Vulnerability Scan

- Establish isolated lab connectivity between the scanner and Metasploitable 2.
- Configure Nessus Essentials for an authorized vulnerability assessment.
- Supply appropriate SSH credentials for credentialed checks where supported.
- Record scan configuration, credentialed-check status, target scope, and results.
- Export the baseline report for comparison.

**Expected deliverable:** Baseline Nessus report and evidence of whether credentialed checks succeeded.

### Phase 2 — Risk Triage & Prioritization

Review findings using:

- **CVSS v3.1:** Base severity as an initial indicator.
- **Exploitability:** Availability of credible exploitation evidence.
- **Exposure:** Reachability of affected services and interfaces.
- **Business relevance:** Potential impact if the same weakness existed in a production environment.

**Services to investigate if detected:** `vsftpd`, Samba, Telnet, SSH configurations, and outdated network-facing daemons.

| Finding ID | Service / Asset | CVE or Plugin ID | CVSS v3.1 | Exposure | Priority | Status |
|---|---|---|---|---|---|---|
| Pending | To be identified | Pending scan | Pending | Pending | Pending | Not assessed |

**Expected deliverable:** Prioritized vulnerability register supported by Nessus plugin details.

### Phase 3 — System Hardening & Remediation

Based on validated findings, evaluate suitable controls:

- Disable unnecessary or insecure services.
- Patch or replace vulnerable packages when feasible in the lab.
- Restrict access to exposed network services.
- Review authentication and SSH cryptographic settings.
- Record configuration changes and any compatibility limitations.

**Expected deliverable:** Remediation log containing the original issue, change made, validation method, and remaining risk.

> **Lab consideration:** Metasploitable 2 is intentionally vulnerable and uses an older software environment. Some vulnerabilities may not be safely or practically remediable through normal package updates. Document unsupported packages and residual risks rather than claiming full hardening.

### Phase 4 — Post-Remediation Verification

- Re-run Nessus using a comparable scope and scan configuration.
- Verify that credentialed checks completed as intended.
- Compare baseline and follow-up findings by severity and identifier.
- Investigate findings that persist, change severity, or disappear because of scan differences.
- Record the evidence supporting each confirmed remediation.

**Expected deliverable:** Before-and-after comparison with validated remediation status.

## 📊 Scan Comparison — To Be Completed

| Metric | Baseline Scan | Post-Remediation Scan |
|---|---|---|
| Critical findings | Pending | Pending |
| High findings | Pending | Pending |
| Medium findings | Pending | Pending |
| Low findings | Pending | Pending |
| Credentialed checks successful | Pending | Pending |
| Confirmed remediations | Not yet measured | Pending |

No numerical results are included until actual scan evidence is available.

## 📸 Evidence Checklist

The following screenshots will be added after each lab phase:

1. Nessus target scope and credentialed scan configuration (without passwords).
2. Baseline scan summary and severity distribution.
3. Detailed high-priority findings and affected services.
4. Linux service or configuration state before remediation.
5. Configuration changes and validation output.
6. Post-remediation Nessus scan summary.
7. Before-and-after findings comparison.

> Remove or redact credentials, session tokens, private keys, and unnecessary identifying details before publishing screenshots.

## 🧰 Skills Being Developed

- Credentialed vulnerability scanning with Nessus
- Linux service discovery and configuration assessment
- CVSS-based and context-aware vulnerability prioritization
- Remediation planning and secure configuration
- Validation scanning and evidence collection
- Vulnerability reporting and residual-risk documentation

## 📁 Repository Structure

```text
03-Vulnerability-Assessment/
└── Enterprise-Vulnerability-Scan-Hardening/
    ├── README.md
    └── images/
        └── (baseline and verification screenshots to be added)
```

## 🎯 Career Relevance

This lab is designed to demonstrate skills applicable to **Vulnerability Management Analyst, SOC Analyst, Security Analyst, and junior Cybersecurity Analyst** roles.

---

**Responsible testing:** All vulnerability scans and configuration changes must remain within the isolated, authorized lab environment.
