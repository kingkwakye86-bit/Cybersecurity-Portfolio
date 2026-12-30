# Defensive Security Intro: Investigating a Brute-Force Attack

**Platform:** TryHackMe (FakeBank SOC simulator)  
**Role:** SOC analyst  
**Completed:** December 2026

## Summary

In this guided, simulated lab, I responded to a critical alert for repeated failed logins against one account. I identified the target and attacker, locked the account, researched the threat group, logged the incident and completed an incident report.

## Skills practised

- Alert triage
- Account containment
- Threat intelligence lookup
- Mapping attacker behaviour to MITRE ATT&CK
- Incident documentation

## Investigation

### 1. Triaging the alert

I opened the critical alert, **Suspicious login attempts**, and reviewed its details and log evidence.

| Indicator | Value |
|---|---|
| Targeted account | `dave.saunders` |
| Targeted page | `/login` |
| Source IP | `32.122.195.63` |
| Failed login events | 214 |
| Attacker | ShadowFigures |

The repeated failures against a single account, all from one source IP, matched a brute-force pattern.

![Critical alert with log evidence](images/01-alert.png)

### 2. Containing the attack

I locked `dave.saunders`, which prevents sign-in even with the correct password.

![Account under attack](images/02-lock-account.png)

### 3. Researching the threat group

FakeBank's threat intelligence database describes ShadowFigures as an active, critical threat that steals login credentials. I added this incident to the group's record.

![Threat group profile](images/03-threat-intel.png)

The profile listed these techniques. Only password guessing relates directly to the pattern in this alert; the others describe the group's wider behaviour.

| ATT&CK ID | Lab description |
|---|---|
| T1110.001 | Password guessing |
| T1110.004 | Credential stuffing |
| T1078 | Using valid accounts |
| T1133 | Attacking login portals (ATT&CK name: External Remote Services) |
| T1090 | Hiding behind proxies |

![Techniques listed for ShadowFigures](images/04-techniques.png)

### 4. Reporting the incident

I completed and submitted the incident report. It records the attack type, threat group, source IP, targeted page and account, and notes that the account was locked and the IP blocked at the firewall.

![Completed incident report](images/05-incident-report.png)

## Recommended follow-up

These are suggestions beyond the lab tasks; I did not carry them out.

- Check for any successful logins from the source IP, including against other accounts.
- Reset the targeted account's password before unlocking it.
- Require multi-factor authentication.
- Add rate limiting to `/login`.

## What I learned

A response involves more than spotting an alert: the analyst also contains the threat, adds context through threat intelligence and records what happened so others can act on it.

---

*All accounts, IP addresses and events come from a training simulation. Challenge flags are intentionally omitted.*
