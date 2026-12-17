# 🛡️ Incident Investigation and Threat Detection with Splunk

## 📌 Project Overview

This project demonstrates hands-on experience using **Splunk Enterprise** as a Security Information and Event Management (SIEM) platform to monitor, analyze, and investigate security events within a controlled enterprise lab environment.

The project involved configuring centralized log collection, investigating Windows authentication events, developing real-time security alerts, and validating threat detection capabilities through simulated failed login attempts.

The lab reflects essential responsibilities performed by **Security Operations Center (SOC) Analysts**, including security monitoring, alert triage, log analysis, and incident investigation.

---

## 🎯 Project Objectives

- Centralize security log collection using Splunk Enterprise.
- Monitor authentication and security-related events.
- Investigate suspicious activity using Splunk Search Processing Language (SPL).
- Configure real-time security alerts.
- Develop dashboards for security event visualization.
- Validate security detection capabilities through simulated authentication failures.

---

## 🛠️ Lab Environment & Technologies

| Technology | Purpose |
|------------|---------|
| Splunk Enterprise | SIEM monitoring, log analysis, incident investigation |
| Splunk Universal Forwarder | Windows event log collection and forwarding |
| Windows Server 2022 | Active Directory Domain Controller and DHCP services |
| Windows 10 | Endpoint security monitoring and test event generation |
| Ubuntu Linux | Hosting Splunk Enterprise |
| Active Directory Domain Services | Centralized authentication and domain management |
| Windows Security Event Logs | Authentication and privileged activity monitoring |

---

## 🔍 Investigation Methodology

### 1. Centralized Log Collection

Configured Splunk Enterprise on Ubuntu Linux and installed Splunk Universal Forwarder on Windows 10.

**Activities performed:**
- Configured forwarding of Windows Security, System, and Application logs.
- Verified successful communication between the Windows endpoint and Splunk.
- Confirmed that Windows security logs were indexed correctly.
- Used SPL searches to validate log ingestion.

**SPL Query:**

`index=windows sourcetype=WinEventLog:Security`

---

### 2. Authentication Event Investigation

Investigated Windows Security Events to identify authentication activity and potential indicators of suspicious behavior.

| Event ID | Description | Security Significance |
|----------|-------------|----------------------|
| 4624 | Successful Logon | Identifies successful authentication |
| 4625 | Failed Logon | Helps identify suspicious authentication attempts |
| 4672 | Special Privileges Assigned | Highlights privileged account activity |
| 4798 | Local Group Membership Enumeration | Shows account membership queries |

**Investigation Focus:**
- Failed authentication activities.
- Successful and privileged logons.
- Security events potentially associated with unauthorized access attempts.
- Authentication patterns requiring further investigation.

---

### 3. Security Alert Configuration

Configured a real-time security alert in Splunk to identify failed authentication attempts.

**Detection Query:**

`index=windows EventCode=4625`

**Alert Configuration:**
- Detection Event: Windows Event ID 4625
- Alert Type: Real-time
- Trigger Condition: Number of Results > 0
- Alert Action: Email notification

**Purpose:**

Identify failed authentication events and provide automated notifications for security investigation.

---

### 4. Security Dashboard Development

Developed a Splunk dashboard to visualize important security events and support security monitoring.

**Dashboard SPL Query:**

`EventCode IN (4625, 4648, 4672) | stats count by EventCode`

**Monitored Events:**
- Failed authentication attempts.
- Explicit credential usage.
- Privileged authentication activity.

**Outcome:**

Improved visibility into authentication-related security events through centralized event visualization.

---

### 5. Simulated Security Incident Investigation

Conducted controlled failed-login simulations on a Windows endpoint to validate Splunk detection capabilities.

**Investigation Steps:**

1. Generated failed login attempts on Windows 10.
2. Monitored incoming Windows Security Events in Splunk.
3. Identified Event ID 4625 in the collected logs.
4. Verified that the configured alert triggered.
5. Reviewed the security dashboard for corresponding events.
6. Confirmed that authentication failures were available for further investigation.

**Observed Results:**
- Windows generated failed authentication events.
- Splunk successfully ingested the events.
- The detection alert triggered automatically.
- Dashboard information updated with the recorded events.
- Security logs provided evidence for investigating authentication failures.

---

## 📊 Key Results

The lab successfully demonstrated:

- Centralized Windows security event monitoring using Splunk Enterprise.
- Detection of failed authentication activity through Windows Event ID 4625.
- Real-time security alert configuration and validation.
- Dashboard-based visualization of authentication events.
- Investigation of simulated authentication failures.
- Practical application of SIEM technologies in security operations.

---

## 💡 Skills Demonstrated

- Security Information and Event Management (SIEM)
- SOC Security Monitoring
- Security Incident Investigation
- Alert Triage and Validation
- Threat Detection
- Windows Security Event Analysis
- Active Directory Security Monitoring
- Splunk Search Processing Language (SPL)
- Security Dashboard Development
- Log Collection and Analysis
- Incident Response Fundamentals
- Detection Rule Configuration

---

## 📸 Lab Evidence & Screenshots

The following screenshots document the implementation and investigation process.

### Screenshot 1: Splunk Enterprise Environment
*Evidence of the Splunk Enterprise deployment and monitoring interface.*

### Screenshot 2: Windows Security Event Collection
*Evidence of successfully indexed Windows Security Events.*

### Screenshot 3: Failed Login Alert Configuration
*Evidence of the real-time alert configured for Event ID 4625.*

### Screenshot 4: Security Monitoring Dashboard
*Dashboard showing authentication-related security events.*

### Screenshot 5: Simulated Failed Login Detection
*Evidence of failed authentication events detected through Splunk.*

---

## 🔐 Security Analysis

The successful detection of simulated failed login attempts demonstrates how centralized security monitoring supports early identification of suspicious authentication activity.

Windows Event ID 4625 is an important indicator for SOC investigations because repeated authentication failures may warrant further analysis.

However, failed logins alone do not confirm unauthorized access. Additional context, such as account activity, source information, timestamps, and related events, is necessary to determine whether an incident has occurred.

This project focused on validating detection and investigation capabilities rather than confirming a real-world security compromise.

---

## ✅ Key Takeaways

This project strengthened my practical experience in SIEM monitoring, security alert validation, event correlation, and incident investigation.

By deploying Splunk Enterprise, monitoring Windows Security Events, configuring detection alerts, and simulating authentication failures, I demonstrated technical skills relevant to **SOC Analyst, Security Analyst, and Cybersecurity Analyst** positions.

The lab highlights the importance of centralized logging, continuous security monitoring, and systematic investigation in identifying potential cybersecurity threats.

---

## 👨‍💻 Author

**Kingsley Kwakye**

Cybersecurity & Artificial Intelligence Graduate

**Career Focus:** SOC Analyst | Security Analyst | Cybersecurity Analyst

**LinkedIn:** [linkedin.com/in/kingsleykwakye](https://linkedin.com/in/kingsleykwakye)

**GitHub:** [kingkwakye86-bit](https://github.com/kingkwakye86-bit)
