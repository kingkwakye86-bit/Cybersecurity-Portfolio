# 🌐 Cisco IOS Router & Switch Security Configuration Audit

**Domain:** Network Security | Infrastructure Auditing & Hardening  
**Target:** Cisco IOS enterprise routers and Layer 2/3 switches  
**Scope:** Interfaces, OSPF, ACLs, NAT/PAT, QoS, VLANs, management security and firmware

## 📋 Executive Summary

This project documents a Cisco IOS network configuration audit assessing routing, segmentation, access controls, traffic translation, and service prioritization. The supplied CLI samples show configured OSPF networks, ACL rules and match counters, NAT translations, QoS classes, and VLAN membership.

The audit narrative also reports **five improvement areas**: incomplete interface ACL enforcement, Telnet management access, inconsistent QoS deployment, outdated IOS firmware, and insufficient access-port hardening. These findings require device-specific configuration evidence before they can be treated as independently verified production risks.

## 🏗️ Infrastructure & Threat Baseline

- **Routers and switches:** Provide routed connectivity, VLAN segmentation and policy enforcement.
- **Firewalls:** Can enforce stateful perimeter and internal-zone restrictions.
- **IDS:** Can inspect network traffic for suspicious patterns and signatures.
- **Load balancers:** Can distribute application requests across backend services.

**Key risks considered:** Default credentials, cleartext management protocols, weak cryptographic configurations, overly broad ACLs, unnecessary exposed ports and unpatched software.

## 🔍 Configuration Inspection & Findings

### 1. Interface Addressing & Operational Status

**Audit command:**

```text
Router# show ip interface brief
Interface              IP-Address      OK? Method Status                 Protocol
GigabitEthernet0/0     10.10.10.1      YES manual up                     up
GigabitEthernet0/1     192.168.1.1     YES manual up                     up
GigabitEthernet0/2     unassigned      YES unset  administratively down  down
Serial0/0/0            203.0.113.2     YES manual up                     up
```

**Observation:** Gi0/0, Gi0/1 and Se0/0/0 are shown as up/up. Unused Gi0/2 is administratively shut down. Interface state alone does not verify interface ACL bindings or management-plane protections.

### 2. OSPF Routing Review

```text
Router# show ip protocols
Routing Protocol is "ospf 1"
  Outgoing update filter list for all interfaces is not set
  Router ID 192.168.1.1
  Number of areas in this router is 1. 1 normal 0 stub 0 nssa
  Maximum path: 4
  Routing for Networks:
    192.168.1.0/24
    10.10.10.0/24
  Routing Information Sources:
    Gateway         Distance  Last Update
    192.168.1.2     110       00:02:15
  Distance: (default is 110)
```

**Observation:** The supplied output reports OSPF process 1, a single normal area, internal network statements and a routing information source at `192.168.1.2`. To confirm a live adjacency, review `show ip ospf neighbor`; `show ip protocols` alone is not sufficient proof of neighbor state.

### 3. IPv4 ACL Review

```text
Router# show access-lists
Standard IP access list 10
    10 permit 192.168.1.0, wildcard bits 0.0.0.255 (15 matches)
    20 deny any (3 matches)

Extended IP access list 101
    10 permit tcp any any eq 443 (120 matches)
    20 permit tcp any any eq 80 (95 matches)
    30 deny ip any any log (12 matches)
```

**Observation:** ACL 10 includes a subnet permit and deny rule; ACL 101 permits HTTP/HTTPS and logs other denied IP traffic. Match counters demonstrate rule matches but **do not establish where the ACLs are applied**. The project reports incomplete ACL bindings on some interfaces; verify using running interface configurations.

### 4. NAT / PAT Verification

```text
Router# show ip nat translations
Pro  Inside global       Inside local         Outside local        Outside global
tcp  203.0.113.2:1720    192.168.1.10:1720   8.8.8.8:80          8.8.8.8:80
tcp  203.0.113.2:1721    192.168.1.11:1721   93.184.216.34:443   93.184.216.34:443
icmp 203.0.113.2:512     192.168.1.15:512    1.1.1.1:512         1.1.1.1:512
```

**Observation:** The sample shows inside-local addresses translated to the same inside-global WAN address for TCP and ICMP traffic. `203.0.113.2` is an example/documentation address; this output should be treated as lab evidence rather than proof of a publicly routable production WAN.

### 5. Quality of Service (QoS) Inspection

```text
GigabitEthernet0/1
  Service-policy output: QOS-POLICY

    Class-map: VOICE (match-any)
      2500 packets, 320000 bytes
      Match: dscp ef (46)
      Queueing
      Priority: 30% (300 kbps), burst bytes 7500

    Class-map: VIDEO (match-any)
      1800 packets, 540000 bytes
      Match: dscp af41 (34)
      Queueing
      Bandwidth 20% (200 kbps)

    Class-map: class-default
      4000 packets, 600000 bytes
      Queueing
      Bandwidth remaining 50%
```

**Observation:** The supplied Gi0/1 policy prioritizes VOICE (EF) and reserves bandwidth for VIDEO (AF41). The audit narrative reports inconsistent policy attachment elsewhere; confirm on each relevant interface and apply QoS according to actual traffic direction and congestion points, not indiscriminately.

### 6. VLAN & Switch Port Review

```text
Switch# show vlan brief
VLAN  Name           Status    Ports
1     default        active    Gi0/3, Gi0/4
10    Sales          active    Gi0/5, Gi0/6
20    Engineering    active    Gi0/7, Gi0/8
99    Management     active    Gi0/9
1002  fddi-default   act/unsup
1003  token-ring-default act/unsup
```

**Observation:** Departmental VLANs 10 and 20 and management VLAN 99 are present. Gi0/3 and Gi0/4 remain in default VLAN 1. VLAN membership alone does not prove unrestricted inter-VLAN access; verify routed ACLs, trunks, port security and unused-port policy.

## 🚨 Audit Findings & Remediation Roadmap

| ID | Reported Finding | Potential Risk | Recommended Remediation | Suggested Priority |
|---|---|---|---|---|
| **F-01** | Missing ACL bindings on selected interfaces | Unintended network access and lateral movement | Review traffic paths; apply least-privilege inbound/outbound ACLs where needed; verify direction and counters | High |
| **F-02** | Telnet management enabled | Cleartext administrative sessions | Disable Telnet; require SSH with approved algorithms, strong authentication and restricted management sources | High |
| **F-03** | QoS inconsistently deployed | Voice/video performance degradation during congestion | Review service-policy placement, link capacity and traffic classes; standardize where justified | Medium |
| **F-04** | Outdated IOS software | Exposure to unpatched vulnerabilities | Identify device models and installed releases; check vendor advisories and approved upgrade paths; schedule tested upgrades | High |
| **F-05** | Default VLAN 1 access ports without port security | Unauthorized endpoint access or unintended segmentation | Reassign ports by business role, disable unused ports and evaluate port security / 802.1X | High |

*Priorities are suggested portfolio risk ratings, not verified CVSS scores or organizational decisions.*

## ✅ Recommended Validation Evidence

- **ACL enforcement:** `show running-config interface ...`, `show ip interface ...`, `show access-lists`
- **Management access:** VTY line configuration, SSH status and approved management access test
- **Routing:** `show ip ospf neighbor`, `show ip route ospf`
- **NAT:** Translation and policy configuration, expected traffic test
- **QoS:** `show policy-map interface` for relevant interfaces
- **VLAN hardening:** `show vlan brief`, switchport configuration and port-security status
- **Firmware:** `show version`, platform support and Cisco security advisory review

## 🎯 Skills Demonstrated

- Cisco IOS CLI auditing and evidence interpretation
- Router interface and OSPF configuration review
- Standard and extended IPv4 ACL analysis
- NAT/PAT verification
- QoS policy and DSCP classification review
- VLAN segmentation and switch access-port assessment
- Security risk prioritization and remediation reporting

## ⚠️ Audit Limitations

This README is based on the supplied audit narrative and CLI excerpts. The excerpts do not independently demonstrate that Telnet is enabled, IOS is outdated, or ACLs are missing from particular interfaces. Device configurations, software versions and change-validation results are needed to substantiate those findings.

---

**Portfolio relevance:** Demonstrates skills applicable to **Network Security Analyst, Security Analyst, IT Auditor, and junior Network Security Engineer** roles.
