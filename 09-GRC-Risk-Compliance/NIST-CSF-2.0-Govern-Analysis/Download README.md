# 🏛️ NIST CSF 2.0 Govern (GV) Function — Governance & Control Mapping Analysis

**Domain:** Governance, Risk & Compliance (GRC) | Cybersecurity Governance  
**Frameworks:** NIST Cybersecurity Framework (CSF) 2.0, ISO/IEC 27001:2022, NIST SP 800-53 Rev. 5  
**Focus:** Organizational Context (`GV.OC`), Risk Management Strategy (`GV.RM`), regulatory obligations, dependencies, risk appetite, and enterprise risk management (ERM)

## 📋 Overview

The **Govern (GV)** function in NIST CSF 2.0 provides a foundation for setting and overseeing an organization's cybersecurity risk management strategy. This project analyzes how mission objectives, stakeholder expectations, legal obligations, third-party dependencies, and risk decisions influence security priorities.

The analysis focuses on selected `GV.OC` and `GV.RM` subcategories, with sector-specific scenarios and proposed cross-framework control alignments.

> **Mapping note:** The ISO/IEC 27001 and NIST SP 800-53 references below are *analytical alignments from this project*, not assertions of official one-to-one equivalence. Confirm them against the applicable official framework publications before using them as compliance evidence.

## 🗂️ Quick Cross-Framework Control Matrix

| NIST CSF 2.0 Subcategory | Governance Objective | Proposed ISO/IEC 27001:2022 Alignment | Proposed NIST SP 800-53 Rev. 5 Alignment |
|---|---|---|---|
| `GV.OC-01` | Align cybersecurity priorities with mission | Clauses 4.1, 6.1.2 | PM-11 |
| `GV.OC-03` | Identify legal, regulatory, contractual obligations | Clause 4.2; Annex A 5.31 | PL-4, PT-1 |
| `GV.OC-04` | Understand external stakeholders' reliance on the organization | Clause 4.2 | CP-2, SA-9 |
| `GV.OC-05` | Understand suppliers and external dependencies | Clause 8.1 | SA-12 / SR-1, CP-8 |
| `GV.RM-01` | Establish stakeholder-approved risk objectives | Clause 6.2 | PM-9 |
| `GV.RM-02` | Define risk appetite and tolerance | Clauses 6.1.1, 5.2 | PM-9 |
| `GV.RM-03` | Integrate cyber risk with ERM | Clause 5.1 | PM-28 |
| `GV.RM-06` | Standardize risk calculation and prioritization | Clause 6.1.2 | RA-3 |

## 🔍 Part 1: Organizational Context (`GV.OC`)

### `GV.OC-01` — Mission-Driven Cybersecurity Risk Management

Cybersecurity priorities should reflect what an organization exists to accomplish, rather than being driven solely by IT preferences.

**Sector examples**

- **Healthcare:** Prioritize electronic health record availability, clinical continuity, offline backups, network segmentation, and incident response.
- **Financial services:** Protect customer assets, transaction integrity, and banking continuity with strong authentication and fraud detection.
- **E-commerce:** Protect checkout availability, payment data, and customer trust from disruption and compromise.

**Key governance artifacts**

1. Organizational mission and objectives
2. Critical business process inventory
3. Strategic priorities
4. Stakeholder expectations
5. Asset and service inventory

**Proposed mappings:** ISO/IEC 27001 Clauses 4.1 and 6.1.2; NIST SP 800-53 PM-11.

### `GV.OC-03` — Legal, Regulatory & Contractual Requirements

Organizations need a maintained inventory of applicable cybersecurity, privacy, and contractual obligations, with clear ownership for implementation and review.

**Illustrative regulatory scenarios**

- **Healthcare (HIPAA):** Safeguards and accountability for electronic protected health information.
- **Multinational operations (GDPR):** Lawful processing, data subject rights, security measures, and applicable breach notification obligations.
- **Defense contractors (CMMC):** Contract-specific cybersecurity assurance requirements where applicable.

**Governance insight:** Regulatory obligations should shape security policy, technical controls, third-party requirements, and evidence collection. Legal applicability and notification deadlines must be assessed for the particular organization and incident; they should not be assumed from a general example.

**Proposed mappings:** ISO/IEC 27001 Clause 4.2 and Annex A 5.31; NIST SP 800-53 PL-4 and PT-1.

### `GV.OC-04` — External Stakeholder Dependencies

This subcategory examines how external stakeholders depend on an organization's products, services, and operations.

**Sector examples**

- **Cloud service provider:** Enterprise customers depend on platform availability and tenant isolation.
- **Electric utility:** Communities and industrial customers depend on reliable grid operations.
- **Government tax authority:** Citizens and businesses depend on accessible, accurate filing services.

**Governance insight:** Business impact analysis should consider consequences for customers, partners, regulators, and the public, not only internal operational disruption.

**Proposed mappings:** ISO/IEC 27001 Clause 4.2; NIST SP 800-53 CP-2 and SA-9.

### `GV.OC-05` — Supply Chain & Third-Party Dependencies

This subcategory examines external suppliers and services on which the organization itself depends.

**Illustrative scenario: SaaS on public cloud**

A SaaS company hosting production workloads on AWS or Azure depends on external infrastructure and service availability. Governance considerations include:

- Documenting shared-responsibility boundaries
- Reviewing supplier assurance and contractual commitments
- Identifying critical service dependencies
- Evaluating resilience and recovery arrangements
- Considering multi-region failover where justified by business requirements

**Proposed mappings:** ISO/IEC 27001 Clause 8.1; NIST SP 800-53 supply chain and continuity controls. Exact mappings require validation.

## 📊 Part 2: Risk Management Strategy (`GV.RM`)

The supplied analysis identifies four focus areas for further governance assessment:

| Subcategory | Analysis Focus | Example Evidence to Examine |
|---|---|---|
| `GV.RM-01` | Risk management objectives approved by stakeholders | Approved objectives, strategy and review records |
| `GV.RM-02` | Risk appetite and tolerance statements | Risk appetite statement, escalation thresholds |
| `GV.RM-03` | Integration with enterprise risk management | Enterprise risk register, board reporting |
| `GV.RM-06` | Consistent risk identification, scoring and prioritization | Risk methodology, scoring criteria, documented decisions |

These are **suggested evidence examples** to extend the project. Detailed scenario analysis for `GV.RM` was not included in the supplied source text.

## 🛠️ Governance & Risk Assessment Skills Demonstrated

- NIST CSF 2.0 Govern function interpretation
- Cross-framework mapping and control analysis
- Mission-driven risk prioritization
- Legal and contractual obligation identification
- External stakeholder and supply chain dependency analysis
- Enterprise risk governance and risk appetite concepts
- Governance documentation and security policy evaluation

## 🎯 Portfolio Relevance

This project demonstrates analytical skills relevant to **GRC Analyst, IT Auditor, Cybersecurity Risk Analyst, Security Analyst, and Compliance Analyst** roles.

---

**Scope note:** This README is based on the portion of the analysis provided. The `GV.OC-05` discussion was incomplete in the source, and full `GV.RM` narratives were not supplied. No additional project findings or tested control results have been invented.
