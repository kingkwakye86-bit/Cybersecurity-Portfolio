☁️ Automated Cloud Security Monitoring: AWS EC2 Security Group Detection

Domain: Cloud Security | Detection Engineering & Security Automation
Cloud Services: AWS CloudTrail, Amazon EventBridge (Custom JSON Patterns & Input Transformer), Amazon SNS
Framework Alignment: NIST Cybersecurity Framework (Detect Function)

📋 Executive Summary

Unauthorized modifications to EC2 Security Groups (such as opening management ports to unrestricted CIDR blocks) represent a primary vector for cloud exposure. This lab implements a serverless, event-driven Cloud Security Monitoring Pipeline on AWS that captures control-plane API calls via CloudTrail, filters high-risk Security Group events with Amazon EventBridge, formats raw JSON logs via an Input Transformer, and delivers human-readable alerts through Amazon SNS.

🏗️ Detection Architecture

Show Code
Download diagram SVG

Key Implementation Components

1. Audit Trail Capture (AWS CloudTrail): Enabled management-event logging to record all EC2 API calls, capturing principal identity, timestamp, source IP, and target Security Group metadata.
2. Event Filtering (Amazon EventBridge): Built a custom JSON event pattern monitoring aws.ec2 API calls—specifically targeting AuthorizeSecurityGroupIngress and related Security Group state changes.
3. Alert Enrichment (Input Transformer): Configured an EventBridge Input Transformer to extract critical fields from the raw CloudTrail JSON payload and convert them into a structured, human-readable alert for rapid SOC triage.
4. Notification Delivery (Amazon SNS): Routed transformed payloads to an SNS topic to notify responders immediately.

🔧 Troubleshooting & Engineering Insights

• Idempotent API Behavior During Alert Validation: While validating the detection rule by re-applying an existing Security Group rule, the EventBridge trigger did not fire. Investigation confirmed that AWS does not emit a new CloudTrail management API event when a configuration change is redundant (no state change occurs).
• Resolution: Cleared the pre-existing ingress rule and introduced a net-new rule modification, which generated a distinct AuthorizeSecurityGroupIngress API event, triggered the EventBridge rule, and delivered the formatted SNS alert.

🛡️ Security & Operational Takeaways

• Reduced Mean Time to Detect (MTTD): Automating control-plane detection eliminates manual log review and aligns directly with the NIST CSF Detect function.
• Defense-in-Depth Synergy: Pairs naturally with preventive guardrails (IAM least privilege and SCPs) and automated remediation workflows (such as AWS Config rules backed by AWS Lambda).
