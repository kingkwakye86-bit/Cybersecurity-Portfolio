# 🔬 Incident Response & Digital Forensics

**Domain:** Incident Response | Disk & Media Forensics | Endpoint Artifact Analysis

## 📋 Domain Overview

This directory showcases hands-on digital forensic investigations covering cross-platform evidence acquisition, disk and file-system examination, file-signature validation, timeline analysis, email header review, keyword triage, and Windows deleted-artifact recovery.

The labs emphasize evidence integrity, repeatable investigation workflows, interpretation of forensic artifacts, and careful reporting of both positive and negative results. Work was performed using Linux and Windows forensic tools in educational lab environments.

## 📂 Forensic Investigations & Labs

| Investigation | Primary Tools | Core Focus & Findings |
|---|---|---|
| **[Cross-Platform Disk Imaging & Artifact Sorting](Digital-Forensics/)** | The Sleuth Kit (`tsk`), Autopsy 2.24 and 4.23.1, ProDiscover Basic | Converted an evidence image to raw `.dd` format, recorded MD5 hashes, inspected file-system and timeline artifacts, and categorized files from a scan covering **2,915 files and directories**, with **124 reported extension mismatches**. |
| **[Email Header & USB Artifact Investigation](Digital-Forensics/Email-and-Artifact-Investigation/)** | OSForensics 10.0, Autopsy 4.23.1 | Examined M57 evidence images, indexed **61 email records**, reviewed message header and timestamp fields, and documented **zero results** for a targeted USB-media keyword search. |
| **[Windows Disk Partitions, File Signatures & Deleted Artifact Forensics](Digital-Forensics/Windows-Disk-and-Artifact-Forensics/)** | Hex Workshop, OSForensics, Windows CLI (`wmic`) | Examined NTFS volume boot sectors; compared ZIP/OOXML and OLE compound-file signatures; explored MS-DOS DATE and Windows FILETIME interpretations; reviewed Recycle Bin `$I`/`$R` artifacts, historical file references, and evidence of potentially insecure credential storage. |

## 🛡️ Core Technical Competencies Demonstrated

### 1. Evidence Acquisition & Integrity

- Converted proprietary forensic images into raw bit-stream formats (`.dd`).
- Recorded and reviewed cryptographic MD5 checksums for evidence tracking.
- Practiced documented evidence ingestion, transfer, and analysis workflows across Linux and Windows.
- Recognized the importance of independent hash comparison and preservation of original evidence.

### 2. Low-Level Disk & File System Analysis

- Examined logical volume boot sectors and NTFS identifiers with a hexadecimal editor.
- Distinguished Volume Boot Records from MBR/GPT partition metadata.
- Investigated NTFS allocation information, including Logical Cluster Numbers (LCNs).
- Examined historical artifact references in `$LogFile`, `NTUSER.DAT`, and Windows shortcut files.

### 3. File Signatures & Deleted Artifacts

- Compared file extensions with hexadecimal signatures, including `D0 CF 11 E0` for OLE compound files and `50 4B 03 04` for ZIP-based containers.
- Used automated file-type categorization to flag possible extension mismatches for further review.
- Examined Windows Recycle Bin `$I` metadata and corresponding `$R` content artifacts.
- Considered how deleted items may leave metadata or recoverable content after removal from their original locations.

### 4. Timeline & Communication Forensics

- Examined NTFS timestamp fields and EXIF metadata for timeline context.
- Explored MS-DOS DATE and Windows FILETIME binary interpretations.
- Reviewed recovered email sender, recipient, subject, and timestamp fields.
- Documented keyword-search settings, findings, and zero-hit results without overstating what an absence of matches proves.

## 🧰 Tools & Evidence Formats

| Category | Tools / Formats |
|---|---|
| **Forensic platforms** | The Sleuth Kit, Autopsy 2.24, Autopsy 4.23.1, OSForensics 10.0, ProDiscover Basic |
| **Low-level analysis** | Hex Workshop, Windows CLI tools |
| **Disk and evidence formats** | Raw `.dd`, EnCase `.E01`, ProDiscover `.eve`, memory image `.mddramimage` |
| **File systems and artifacts** | NTFS, ISO9660, exFAT, `$Recycle.Bin`, `$LogFile`, `NTUSER.DAT` |
| **Methods** | MD5 hashing, file-header inspection, keyword searching, artifact categorization, timestamp interpretation |

## 📁 Folder Structure

```text
06-Incident-Response-Forensics/
├── README.md
└── Digital-Forensics/
    ├── README.md
    ├── Email-and-Artifact-Investigation/
    │   └── README.md
    └── Windows-Disk-and-Artifact-Forensics/
        └── README.md
```

## 🎯 Portfolio Relevance

These projects highlight practical skills applicable to **SOC Analyst, Digital Forensics Analyst, Incident Response Analyst, and Security Analyst** roles, particularly in evidence handling, endpoint investigation, artifact analysis, and communicating forensic findings.

### Notes on Evidence Interpretation

- **Hashing:** A recorded checksum supports evidence tracking; unchanged integrity requires a comparison against a trusted baseline. Modern workflows should also consider SHA-256.
- **Signature analysis:** Magic numbers identify file types or container families, but an extension mismatch alone does not prove malicious intent.
- **Search results:** A zero-hit keyword search applies only to the image and search configuration tested.
- **Boot sectors:** An `NTFS` OEM signature does not independently establish an MBR partition-type code such as `0x07`.
- **Sensitive artifacts:** Recovered passwords, authentication secrets, and complete product keys should not be published in an open repository.

---

*Explore each linked investigation for its methodology, recorded lab observations, forensic artifacts, and lessons learned.*
