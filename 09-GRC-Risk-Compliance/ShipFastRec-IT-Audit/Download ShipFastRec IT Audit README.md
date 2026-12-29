# 🏛️ IT Audit Project Report — ShipFastRec Logistics

**Organization:** ShipFastRec Logistics (Global Shipping & Receiving Services)  
**Domain:** IT Audit | Cybersecurity Governance | Infrastructure Assurance  
**Assessment Scope:** Entity-Level Controls, Enterprise Cybersecurity Program, Windows Server 2022 DMZ  
**Frameworks:** COBIT 2019 (EDM01, APO10, APO12, APO13, APO14, DSS02, DSS04, DSS05); ISACA ITAF (1000, 1200, 1400 series)

## 📋 Executive Summary

This project presents a structured IT audit assessment of governance, enterprise security controls, and a public-facing Windows Server 2022 DMZ environment at ShipFastRec Logistics. The supplied assessment identified gaps in role accountability, risk management, contractor oversight, centralized logging, endpoint security, and DMZ hardening.

**Evidence qualification:** The source describes baseline assumptions and assessment findings, but does not include underlying screenshots, configuration exports, interview records, or test logs. Findings below are therefore **reported project findings**, not independently verified production deficiencies.

## 🎯 Objectives & Scope

- Evaluate entity-level IT governance, policy management, contractor risk, and security awareness.
- Review enterprise network protection, incident response, vulnerability management, API security, endpoint controls, and logging.
- Assess Windows Server 2022 DMZ hardening, patching, privileged access, firewall rules, and log retention.
- Map assessment themes to COBIT 2019 and ISACA ITAF and recommend risk-based remediation.

## 🔎 Assessment Approach

1. Define scope, systems, control owners, and assumptions.
2. Review available policies, configurations, risk registers, and operational practices.
3. Record reported gaps against the intended control objectives.
4. Recommend corrective actions and assign remediation priorities for validation.
5. Retest remediated controls and retain evidence before closing findings.

> These steps describe the audit methodology; supporting evidence should be attached to each finding before the report is used as a formal assurance opinion.

## 1. Entity-Level Controls

| Control Area | COBIT Mapping | Assessment Activity | Reported Gap | Recommended Remediation |
|---|---|---|---|---|
| **Organizational Structure** | EDM01 | Review authority, accountability, and segregation of duties | Undocumented roles; inconsistent segregation of duties | Document responsibilities and establish SoD matrices |
| **Policies & Procedures** | Governance | Review completeness and currency of IT policies | Outdated policies; no central repository | Annual review cycle and centralized policy portal |
| **Risk Management** | APO12 | Review risk assessment process and register | No formal register; ad-hoc assessments | Formal risk register and semi-annual assessments |
| **Communication** | Governance | Examine policy communication and acknowledgment | Informal email distribution; no acknowledgment tracking | Intranet distribution and tracked acknowledgments |
| **Contractor Management** | APO10 | Review due diligence and supplier monitoring | No compliance evidence or periodic high-risk contractor audits | Annual attestations and risk-based contractor audits |
| **Data Governance** | APO14 | Review classification and ownership | No formal classification or assigned data owners | Classification tiers and accountable data owners |
| **IT Oversight** | EDM01 | Review incident metrics and escalation | No trend KPIs or management dashboard | Monthly IT reporting and incident KPIs |
| **Awareness Training** | APO13 | Review training program and completion | Optional, untracked training | Mandatory training and annual refreshers |

## 2. Cybersecurity Program

| Control Area | COBIT Mapping | Assessment Activity | Reported Gap | Recommended Remediation |
|---|---|---|---|---|
| **Cybersecurity Policies** | APO13 | Review security policy alignment | Emerging threats not covered; no governance committee | Annual updates and cross-functional committee |
| **Network Segmentation** | DSS05 | Review firewall rules and DMZ boundaries | Infrequent rule reviews; limited rate limiting | Quarterly review and risk-based edge protections |
| **Vulnerability Management** | APO12 | Review scan cadence and remediation | Quarterly scans; no SLAs | Monthly automated scans and risk-based SLAs |
| **Incident Response** | DSS02 | Review IR plan and escalation | Outdated plan; no tabletop tests | Update plan and conduct semi-annual exercises |
| **API Security** | DSS05 | Review contractor API access | Inconsistent authentication and monitoring | Strong API authentication and anomaly monitoring |
| **Mobile Devices** | DSS05 | Review MDM enrollment and device protections | Incomplete MDM; no remote wipe | Enforce MDM, encryption, and remote wipe |
| **Logging & Monitoring** | DSS05 | Review collection, retention and alerting | Decentralized logs; no automated critical alerts | Centralized SIEM and high-severity alerting |
| **Data Protection** | APO14 | Review encryption and access recertification | Inconsistent transit encryption; infrequent reviews | TLS 1.2+ where appropriate and quarterly access reviews |

## 3. Windows Server 2022 DMZ

| Control Area | COBIT Mapping | Assessment Activity | Reported Gap | Recommended Remediation |
|---|---|---|---|---|
| **Server Hardening** | DSS05 | Review baseline and exposed services | Unnecessary services and ports enabled | Disable unnecessary services and close unused ports |
| **Patch Management** | DSS05 | Review patch status and compliance evidence | Missing critical patches; no automated verification | Prioritize critical patches and automate compliance reporting |
| **Access Controls** | DSS05 | Review admin identities and remote access | Shared admin accounts; MFA not enforced | Unique named admins and MFA for privileged access |
| **DMZ Firewall** | DSS05 | Review inbound and outbound policies | Overly permissive egress; no review cadence | Restrict egress and review quarterly |
| **Logging & Retention** | DSS05 | Review audit policy and retention | Local-only logs; 30-day retention | Forward to SIEM; establish risk/policy-based retention target (proposed 180 days) |

## 🛠️ Prioritized Remediation Roadmap

| Priority | Recommended Focus | Suggested Owner | Validation Evidence |
|---|---|---|---|
| **High** | Address missing critical patches, shared administrative accounts, privileged MFA gaps, exposed DMZ services, and sensitive-data transit protection | Infrastructure / Security | Patch reports, account review, MFA records, firewall exports, TLS test results |
| **High** | Centralize critical security logging and establish actionable alerts | Security Operations | SIEM ingestion records, alert test results, retention settings |
| **Medium** | Formalize enterprise risk register, incident response plan, and vendor assurance | Risk / Governance | Approved register, tabletop results, supplier reviews |
| **Medium** | Establish firewall review, vulnerability scan, and access recertification cadence | Security / IT Operations | Review sign-offs, scan reports, access certifications |
| **Medium** | Improve policy lifecycle, data ownership, and security awareness tracking | IT Governance / HR | Policy approvals, ownership register, training completion reports |

*Priorities and owners above are suggested for planning, not confirmed organizational assignments.*

## 📌 Audit Deliverables

- Three domain-specific control assessment matrices
- COBIT/ITAF-aligned audit narrative
- Risk-based remediation recommendations
- Proposed validation evidence and accountability roadmap

## 🎓 Skills Demonstrated

- IT governance and internal control assessment
- COBIT 2019 control mapping and ITAF-oriented reporting
- Cybersecurity program maturity and risk analysis
- Windows Server DMZ security review
- Vendor risk, identity governance, and security monitoring assessment
- Audit finding documentation and remediation planning

## ⚠️ Limitations & Next Steps

- Findings are based on the supplied project narrative and baseline assumptions; verify against actual organizational evidence.
- Confirm precise COBIT process mapping and ITAF criteria against licensed/current framework materials before formal publication.
- Add a finding ID, evidence reference, severity rationale, control owner, due date, and retest status for each validated deficiency.
- The proposed **180-day** log-retention period is a project recommendation, not a universal legal requirement.

---

**Portfolio relevance:** Demonstrates practical IT audit, security governance, risk management, and infrastructure assurance skills relevant to IT Auditor, GRC Analyst, Security Analyst, and junior Cybersecurity Consultant roles.
