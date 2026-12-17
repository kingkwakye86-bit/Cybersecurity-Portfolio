# ☁️ Automated Cloud Security Monitoring: AWS EC2 Security Group Detection

**Domain:** Cloud Security | Detection Engineering & Security Automation  
**Cloud Services:** AWS CloudTrail, Amazon EventBridge (Custom JSON Event Patterns & Input Transformer), Amazon SNS  
**Framework Alignment:** NIST Cybersecurity Framework (CSF) – Detect Function

## 📋 Executive Summary

Unauthorized modifications to Amazon EC2 Security Groups, such as exposing management ports to unrestricted CIDR blocks, can create serious cloud security risks.

This hands-on lab implements a **serverless, event-driven cloud security monitoring pipeline** in AWS. It captures EC2 control-plane API activity through CloudTrail, filters relevant Security Group events with EventBridge, converts raw event details into readable alerts using an Input Transformer, and distributes notifications through Amazon SNS.

The project demonstrates practical skills in cloud detection engineering, event filtering, security alerting, troubleshooting, and SOC-oriented monitoring.

## 🏗️ Detection Architecture

```mermaid
flowchart LR
    A[EC2 Security Group Change] --> B[AWS CloudTrail Event]
    B --> C[Amazon EventBridge Rule]
    C --> D[Input Transformer]
    D --> E[Amazon SNS Topic]
    E --> F[Security Alert / SOC Responder]
```

**Detection flow:**

1. A Security Group modification generates an EC2 API event.
2. AWS CloudTrail records the management event.
3. An Amazon EventBridge rule matches the selected Security Group API activity.
4. The EventBridge Input Transformer extracts useful event fields and formats the message.
5. Amazon SNS delivers the human-readable alert to subscribed responders.

## ⚙️ Key Implementation Components

### 1. Audit Trail Capture: AWS CloudTrail

Enabled management-event logging to capture EC2 API activity, including:

- Acting principal / user identity
- Event timestamp
- Source IP address
- Affected Security Group information

### 2. Event Filtering: Amazon EventBridge

Built a custom JSON event pattern to monitor `aws.ec2` activity, focusing on:

- `AuthorizeSecurityGroupIngress`
- Related Security Group configuration changes

This reduces unnecessary notifications by selecting security-relevant control-plane activity.

### 3. Alert Enrichment: EventBridge Input Transformer

Configured an **Input Transformer** to extract relevant fields from CloudTrail event details and present them as a structured, human-readable alert suitable for SOC triage.

### 4. Notification Delivery: Amazon SNS

Routed transformed EventBridge messages to an **Amazon SNS topic** for notification delivery to subscribed security responders.

## 🔧 Troubleshooting & Engineering Insights

### Issue: Expected alert did not appear during validation

While testing the detection rule by re-applying an existing Security Group ingress rule, the expected EventBridge alert was not delivered.

### Investigation

The validation attempt did not produce the expected matching event. This highlighted the importance of distinguishing a successful configuration change from a duplicate or unsuccessful API request and checking CloudTrail records when troubleshooting event-driven detections.

### Resolution

1. Removed the pre-existing ingress rule within the lab environment.
2. Applied a new ingress rule modification.
3. Observed the corresponding `AuthorizeSecurityGroupIngress` API event.
4. Confirmed that EventBridge matched the event and Amazon SNS delivered the formatted alert.

**Lesson learned:** Detection validation should confirm the actual CloudTrail event and its fields rather than assume that a repeated configuration attempt will trigger the same monitoring workflow.

## 🛡️ Security & Operational Takeaways

- **Reduced manual monitoring effort:** Event-driven alerts reduce reliance on manually reviewing CloudTrail logs and support faster detection of Security Group changes.
- **NIST CSF alignment:** The detection pipeline supports continuous monitoring outcomes associated with the **Detect** function.
- **Defense in depth:** Monitoring complements preventative controls such as IAM least privilege and Service Control Policies (SCPs).
- **Automation opportunities:** The pipeline could be extended with AWS Config and AWS Lambda for policy evaluation and controlled remediation workflows.
- **SOC readiness:** Enriched notifications provide actionable context for preliminary security triage.

## 🎯 Project Outcome

Successfully validated an AWS-native workflow connecting **CloudTrail → EventBridge → Input Transformer → SNS** to detect and notify on selected EC2 Security Group modifications.

This lab demonstrates hands-on experience with cloud audit logging, detection-rule design, alert transformation, notification delivery, and practical troubleshooting relevant to **SOC Analyst, Security Analyst, and Cloud Security** roles.

---

**Note:** This project documents an educational security monitoring lab. Detection coverage depends on the configured event pattern, logging settings, and event delivery; notifications should be tested against the specific changes an organization needs to monitor.
