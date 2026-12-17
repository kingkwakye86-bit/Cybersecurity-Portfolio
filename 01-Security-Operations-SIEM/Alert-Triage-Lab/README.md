# 🛡️ Security Alert Triage and Monitoring with Splunk

## 📌 Project Overview

This project demonstrates the implementation of a centralized Security Information and Event Management (SIEM) solution using **Splunk Enterprise** to monitor, analyze, and investigate security events.

The lab focused on collecting security logs from Windows systems, monitoring authentication activities, configuring real-time alerts, and investigating suspicious login attempts within a Windows and Linux lab environment.

The project demonstrates practical skills relevant to **SOC Analysts, Security Analysts, and Incident Response professionals**.

---

## 🎯 Project Objectives

- Configure centralized security log collection using Splunk Enterprise.
- Monitor Windows authentication and security events.
- Create and configure real-time security alerts.
- Identify and investigate failed authentication attempts.
- Develop security monitoring dashboards.
- Validate alert functionality through simulated security events.
- Strengthen security monitoring and incident response capabilities.

---

## 🛠️ Tools & Technologies

| Tool / Technology | Purpose |
|-------------------|---------|
| Splunk Enterprise | Centralized log management, security monitoring, and alerting |
| Splunk Universal Forwarder | Forwarding Windows security logs to Splunk |
| Windows Server 2022 | Active Directory Domain Controller and DHCP services |
| Windows 10 | Endpoint monitoring and security event generation |
| Ubuntu Linux | Hosting Splunk Enterprise |
| Windows Event Viewer | Reviewing Windows Security Event Logs |
| Active Directory | Domain authentication and centralized identity management |

---

## 🔍 Key Activities

### 1. SIEM Deployment and Configuration

- Installed and configured Splunk Enterprise on Ubuntu Linux.
- Configured Splunk Universal Forwarder on Windows 10.
- Enabled collection of Windows Security, System, and Application logs.
- Verified successful log forwarding and indexing in Splunk.

### 2. Security Event Monitoring

Analyzed Windows Security Event IDs associated with authentication and privileged access.

| Event ID | Description | Security Relevance |
|----------|-------------|-------------------|
| 4624 | Successful Logon | Identifies successful authentication |
| 4625 | Failed Logon | Helps identify suspicious login attempts |
| 4672 | Special Privileges Assigned | Monitors privileged account activity |
| 4798 | Local Group Membership Enumeration | Identifies account membership queries |

### 3. Splunk Search and Log Analysis

Used Splunk Search Processing Language (SPL) to investigate authentication events.

**Search for Windows Security Logs:**

`index=windows sourcetype=WinEventLog:Security`

**Detect Failed Login Attempts:**

`index=windows EventCode=4625`

**Monitor Privileged Logon Events:**

`index=windows EventCode=4672`

### 4. Real-Time Security Alerting

Configured a real-time Splunk alert to detect failed authentication attempts.

**Alert Configuration:**
- Event ID: 4625
- Alert Type: Real-time
- Trigger Condition: Number of Results > 0
- Alert Action: Email notification

Simulated failed login attempts to verify that Splunk detected the events and triggered the configured alert.

### 5. Security Dashboard Development

Created a Splunk dashboard to visualize authentication-related security events, including:

- Failed login attempts
- Privileged authentication events
- Explicit credential usage

The dashboard improved visibility into security events and supported investigation of suspicious authentication activity.

### 6. Alert Validation and Investigation

Performed simulated failed login attempts on a Windows endpoint.

**Observed Results:**
- Windows generated failed authentication events.
- Splunk successfully ingested the security logs.
- Failed login events appeared in Splunk searches.
- The security dashboard updated with the detected events.
- The configured alert triggered successfully.

---

## 💡 Skills Demonstrated

- Security Information and Event Management (SIEM)
- Splunk Enterprise Administration
- Security Alert Triage
- Security Event Monitoring
- Windows Event Log Analysis
- Authentication Event Investigation
- Threat Detection
- Security Dashboard Development
- Incident Response Fundamentals
- Splunk Search Processing Language (SPL)

---

## 📊 Project Results

Successfully configured a centralized security monitoring environment using Splunk Enterprise.

The lab demonstrated the ability to:

- Collect and analyze authentication-related security logs.
- Detect failed login attempts using Windows Security Event IDs.
- Configure and validate automated security alerts.
- Monitor authentication activity through Splunk dashboards.
- Investigate security events generated in a controlled lab environment.

---

## ✅ Key Takeaways

This project strengthened my practical understanding of SIEM operations, security monitoring, alert triage, and incident investigation.

By configuring Splunk Enterprise, analyzing Windows Security Events, and validating real-time alerts, I gained hands-on experience with essential tasks performed by Security Operations Center (SOC) analysts.

The project highlights how centralized logging and automated alerting can improve security visibility and support timely threat detection.

---

## 👨‍💻 Author

**Kingsley Kwakye**

Cybersecurity & Artificial Intelligence Graduate

**Career Focus:** SOC Analyst | Security Analyst | Cybersecurity Analyst

**LinkedIn:** [linkedin.com/in/kingsleykwakye](https://linkedin.com/in/kingsleykwakye)

**GitHub:** [kingkwakye86-bit](https://github.com/kingkwakye86-bit)
