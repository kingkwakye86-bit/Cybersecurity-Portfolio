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
