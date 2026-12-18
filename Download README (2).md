# 🖥️ Windows Disk Partitions, File Signatures & Deleted Artifact Forensics

**Domain:** Incident Response & Digital Forensics | Windows Disk & Endpoint Artifact Analysis  
**Workstation:** Windows 10 (`PLABWIN10`)  
**Tools:** Hex Workshop, OSForensics, Windows `wmic`

## 📋 Overview

This hands-on investigation examines low-level disk structures, file signatures, timestamp interpretation, deleted file artifacts, and locally stored credential indicators on a Windows 10 workstation. Using **Hex Workshop** and **OSForensics**, the lab connects raw hexadecimal data with file system interpretation and endpoint forensic findings.

## 🛠️ Tools & Environment

| Component | Tool / Environment | Purpose |
|---|---|---|
| **Workstation** | Windows 10 (`PLABWIN10`) | Forensic test environment |
| **Raw disk analysis** | Hex Workshop | Sector inspection, magic numbers, binary timestamp interpretation |
| **Artifact analysis** | OSForensics | File System Browser, Raw Disk Viewer, Passwords module |
| **Local account lookup** | Windows `wmic` | User SID lookup |

## 🔍 1. Boot Sector & File System Inspection

Used Hex Workshop to examine logical **sector 0** of the `C:` system volume and `E:` USB volume.

| Volume | Observed Prefix (Hex) | Interpretation |
|---|---|---|
| `C:` | `EB 52 90 4E 54 46 53 20` | Jump instruction bytes followed by the `NTFS ` OEM identifier |
| `E:` | Reported matching `NTFS ` signature | Consistent with an NTFS volume boot sector |

**Technical distinction:** A **Volume Boot Record (VBR)** is not the same structure as a drive's **Master Boot Record (MBR)** or GPT partition table. The `NTFS ` OEM identifier supports NTFS identification, but does not by itself verify partition type `0x07`; that requires examining the partition metadata separately. The broader `0x07` MBR type is not unique to NTFS.

## 🧬 2. File Header & Magic Number Verification

Checked file headers to evaluate whether on-disk formats were consistent with their extensions.

| File | Hex Header | Signature / Container | Interpretation |
|---|---|---|---|
| `verisign.bmp` | `42 4D` | `BM` | Windows Bitmap (`.bmp`) |
| `Ch01InChp01.docx` | `50 4B 03 04` | `PK` ZIP container | Consistent with Office Open XML (`.docx`) |
| `Mywordnew.doc` | `D0 CF 11 E0 A1 B1 1A E1` | OLE Compound File | Consistent with legacy Word (`.doc`) |
| `Myworkbook.xls` | `D0 CF 11 E0 A1 B1 1A E1` | OLE Compound File | Consistent with legacy Excel (`.xls`) |

> **Finding:** Magic numbers identify file families or container formats. ZIP and OLE headers alone cannot prove an individual document type; deeper inspection of the internal structure is needed to verify a `.docx`, `.doc`, or `.xls` file.

## 🕒 3. Binary Timestamp Decoding

Using Hex Workshop's **Data Inspector** with byte selections from `C5Prj02.txt`:

- **MS-DOS DATE:** A selected 16-bit value was displayed as `11/07/2021`, demonstrating date-format interpretation with a base year of 1980.
- **Windows NT FILETIME:** An arbitrary selection from ASCII file content returned `<invalid>`. A meaningful FILETIME interpretation requires the correct 64-bit value, byte ordering, and relevant artifact context. FILETIME uses 100-nanosecond intervals since January 1, 1601 UTC.

**Lesson:** A date-looking value or `<invalid>` result from arbitrary bytes does not establish the actual timestamp of a file. It must be decoded from the appropriate structured field.

## ♻️ 4. Recycle Bin & Deleted Artifact Analysis

### User SID and Recycle Bin Location

Looked up the local user SID and navigated to the corresponding Recycle Bin directory using OSForensics.

**Lab SID:** `S-1-5-21-839147098-1845521241-4178984415-1000`  
**Artifact path:** `C:\$Recycle.Bin\S-1-5-21-839147098-1845521241-4178984415-1000\`

### Recovered Artifact Types

| Artifact | Reported Evidence | Forensic Significance |
|---|---|---|
| **`$I` metadata** | `$I3FV7G6`, `$IYP1XU4.docx` | Records details such as original path, size, and deletion time |
| **`$R` data items** | `$R3FV7G6`, `$RYP1XU4.docx` | Corresponding renamed deleted content |
| **Deleted document** | `Ch01InChp01.docx` (589,833 bytes, as reported) | Content identified during Recycle Bin examination |
| **Deletion timestamp** | `2026-05-28 12:46:20 UTC` | Recorded deletion time for investigated metadata |
| **Disk-content search** | `C5Prj02.txt`: 142 reported hits | Potential historical references across examined artifacts |

The investigation also reported **4 NTFS clusters beginning at LCN `246901`** for the recovered content. Cluster allocation and file-size findings should be reconciled with the underlying NTFS cluster size and the original tool output before being treated as verified physical extents.

### Additional Persistence Indicators

String-search results for `C5Prj02.txt` were reported in locations including:

- `NTUSER.DAT` user-profile and recent-activity artifacts
- NTFS `$LogFile` transaction records
- Application data and shortcut (`.lnk`) references

These references can indicate historical activity, although individual search hits require contextual validation to establish what occurred.

## 🔐 5. Credential & System Artifact Review

The **OSForensics Passwords** module identified three categories of stored artifacts:

1. **Browser login entry:** A Microsoft Edge (Chromium) saved-login reference protected in the user context.
2. **Windows license information:** Windows 10 Home product-key data.
3. **Winlogon configuration:** A reported plaintext credential associated with `AutoAdminLogon`.

**Security significance:** A plaintext password in an autologon configuration creates credential exposure risk for anyone with sufficient access to the registry or an acquired image. The recovered password and full product key are intentionally **not published** in this repository overview.

**Hardening recommendation:** Avoid storing reusable login credentials through plaintext autologon configuration in production; review applicable organizational access and endpoint policies.

## 💡 Key Forensic Takeaways

- **Raw sectors reveal file system clues:** Examine boot-sector fields and partition metadata separately for accurate disk interpretation.
- **Signatures outperform extensions alone:** Content headers can identify container families when filenames are misleading.
- **Deleted files can leave recoverable artifacts:** Recycle Bin `$I`/`$R` pairs and system activity records may preserve data and metadata after user deletion.
- **Timestamps require context:** Correct structure, byte order, timezone, and artifact source matter.
- **Credential discovery has defensive value:** Finding unintended plaintext credential storage creates a concrete hardening opportunity.

## 🎯 Technical Skills Demonstrated

- Hexadecimal inspection and disk-sector interpretation
- NTFS boot-sector and partition-structure reasoning
- File-signature validation
- Binary timestamp analysis
- Windows Recycle Bin artifact examination
- Deleted-file recovery and historical artifact triage
- Credential exposure assessment and remediation reporting

**Career relevance:** These skills support **Digital Forensics Analyst, Incident Response Analyst, SOC Analyst, and Security Analyst** roles.

---

> **Evidence note:** This README summarizes reported lab observations, not an independently verified forensic image. Preserve source images and tool logs, record hashes, and validate findings against original evidence before using them in a formal investigation.
