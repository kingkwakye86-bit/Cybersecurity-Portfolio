# 🛡️ Custom Network IDPS Sensor, Flow Extraction & ML Anomaly Detection

**Domain:** Network Security | Traffic Analysis | Detection Engineering | Machine Learning  
**Environment:** Ubuntu Linux (VirtualBox, interfaces `enp0s3` / `eth0`)  
**Tools:** Python 3, Scapy, tcpdump, Wireshark, Nmap, hping3, NTLFlowLyzer, Pandas, NumPy, scikit-learn, Matplotlib

## 📋 Project Overview

This hands-on project develops a network intrusion **detection** pipeline from packet capture through flow-based machine learning analysis. A custom Python sniffer gathers protocol and endpoint telemetry; controlled lab captures provide benign and anomalous traffic; **NTLFlowLyzer** converts packet captures into structured flow features; and an unsupervised **Isolation Forest** model flags outlying flows.

Although the project explores an IDPS architecture, the documented implementation demonstrates **monitoring and detection**, not verified automated traffic blocking or prevention.

## 🏗️ Detection Pipeline

1. **Live packet sensor:** `snif_extended.py` collects and summarizes network packet metadata.
2. **Lab traffic captures:** `tcpdump` and Wireshark preserve and inspect `benign.pcap` and `attack.pcap`.
3. **Flow extraction:** NTLFlowLyzer generates `benign_flows.csv` and `attack_flows.csv` with more than 80 statistical features.
4. **Exploratory analysis:** Flow duration, packet counts, timing, and connection behavior are compared.
5. **Anomaly detection:** `extension.py` trains an Isolation Forest and reports flagged flow IDs.
6. **Evaluation:** Predicted anomaly labels are compared with lab scenario labels.

## 🔍 1. Custom Python Packet Sniffer

**Script:** `snif_extended.py`

Extended a packet capture script on `enp0s3` to summarize transport-layer and endpoint activity.

| Telemetry | Observed Lab Result |
|---|---|
| TCP packets | 8 |
| UDP packets | 12 |
| Example TCP ports | `443`, `37380`, `54532` |
| Example UDP ports | `53`, `443`, `44649`, `53668`, `55757`, `58519` |
| Top observed source | `10.0.2.15` (15 packets) |
| Other observed endpoints | External addresses and gateway `192.168.2.1` |

This establishes a starting point for identifying talkers, protocol use, and basic port distributions.

## 📡 2. Controlled Traffic Capture & Inspection

The isolated test environment used packet captures for two traffic groups:

| Dataset | Packets | Extracted Flows | Traffic Characteristics |
|---|---:|---:|---|
| `benign.pcap` | 4 | 2 | Ordinary HTTPS and DNS examples |
| `attack.pcap` | 56 | 4 | Simulated SYN traffic, port reconnaissance, and crafted TCP anomalies |
| **Total** | **60** | **6** | Small demonstration dataset |

**Lab scenarios:**

- **Connection-request anomalies:** Generated controlled SYN-heavy traffic for analysis.
- **Port reconnaissance:** Inspected patterns of sequential probing and reset responses.
- **Malformed/unusual TCP behavior:** Used Scapy in the authorized lab to examine uncommon flag combinations and rapid port reuse.

> **Interpretation:** These are recorded packet counts from the supplied lab summary, not a representative sample of production traffic. A four-packet benign capture cannot establish a reliable normal baseline.

## 📊 3. Flow Extraction & Statistical Analysis

**Tool:** NTLFlowLyzer  
**Outputs:** `benign_flows.csv`, `attack_flows.csv`

Processed PCAP files into numeric flow records with **80+ features** and examined candidate behavioral indicators.

| Feature | Benign Sample | Attack Sample | Exploratory Heuristic |
|---|---|---|---|
| `duration` | Near-zero in the recorded sample | Reported range `0.01–0.60 s` and a `2.0 s` outlier | Investigate values above `0.005 s` |
| `packets_IAT_mean` | Near-zero in the recorded sample | Reported probe spacing of about `0.001–0.100 s` | Investigate values above `0.001 s` |
| `rst_flag_counts` | Few resets in the observed normal traffic | More reset responses associated with closed-port probing | Compare reset counts or ratios by source |

**Important:** The threshold values above are *experimental observations*, not validated detection cutoffs. They may produce false positives on ordinary network sessions and should not be promoted to production alerts without broader testing. Confirm feature units and export column names against the installed NTLFlowLyzer version.

## 🤖 4. Isolation Forest Anomaly Detection

**Script:** `src/extension.py`  
**Algorithm:** `sklearn.ensemble.IsolationForest`

The model uses the following numeric flow features:

- `duration`
- `packets_count`
- `fwd_packets_count`
- `packets_IAT_mean`

Unsupervised Isolation Forest outputs `-1` for an outlier and `1` for an inlier. For this lab's comparison, outliers are mapped to the provisional label `attack`.

### Reported Evaluation

| Metric | Result |
|---|---|
| Total flows | 6 |
| Benign flows | 2 |
| Attack-labeled flows | 4 |
| Model setting | `contamination="auto"` |
| Reported label agreement | **50.00%** |

At six flows, **50% label agreement corresponds to only three matching predictions**. This result is a demonstration of the pipeline, **not evidence of dependable attack detection**. Moreover, an unsupervised outlier is not necessarily malicious; the lab labels are used only for retrospective evaluation.

### Detection Script: `src/extension.py`

```python
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

# 1. Load the extracted NTLFlowLyzer datasets.
benign_path = os.path.expanduser("~/benign_flows.csv")
attack_path = os.path.expanduser("~/attack_flows.csv")

benign = pd.read_csv(benign_path).copy()
attack = pd.read_csv(attack_path).copy()
benign["true_label"] = "benign"
attack["true_label"] = "attack"

# Merge flow records for the lab demonstration.
df = pd.concat([benign, attack], ignore_index=True)
print("=== Unsupervised Anomaly Detection ===")
print(f"Total compiled network flows: {len(df)}")

# 2. Choose behavioral flow features.
features = [
    "duration",
    "packets_count",
    "fwd_packets_count",
    "packets_IAT_mean",
]

missing = [feature for feature in features if feature not in df.columns]
if missing:
    raise ValueError(f"Required flow columns not found: {missing}")
if df.empty:
    raise ValueError("No flows were found in the input CSV files.")

X = df[features].apply(pd.to_numeric, errors="coerce")
X = X.replace([np.inf, -np.inf], np.nan).fillna(0)

# 3. Fit and predict on the combined demonstration set.
iso_forest = IsolationForest(contamination="auto", random_state=42)
df["anomaly_prediction"] = iso_forest.fit_predict(X)
df["predicted_label"] = np.where(
    df["anomaly_prediction"] == -1, "attack", "benign"
)

# 4. Display outliers.
print("\n>>> Isolation Forest Flagged Outliers:")
outliers = df[df["predicted_label"] == "attack"]
for index, row in outliers.iterrows():
    flow_id = row.get("flow_id", index)
    src_port = row.get("src_port", "N/A")
    dst_port = row.get("dst_port", "N/A")
    print(
        f" -> FLAGGED: Flow ID {flow_id} | "
        f"Src Port: {src_port} | Dst Port: {dst_port} | "
        f"True Status: {row['true_label']}"
    )

# 5. Report agreement with the lab scenario labels.
accuracy = (df["true_label"] == df["predicted_label"]).mean() * 100
print(f"\nModel Detection Accuracy: {accuracy:.2f}%")
```

> **Evaluation limitation:** This script intentionally reproduces the lab's fit-and-evaluate-on-the-same-six-flows workflow. A stronger assessment should fit the model on a separate, representative training baseline and test it on unseen flows. The example reports accuracy/label agreement, not a production detection guarantee.

## 🛠️ 5. Engineering Lessons & Improvements

- **Behavioral detection complements signatures:** Timing and flow structure can provide additional context beyond fixed pattern matches.
- **Feature selection matters:** Consider `rst_flag_counts` and a computed `unique_dst_ports_per_src_ip` feature to better characterize probing patterns.
- **Use more representative captures:** Include ordinary traffic variety, mixed protocols, and independent attack scenarios.
- **Evaluate beyond accuracy:** Report false positives, precision, recall, F1 score, and outcomes on held-out data.
- **Separate detection from prevention:** Document alerting first; any automated blocking requires explicit policy design, safeguards, and separate validation.
- **Keep preprocessing consistent:** Verify CSV field names, feature units, missing values, and transformations before comparison.

## 🎯 Technical Skills Demonstrated

- Python-based network packet sniffing and protocol analysis
- PCAP acquisition and Wireshark investigation
- Flow extraction with NTLFlowLyzer
- Network data preparation with Pandas and NumPy
- Unsupervised outlier detection with scikit-learn
- Honest evaluation of small-sample ML limitations
- Detection-engineering documentation and troubleshooting

**Career relevance:** These skills are applicable to **SOC Analyst, Network Security Analyst, Security Analyst, and junior Detection Engineer** roles.

---

> **Lab scope:** Traffic generation and inspection should only be performed on networks and hosts that are isolated or explicitly authorized for testing.
