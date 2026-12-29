# 🛡️ Windows 11 Endpoint Security & Configuration Audit

**Domain:** Endpoint Security | Windows Hardening | Security Configuration Auditing  
**Target:** Windows 11 Enterprise / Pro workstation  
**Source:** Lab 6 Endpoint Auditing report, July 13, 2026, Kingsley Kwakye  
**Tools:** PowerShell, CIM, Microsoft Defender Antivirus, Windows Defender Firewall, Windows Event Logs

## 📋 Executive Summary

This hands-on audit reviews three endpoint defense layers on a Windows 11 workstation: **User Account Control (UAC), Microsoft Defender Antivirus, and Windows Defender Firewall**. The assessment examines elevation settings, antivirus health and detection history, Defender Operational events, and firewall rule configuration.

The supplied results indicate that UAC secure desktop prompts were enabled, Defender health events were recorded, and profile-scoped firewall rules were configured. Several conclusions require additional verification before claiming full endpoint compliance or the absence of malware or exposed services.

## 🔐 1. User Account Control (UAC) Audit

### Registry Configuration

![Figure 01 — UAC registry settings](images/fig01.png)

*Figure 01. PowerShell evidence of UAC consent and secure desktop settings.*



```powershell
Get-ItemProperty -Path 'HKLM:\Software\Microsoft\Windows\CurrentVersion\Policies\System' |
    Select-Object ConsentPromptBehaviorAdmin, PromptOnSecureDesktop
```

| Registry Value | Reported Data | Interpretation |
|---|---:|---|
| `ConsentPromptBehaviorAdmin` | `5` | Default administrator consent behavior: prompt for consent for non-Windows binaries |
| `PromptOnSecureDesktop` | `1` | UAC elevation prompts are displayed on the secure desktop |

**Finding:** The reported settings support administrator elevation prompting and secure-desktop isolation. They do not, by themselves, establish least-privilege account membership or prove that all elevation paths are protected.

**Recommendation:** Manage UAC policy centrally and periodically review local administrator membership.

## 🦠 2. Microsoft Defender Antivirus & Telemetry

### Antivirus Registration & Health

![Figure 02 — Antivirus registration and preference output](images/fig02.png)

*Figure 02. Defender registration and preference query results.*



```powershell
# Registered antivirus products (availability varies by Windows edition)
Get-CimInstance -Namespace 'root\SecurityCenter2' -ClassName AntiVirusProduct |
    Select-Object displayName, productState

# Defender runtime health
Get-MpComputerStatus |
    Select-Object AMServiceEnabled, AntivirusEnabled, RealTimeProtectionEnabled, `
        BehaviorMonitorEnabled, IoavProtectionEnabled

# Relevant configuration preferences
Get-MpPreference |
    Select-Object DisableRealtimeMonitoring, DisableBehaviorMonitoring, DisableIOAVProtection
```

**Reported result:** Windows Defender was registered with `productState` value `397568`, and real-time, behavior-monitoring and IOAV protections were reported enabled.

**Verification note:** `Get-MpComputerStatus` is more suitable for checking effective runtime status than treating similarly named `Get-MpPreference` properties as active-status indicators. The CIM product-state integer should not be interpreted without checking its documented encoding and endpoint context.

### Threat Detection History

![Figure 03 — Empty threat history output](images/fig03.png)

*Figure 03. Threat detection query returned no records.*



```powershell
Get-MpThreatDetection |
    Select-Object ThreatName, SeverityID, ActionSuccess, DetectionTime
```

**Reported result:** No entries were returned.

**Interpretation:** An empty result means no records were returned by that query at the time of testing. It does **not** establish that the endpoint is malware-free or that all historical detections are retained.

### Operational Event Log Review

![Figure 04 — Defender event log, first screenshot](images/fig04.png)

![Figure 05 — Defender event log, continuation](images/fig05.png)

*Figures 04–05. Five Defender Operational events, including IDs 5007, 1151, 1150 and 2010.*



```powershell
Get-WinEvent -LogName 'Microsoft-Windows-Windows Defender/Operational' -MaxEvents 5 |
    Select-Object TimeCreated, Id, Message |
    Format-List
```

| Event ID | Reported Event | Audit Relevance |
|---|---|---|
| `5007` | Defender configuration change | Can support investigation of unexpected setting modifications |
| `1151` | Client health report | Provides reported platform and engine state |
| `1150` | Service health/startup information | Supports review of service operation |
| `2010` | Security intelligence/cloud-related activity in the supplied log | Requires message-level interpretation to establish what occurred |

**Reported details:** Platform and engine versions `4.18.26060.3008` and `1.1.26060.3008` appeared in the lab narrative, along with security intelligence version `1.455.112.0`. The configuration-change example referenced `ToastOrSsoTrigger` transitioning between `0x1` and `0x0`.

**Finding:** The reviewed events provide evidence that Defender generated operational records. Five events alone do **not** demonstrate continuous logging without gaps or prove successful centralized forwarding.

## 🔥 3. Windows Defender Firewall Audit

### Enabled Rule Distribution

![Figure 06 — Firewall rule distribution](images/fig06.png)

*Figure 06. PowerShell summary of enabled firewall rules by direction and action.*



```powershell
Get-NetFirewallRule -Enabled True |
    Group-Object -Property Direction, Action |
    Select-Object Name, Count
```

| Rule Group | Reported Count | Interpretation |
|---|---:|---|
| Outbound / Allow | 158 | Enabled rules that permit specified outbound traffic |
| Inbound / Allow | 154 | Enabled inbound exceptions, subject to profiles and filters |
| Inbound / Block | 2 | Explicit block rules in the reviewed set |

**Important:** Rule counts do not directly equal the number of reachable open ports. Effective exposure also depends on firewall profile, rule scope, port/address filters, service listeners, and default actions.

### Selected Rules Reviewed

| Rule / Service | Reported Scope | Review Consideration |
|---|---|---|
| ICMPv4 diagnostics | Any profile | Confirm whether inbound diagnostics are required |
| Remote Desktop / TCP 3389 | Domain / Private | Restrict management access to approved sources |
| WinRM / TCP 5985 | Local subnet | Review administrative need and authentication configuration |
| DNS / UDP 53 outbound | Outbound | Maintain name resolution while monitoring unusual activity |
| HTTP/HTTPS outbound | TCP 80/443 | Apply organizational web and egress policies |
| NTP / UDP 123 outbound | Outbound | Support reliable system time synchronization |

### Network Profile Scoping

![Figure 07 — Firewall profile scope results](images/fig07.png)

*Figure 07. Sample rules assigned to Public and Private profiles.*



```powershell
Get-NetFirewallRule -Enabled True |
    Where-Object { $_.Profile -ne 'Any' } |
    Select-Object -First 3 DisplayName, Profile, Direction |
    Format-Table
```

| Sample Rule | Reported Profile | Direction |
|---|---|---|
| Wi-Fi Direct Spooler Use | Public | Outbound |
| Network Discovery (SSDP) | Private | Outbound |
| Network Discovery (WSD Events) | Private | Outbound |

**Finding:** The examples show profile-scoped rules. To assess actual exposure, also review active profile configuration and address/port filters.

### TCP Port Filter Inspection

![Figure 08 — TCP port filter sample](images/fig08.png)

*Figure 08. Sample TCP port filters; not a complete open-port inventory.*



```powershell
Get-NetFirewallPortFilter -Protocol TCP |
    Select-Object -First 3 InstanceID, Protocol, LocalPort
```

**Reported observation:** Selected outbound rules used `Any` local ports and profile-based restrictions.

**Verification limitation:** Sampling three TCP port filters cannot establish that NetBIOS ports `137–139` or SMB on port `445` are blocked. Port `445` is used by modern SMB as well as SMBv1, so exposure on that port does not by itself identify the SMB protocol version.

For a more complete audit, inspect matching enabled inbound rules, effective profiles, associated filters, and active listeners.

## 📊 Audit Summary & Remediation Recommendations

| Area | Reported Observation | Recommended Next Step |
|---|---|---|
| **UAC** | Admin prompt setting `5`; secure desktop `1` | Enforce policy through GPO/MDM and review administrator membership |
| **Defender** | Protection reportedly active; health and configuration events present | Verify runtime status and centralize important event collection |
| **Threat history** | No detections returned | Confirm protection health and review broader detection telemetry |
| **Firewall** | 314 enabled allow rules and 2 enabled inbound block rules in reported grouping | Review effective exposure, necessity of exceptions, and profile scoping |
| **Remote administration** | RDP and WinRM rules observed | Disable where unnecessary; restrict approved management sources |
| **Legacy protocols** | No exposure confirmed by the supplied sample | Explicitly test SMB protocol configuration and relevant inbound rules |

## 🛠️ Skills Demonstrated

- PowerShell-based endpoint configuration auditing
- Windows UAC policy interpretation
- Defender runtime health and event-log investigation
- Firewall rule and profile assessment
- Administrative service exposure review
- Security baseline reporting and remediation planning

## 📁 Repository Structure

```text
Windows-11-Endpoint-Security-Audit/
├── README.md
└── images/
    ├── fig01.png through fig04.png
    └── fig05.png through fig08.png
```

## 🎯 Portfolio Relevance

This project demonstrates endpoint security and configuration assessment skills applicable to **SOC Analyst, Security Analyst, Endpoint Security Analyst, and IT Auditor** roles.

---

> **Evidence note:** This README is based on the supplied audit narrative and reported command outputs. It is not a formal certification of Windows 11 baseline compliance. Preserve and redact original command output and screenshots before publishing.

**Evidence source:** Screenshots extracted from the user-provided *Lab6-Report_kingsley_N01663839.pdf*. Images were not altered or recreated.
