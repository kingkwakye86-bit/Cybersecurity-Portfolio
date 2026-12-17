# ☁️ Multi-Cloud Security Architecture: AWS vs. Google Cloud Platform (GCP)

**Domain:** Cloud Security | Multi-Cloud Architecture & Governance  
**Platforms Evaluated:** Amazon Web Services (AWS) & Google Cloud Platform (GCP)  
**Focus Areas:** Data Security (KMS & Object Storage), Application Security (WAF, DDoS, Bot Defense), Governance (IAM & Policies), and Logging & Monitoring

## 📋 Executive Summary

Under the Cloud Shared Responsibility Model, securing workloads in the cloud requires deep operational mastery of native provider controls. This project presents a hands-on comparative evaluation of Amazon Web Services (AWS) and Google Cloud Platform (GCP) across four foundational security domains.

By deploying and testing native controls in live AWS and GCP environments, this analysis contrasts AWS's modular, granular control philosophy against GCP's unified, intelligence-driven architecture, providing practical architectural recommendations for enterprise security teams.

## 🔐 1. Data Security: Encryption & Key Management

Both providers implement envelope encryption backed by FIPS 140-2 compliant Hardware Security Modules (HSMs), where a master Key Encryption Key (KEK) protects symmetric Data Keys. However, access governance and audit defaults diverge sharply:

| Feature / Capability | Amazon Web Services (AWS) | Google Cloud Platform (GCP) |
|---|---|---|
| **Primary KMS Service** | AWS Key Management Service (KMS) | Cloud KMS |
| **Resource Hierarchy** | Flat structure (standalone KMS keys) | Nested (Project > Location > Key Ring > CryptoKey) |
| **Access Control Model** | Dual-layer: requires both IAM policy and resource-based KMS Key Policy | Unified IAM: controlled via standard IAM roles (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) |
| **Object Storage Encryption** | SSE-S3 (default), SSE-KMS, SSE-C | Google-managed (default), CMEK, CSEK |
| **Decryption Audit Logging** | `Decrypt` and `GenerateDataKey` logged by default in CloudTrail | `cryptoKeyVersions.useToDecrypt` disabled by default (requires manual Data Access log enablement) |

> **Key Architectural Takeaway:** AWS's dual-layer Key Policy enables strict separation of duties for regulated industries (HIPAA, PCI-DSS), whereas GCP reduces developer friction with unified IAM, provided teams automate Data Access log enablement to prevent visibility blind spots.

## 🛡️ 2. Application Security: Edge & Layer-7 Defense

| Feature / Capability | Amazon Web Services (AWS) | Google Cloud Platform (GCP) |
|---|---|---|
| **Web Application Firewall** | AWS WAF (`AWSManagedRulesCommonRuleSet`) | Cloud Armor (WAF module) |
| **Integration Architecture** | Modular; requires explicit association with CloudFront, ALB, or API Gateway | Natively bound to External HTTP(S) Load Balancers |
| **ML Threat Detection** | Signature-based rules in standard WAF | Adaptive Protection (built-in ML baseline anomaly detection) |
| **DDoS Mitigation** | Shield Standard (L3/L4 free); Shield Advanced (L7 + DRT at $3,000/mo) | Always-on L3/L4 and baseline L7 defense included in standard Cloud Armor |
| **Bot Management** | Rate-based rules and Bot Control add-on | Native reCAPTCHA Enterprise risk scoring (0.0–1.0 behavioral tokens) |

> **Hands-On Lab Validation:** Configured AWS WAF WebACLs with OWASP managed rule sets and implemented GCP Cloud Armor edge policies featuring Adaptive Protection and behavioral reCAPTCHA thresholds (challenging traffic < 0.5 and blocking traffic < 0.3).

## 🏛️ 3. Cloud Governance & Identity Perimeter

| Feature / Capability | Amazon Web Services (AWS) | Google Cloud Platform (GCP) |
|---|---|---|
| **Resource Hierarchy** | AWS Organizations and Organizational Units (OUs) | Resource Manager (Organization > Folders > Projects) |
| **Identity & Access** | IAM Users, Groups, Roles, and JSON Policies | IAM Principals, Predefined/Custom Roles, and Service Accounts |
| **Preventive Guardrails** | Service Control Policies (SCPs) | Organization Policies (inherited constraints) |
| **Posture & Compliance** | AWS Config | Security Command Center (SCC) |

> **Hands-On Lab Validation:** Provisioned least-privilege IAM users/groups in AWS (`DeveloperGroup`) and configured inherited project-level IAM bindings and service agent permissions in GCP.

## 🔍 4. Logging, Monitoring & Incident Visibility

- **AWS CloudTrail & CloudWatch:** Demonstrated management-plane auditing by tracing `AssumeRole` STS events in CloudTrail JSON logs, capturing `userIdentity`, `sourceIPAddress`, `roleArn`, and temporary credential issuance for forensic reconstruction.
- **Google Cloud Operations Suite (Logs Explorer):** Validated centralized log aggregation and LQL (Logging Query Language) filtering by inspecting `CreateProject` and `EnableService` `protoPayload` audit records.
- **Usability vs. Granularity:** GCP consolidates multi-service logs into a single query interface out of the box, whereas AWS separates operational metrics (CloudWatch) from API audit trails (CloudTrail), requiring deliberate cross-service integration for unified SOC alerting.

## 🎯 Final Architectural Recommendation

- **Choose AWS** when enterprise compliance mandates strict separation of duties (dual-layer KMS policies), multi-account SCP guardrails, and customizable edge-to-origin micro-segmentation.
- **Choose GCP** when organizations prioritize developer velocity, unified IAM inheritance, centralized log exploration, and out-of-the-box Layer-7 DDoS and behavioral bot protection.
