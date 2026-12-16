Incident Investigation and Threat Detection with Splunk

Overview

This project demonstrates the use of Splunk Enterprise as a Security Information and Event Management (SIEM) platform to collect, analyze, and investigate security events from Windows and Linux systems. The lab involved centralized log management, security event monitoring, alert creation, dashboard visualization, and simulated attack investigations.

Objectives

- Centralize security log collection using Splunk Enterprise
- Monitor authentication and security events
- Investigate suspicious activity using Splunk searches
- Create real-time security alerts
- Build dashboards for security visibility
- Validate detection capabilities through attack simulation

Environment

- Windows Server 2022 (Domain Controller & DHCP Server)
- Windows 10 Client
- Ubuntu Linux
- Splunk Enterprise
- Splunk Universal Forwarder
- Active Directory Domain Services (AD DS)

Key Activities

Log Collection and Monitoring

- Installed Splunk Enterprise on Ubuntu
- Configured Splunk Universal Forwarder on Windows
- Collected Windows Security, System, and Application logs
- Verified log ingestion and indexing within Splunk

Security Event Investigation

Analyzed Windows Security Events including:

- Event ID 4624 – Successful Logon
- Event ID 4625 – Failed Logon
- Event ID 4672 – Privileged Logon
- Event ID 4798 – Group Membership Enumeration

Alert Triage and Detection

Created a real-time Splunk alert to detect failed login attempts (Event ID 4625).
Example Search Query:
- index=windows EventCode=4625

Security Dashboard Development

Built a dashboard to visualize critical authentication events and improve visibility into user activity and potential threats.
Attack Simulation

Simulated failed login attempts against a Windows endpoint and verified that:

- Logs were collected successfully
- Alerts triggered automatically
- Dashboard data updated in real time
- Security events were available for investigation

Skills Demonstrated

- SIEM Operations
- Incident Investigation
- Alert Triage
- Threat Detection
- Log Analysis
- Event Correlation
- Active Directory Security Monitoring
- Windows Security Events
- Security Monitoring
- Splunk Enterprise

Key Results

- Successfully centralized Windows security logs using Splunk Enterprise
- Investigated authentication-related security events
- Created and validated real-time detection rules
- Developed security dashboards for monitoring suspicious activity
- Demonstrated the ability to detect and investigate failed authentication attempts in a controlled environment

Screenshots

Include screenshots of:

1. Splunk Enterprise Dashboard
2. Security Event Searches
3. Failed Login Detection Alert
4. Event ID 4625 Results
5. Alert Trigger Notifications

Takeaways

This project demonstrates core SOC Analyst responsibilities, including log analysis, alert monitoring, event investigation, detection engineering, and security monitoring. Through centralized logging and real-time alerting, Splunk provided visibility into authentication-related events and supported efficient incident investigation workflows.
