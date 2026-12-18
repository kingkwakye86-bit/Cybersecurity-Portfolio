# 📧 Digital Forensics: Email Recovery & Keyword Triage (OSForensics & Autopsy)

**Domain:** Incident Response & Digital Forensics | Email & Endpoint Artifact Analysis  
**Tools Used:** PassMark OSForensics 10.0, Autopsy 4.23.1  
**Evidence Images Analyzed:** `Jo-2009-12-07` (raw/E01 drive image), `jo-favorites-usb-2009-12-11.E01` (EnCase USB image)

## 📋 Executive Summary

This lab documents a multi-tool forensic investigation of storage media from the **M57 forensic corpus**. Using **OSForensics 10.0** for targeted email indexing and message-header review and **Autopsy 4.23.1** for disk image ingestion and keyword triage, the investigation examined communication artifacts, validated recorded metadata, and documented both positive and negative search results.

The workflow demonstrates practical skills in **email recovery, evidence indexing, artifact analysis, forensic keyword searching, and evidence-based reporting**.

## 🔍 1. Email Recovery & Header Analysis (OSForensics 10.0)

### Targeted Indexing Configuration

Configured an index of the `Jo-2009-12-07` evidence image focused on:

- Email messages and attachments
- Plain-text files
- Office documents and PDFs

### Indexing Results

| Metric | Recorded Result |
|---|---:|
| Files processed | 498 |
| Data indexed | 16.23 MB |
| Email records extracted | 61 |
| Indexing duration | 69 seconds |
| Warnings | 4 (related to corrupted or unallocated sectors) |

### Recovered Communication & Header Metadata

A keyword search for **`money`** surfaced email content under a local mail identity path associated with the image's Windows user profile (`Documents and Settings/Jo/Local Settings/Application Data/Identities/...`).

The OSForensics Email Viewer displayed the following message information:

| Header Field | Recorded Value |
|---|---|
| **Message ID** | `1689104` |
| **Subject** | `Re: Fw: GGworld For You` |
| **From** | Charlie (`charlie@m57.biz`) |
| **To** | Terry Johnson (`terry@m57.biz`) |
| **Cc** | Jo Smith (`jo@m57.biz`) |
| **Delivery timestamp** | `2009-12-04 08:48:53 (UTC -4:00)` |

**Investigative significance:** The recovered message contained language about making money to fund inventions. Its recorded message fields provide leads for participant attribution and timeline correlation. Header content and timestamps should be corroborated with other artifacts before treating them as independently verified facts.

## 🔎 2. USB Media Ingest & Keyword Triage (Autopsy 4.23.1)

### Evidence Ingestion

Loaded `jo-favorites-usb-2009-12-11.E01` into Autopsy and ran the selected default ingest modules.

| Artifact Type | Reported Count |
|---|---:|
| EXIF metadata records | 125 |
| User-content artifacts | 125 |

### Keyword Search Configuration

Created a **case-insensitive substring keyword list** containing:

- `kitty`
- `kitten`

The lab search scope included:

- Allocated files
- Deleted and carved content
- Unallocated space
- EXIF records
- Thumbnail caches

### Negative-Result Verification

**Recorded outcome: 0 keyword hits** in the searched evidence image.

A zero-hit result is useful forensic evidence about the **specific image, search terms, data coverage, and search configuration**. It does **not** establish that the terms or related material were absent from every image in the corpus.

Possible follow-up explanations considered in the lab included:

1. Relevant content might be associated with a different image, such as `Jo-2009-12-07`.
2. Content might not be represented as searchable plain text in the processed artifacts.
3. The target terms might be absent from the USB evidence examined.

These are investigative possibilities, not confirmed findings.

## 🛠️ 3. Tool Comparison & Operational Takeaways

| Tool | Use in This Lab | Investigative Value |
|---|---|---|
| **OSForensics 10.0** | Targeted indexing, email recovery, keyword searching, message-header examination | Efficiently narrowed the search to communication artifacts and provided message metadata |
| **Autopsy 4.23.1** | EnCase image ingestion, automated artifact extraction, substring keyword searches | Supported systematic examination of media artifacts and documentation of negative results |

## 💡 4. Key Findings & Lessons Learned

- **Targeted indexing improves triage:** Focusing on email-related file types helped surface potentially relevant communications.
- **Message metadata adds context:** Sender, recipient, subject and timestamp fields provided leads for further timeline analysis.
- **Negative findings must be scoped carefully:** Zero search hits apply to the evidence and methods actually tested, not to every possible source of information.
- **Cross-tool analysis strengthens documentation:** OSForensics and Autopsy offered complementary workflows for examining different sources of artifacts.
- **Reproducibility matters:** Search terms, ingest options, image identifiers and warnings should be preserved alongside the findings.

## 🎯 Technical Skills Demonstrated

- Digital forensic evidence ingestion and indexing
- Email artifact discovery and message-header examination
- Keyword and substring search configuration
- EXIF and user-content artifact review
- Negative-result interpretation and investigative reasoning
- Cross-tool forensic triage and evidence documentation

**Career relevance:** This lab highlights skills useful in **Digital Forensics Analyst, SOC Analyst, Incident Response Analyst, and Security Analyst** roles.

---

> **Forensic note:** This README summarizes an educational investigation. Conclusions should be based on the preserved evidence, verified tool outputs, documented search scope and applicable chain-of-custody records.
