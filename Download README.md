# 🔬 Digital Forensics: Disk Image Acquisition, Hashing & File System Analysis

**Domain:** Incident Response & Digital Forensics | Disk & Media Forensics  
**Tools & Platforms:** The Sleuth Kit, Autopsy 2.24 (Kali Linux), Autopsy 4.23.1 (Windows), ProDiscover Basic, `smbclient`  
**Evidence Formats & File Systems:** `.eve`, raw `.dd`, EnCase `.E01`, memory dump (`.mddramimage`), ISO9660, NTFS, exFAT

## 📋 Executive Summary

This hands-on lab documents a cross-platform digital forensics workflow using **The Sleuth Kit and Autopsy** on Kali Linux and Windows. Activities included converting proprietary evidence to raw disk images, transferring evidence over SMB, recording MD5 integrity hashes, examining file systems and partitions, searching allocated and unallocated space, and categorizing files using signature-based analysis.

The work emphasizes repeatable evidence handling, artifact discovery, and clear documentation of forensic findings.

## 🛠️ 1. Evidence Acquisition & Integrity Verification

### Evidence Preparation

1. **Image conversion:** Converted `GCFI-Win98.eve` from ProDiscover format into a raw bit-stream image, `GCFI-Win98.dd`, using ProDiscover Basic.
2. **Evidence transfer:** Transferred the disk image from a Windows acquisition station to the Kali Linux analysis workstation over SMB, placing it in `/root/Desktop/Evidence/`.
3. **Evidence ingestion:** Imported evidence into the Autopsy evidence environment using copy and symbolic-link approaches.
4. **Time interpretation:** Considered host timezone offsets and clock skew when reviewing forensic timestamps.

### Recorded MD5 Hashes

| Evidence Item | MD5 Hash |
|---|---|
| `charlie-2009-11-16.mddramimage` | `518717429A8B6442695DB6BCF1F48594` |
| `GCFI-Win98.dd` | `FC47213C8902E46FB2A73F73C93E89C4` |

> **Integrity note:** These values document the hashes recorded during the lab. To demonstrate unchanged evidence, compare hashes computed independently at the relevant acquisition, transfer, and analysis stages. MD5 is useful for legacy workflow comparison but should be supplemented by SHA-256 for stronger modern integrity assurance.

## 🔍 2. Forensic Analysis Workflows

### A. Linux: The Sleuth Kit & Autopsy 2.24

Using the local Autopsy browser interface, the investigation covered:

- File system and partition inspection, including an **ISO9660 volume** identified at `/1/`.
- ASCII and Unicode keyword searches across allocated and unallocated regions.
- Hexadecimal and ASCII content inspection for file fragments.
- Review of **77 reported keyword hits** across disk units.

### B. Windows: Autopsy 4.23.1

Analyzed the EnCase USB evidence image `charlie-work-usb-2009-12-11.E01` using automated ingest modules to examine:

- Email-related artifacts and web downloads
- Operating system accounts
- Potentially encrypted file indicators
- EXIF metadata
- NTFS timestamp artifacts, including MACB-style timeline fields

## 📂 3. Automated File Sorting & Signature Validation

The Autopsy/The Sleuth Kit `sorter` workflow was used to inspect file categories and identify files whose contents did not match their filename extensions.

**Reported scan scope:** 2,915 allocated files and directories in the `GCFI-Win98.dd` ISO9660 evidence image.

| File Category | Reported Count | Investigative Relevance |
|---|---:|---|
| Compressed (`compress`) | 792 | May require unpacking and nested-file review |
| Executables (`exec`) | 592 | Candidates for known-file hash comparisons and binary triage |
| Unknown (`unknown`) | 374 | Require further header and content inspection |
| Text (`text`) | 326 | Possible logs, configuration files, and readable records |
| Data (`data`) | 247 | Structured or application-specific binary content |
| Images (`images`) | 190 | Visual media artifacts |
| Audio (`audio`) | 54 | Multimedia files |
| Archives (`archive`) | 24 | Packaged file containers |
| Documents (`documents`) | 5 | User-created or application documents |
| **Total of listed categories** | **2,604** | Sum of the category counts above |

### File Extension Mismatches

- **124 reported extension mismatches** were flagged where the detected file signature did not agree with the filename extension.
- These findings can help identify renamed or disguised files, but **a mismatch alone does not prove malicious activity**.
- The source notes refer to **2,605 categorized files**, while the nine category counts provided total **2,604**. This one-file discrepancy should be checked against the original `sorter` output before publishing a mismatch percentage.

## 💡 4. Key Findings & Lessons Learned

### Signature-Based Discovery

Comparing internal file signatures with extensions can surface artifacts that filename-based searches overlook. Flagged files should be examined individually before drawing conclusions about intent or risk.

### File System Analysis

The lab reported **zero orphaned or unallocated file fragments** for the analyzed ISO9660 volume. This describes the observed tool results, rather than proving that the entire evidence image is free of anomalies.

### Cross-Platform Tooling

The workflow demonstrated experience with both:

- **Kali Linux:** Sleuth Kit utilities and Autopsy 2.24 browser-based analysis.
- **Windows:** Autopsy 4.23.1 automated ingest and artifact examination.

## 🎯 Technical Skills Demonstrated

- Digital evidence conversion and transfer
- Forensic image ingestion and integrity hashing
- Disk partition and file system analysis
- Keyword searches and hex-level examination
- Automated file categorization and extension mismatch triage
- Timestamp interpretation and forensic documentation
- Cross-platform forensic tooling

**Career relevance:** These skills support entry-level **Digital Forensics Analyst, SOC Analyst, Incident Response Analyst, and Security Analyst** responsibilities.

---

> **Evidence-handling reminder:** Maintain original evidence separately, document custody and processing actions, and conduct analysis on verified working copies where practical.
