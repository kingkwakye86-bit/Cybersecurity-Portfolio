# ==============================================================================
# Lab 8 - AI-Driven DDoS Detection Lab Development
# ==============================================================================
# This script is written in "cell blocks" (marked with # %%) so it can be
# pasted directly into a Jupyter Notebook, or run as-is in VS Code / Spyder,
# which both recognize the # %% cell markers.
#
# Dataset: CICDDoS2019 (https://www.unb.ca/cic/datasets/ddos-2019.html)
# Download one of the labeled CSVs (e.g., a file from the "01-12" or
# "03-11" folders, such as DrDoS_DNS.csv, Syn.csv, LDAP.csv, etc.) and
# update the CSV_PATH variable below.
# ==============================================================================


# %% [PART 1 - STEP 1] ---------------------------------------------------------
# Load and Explore the Dataset
# -------------------------------------------------------------------------
import pandas as pd
import numpy as np

# NOTE: Update this path to point to the CICDDoS2019 CSV file you downloaded.
CSV_PATH = "path/to/CICDDoS2019.csv"

data = pd.read_csv(CSV_PATH)

# CICDDoS2019 CSV headers often contain leading whitespace - clean them up
data.columns = data.columns.str.strip()

print("Dataset shape:", data.shape)
print("\nFirst 5 rows:")
print(data.head())

print("\nColumn names:")
print(data.columns.tolist())

print("\nClass distribution (raw labels):")
print(data["Label"].value_counts())


# %% [PART 1 - STEP 2] ---------------------------------------------------------
# Data Preprocessing
# -------------------------------------------------------------------------
from sklearn.preprocessing import MinMaxScaler, LabelEncoder

# 1. Handle missing / infinite values
#    CICDDoS2019 is known to contain Inf and NaN values (e.g., in Flow Bytes/s)
data.replace([np.inf, -np.inf], np.nan, inplace=True)
print("Missing values before cleanup:\n", data.isnull().sum().sum())

data.dropna(inplace=True)
data.drop_duplicates(inplace=True)
print("Missing values after cleanup:", data.isnull().sum().sum())
print("Shape after cleanup:", data.shape)

# 2. Encode the target label: 0 = Benign, 1 = DDoS
data["Label"] = data["Label"].apply(
    lambda x: 0 if str(x).strip().upper() == "BENIGN" else 1
)
print("\nBinary class distribution:")
print(data["Label"].value_counts())

# 3. Encode categorical features (e.g., Protocol)
categorical_cols = data.select_dtypes(include=["object"]).columns.tolist()
# Drop non-informative identifier columns if present (IPs, timestamps, flow IDs)
drop_candidates = ["Flow ID", "Source IP", "Destination IP", "Timestamp",
                    "SimillarHTTP", "Unnamed: 0"]
data.drop(columns=[c for c in drop_candidates if c in data.columns],
          inplace=True, errors="ignore")

categorical_cols = [c for c in data.select_dtypes(include=["object"]).columns
                     if c != "Label"]
le = LabelEncoder()
for col in categorical_cols:
    data[col] = le.fit_transform(data[col].astype(str))

# 4. Normalize numeric features
numeric_cols = [c for c in data.select_dtypes(include=[np.number]).columns
                 if c != "Label"]
scaler = MinMaxScaler()
data[numeric_cols] = scaler.fit_transform(data[numeric_cols])

print("\nPreprocessed dataset head:")
print(data.head())

# 5. Balance the dataset with SMOTE oversampling (imbalanced-learn)
from imblearn.over_sampling import SMOTE

X_pre = data.drop("Label", axis=1)
y_pre = data["Label"]

print("\nClass counts BEFORE SMOTE:")
print(y_pre.value_counts())

smote = SMOTE(random_state=42)
X_res, y_res = smote.fit_resample(X_pre, y_pre)

print("\nClass counts AFTER SMOTE:")
print(pd.Series(y_res).value_counts())

# Recombine into a single balanced dataframe for the feature engineering step
data_balanced = X_res.copy()
data_balanced["Label"] = y_res


# %% [PART 2 - STEP 1] ---------------------------------------------------------
# Feature Engineering
# -------------------------------------------------------------------------
# Packet_Rate: packets per second (use existing flow duration + packet count
# columns from CICDDoS2019 if present; fall back gracefully if names differ)
if "Total Fwd Packets" in data_balanced.columns and "Flow Duration" in data_balanced.columns:
    # Flow Duration in CICDDoS2019 is in microseconds
    duration_sec = data_balanced["Flow Duration"].replace(0, 1e-6) / 1e6
    data_balanced["Packet_Rate"] = data_balanced["Total Fwd Packets"] / duration_sec
else:
    print("Expected columns for Packet_Rate not found - skipping (adjust to your CSV's column names).")

# Source_IP_Entropy: measure of source IP diversity within the dataset.
# NOTE: Since Source IP was dropped as an identifier during preprocessing,
# entropy must be computed BEFORE dropping it, on the raw loaded dataframe.
# Re-load a light copy just for this feature if Source IP is needed:
raw_for_entropy = pd.read_csv(CSV_PATH, usecols=lambda c: c.strip() == "Source IP")
raw_for_entropy.columns = raw_for_entropy.columns.str.strip()

ip_counts = raw_for_entropy["Source IP"].value_counts()
probabilities = ip_counts / ip_counts.sum()
source_ip_entropy = -np.sum(probabilities * np.log2(probabilities))
print(f"\nGlobal Source IP Entropy for this capture: {source_ip_entropy:.4f}")

# Broadcast the entropy value as a constant feature per row (dataset-level
# diversity measure) - this reflects how "spread out" traffic sources are
# across the whole capture, which is a strong DDoS signal (many distinct
# spoofed/attacking IPs -> high entropy).
data_balanced["Source_IP_Entropy"] = source_ip_entropy

print("\nFeature-engineered dataset preview:")
print(data_balanced.head())


# %% [PART 2 - STEP 2] ---------------------------------------------------------
# Split Data and Train Models
# -------------------------------------------------------------------------
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

X = data_balanced.drop("Label", axis=1)
y = data_balanced["Label"]  # 0 = Benign, 1 = DDoS

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Training set size:", X_train.shape)
print("Testing set size:", X_test.shape)

# Train Random Forest
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf_model.fit(X_train, y_train)
print("\nRandom Forest trained.")

# Train Logistic Regression
lr_model = LogisticRegression(max_iter=1000, random_state=42)
lr_model.fit(X_train, y_train)
print("Logistic Regression trained.")


# %% [PART 2 - STEP 3] ---------------------------------------------------------
# Evaluate Model Performance
# -------------------------------------------------------------------------
from sklearn.metrics import (
    confusion_matrix, ConfusionMatrixDisplay,
    classification_report, roc_curve, auc, accuracy_score
)
import matplotlib.pyplot as plt

def evaluate_model(model, name, X_test, y_test):
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"\n=== {name} Performance ===")
    print(f"Accuracy: {acc:.4f}")
    print(classification_report(y_test, y_pred, target_names=["Benign", "DDoS"]))

    cm = confusion_matrix(y_test, y_pred)
    disp = ConfusionMatrixDisplay(cm, display_labels=["Benign", "DDoS"])
    disp.plot(cmap="Blues")
    plt.title(f"Confusion Matrix - {name}")
    plt.show()

    return y_pred

rf_pred = evaluate_model(rf_model, "Random Forest", X_test, y_test)
lr_pred = evaluate_model(lr_model, "Logistic Regression", X_test, y_test)

# ROC Curves for both models on one plot
plt.figure(figsize=(8, 6))

for model, name in [(rf_model, "Random Forest"), (lr_model, "Logistic Regression")]:
    y_prob = model.predict_proba(X_test)[:, 1]
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    roc_auc = auc(fpr, tpr)
    plt.plot(fpr, tpr, label=f"{name} (AUC = {roc_auc:.3f})")

plt.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Random Guess")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve Comparison: Random Forest vs Logistic Regression")
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.show()

# Feature importance (Random Forest) - useful for the reflection question
importances = pd.Series(rf_model.feature_importances_, index=X.columns)
top_features = importances.sort_values(ascending=False).head(10)
print("\nTop 10 most important features (Random Forest):")
print(top_features)

plt.figure(figsize=(8, 6))
top_features.plot(kind="barh")
plt.gca().invert_yaxis()
plt.title("Top 10 Feature Importances - Random Forest")
plt.xlabel("Importance")
plt.tight_layout()
plt.show()


# %% [PART 3 - STEP 1] ---------------------------------------------------------
# (OPTIONAL) Simulate Live Traffic with Scapy
# -------------------------------------------------------------------------
# IMPORTANT / ETHICAL NOTE:
# Only run this against machines/IPs YOU own and control inside an isolated
# lab network (e.g., a private VM you set up for this exercise, such as
# 192.168.1.100 on your own hypervisor). Never point this at a live network,
# public IP, or any system you do not have explicit authorization to test.
# This step also requires administrator/root privileges and the `scapy`
# package (`pip install scapy`).

# from scapy.all import IP, TCP, send
#
# target_ip = "192.168.1.100"  # Must be a host YOU own in your isolated lab
# packet = IP(dst=target_ip) / TCP(dport=80)
#
# # Send a small, capped burst instead of an infinite loop for lab safety
# send(packet, count=200, inter=0.001, verbose=False)
# print(f"Sent 200 synthetic SYN packets to {target_ip} for lab testing.")


# %% [PART 3 - STEP 2] ---------------------------------------------------------
# Deploy Model for Real-Time Detection
# -------------------------------------------------------------------------
import joblib
import time

# Save the trained model so it can be reloaded by a "monitoring" process
joblib.dump(rf_model, "rf_ddos_model.joblib")
joblib.dump(scaler, "minmax_scaler.joblib")
print("Model and scaler saved to disk.")


def preprocess_live_traffic(batch_df, feature_columns, scaler, numeric_cols):
    """
    Preprocess a batch of live-captured flow records so it matches the
    schema the model was trained on.

    Parameters
    ----------
    batch_df : pd.DataFrame
        Raw flow features captured live (e.g., via CICFlowMeter or a custom
        packet-to-flow aggregator).
    feature_columns : list[str]
        Exact column order/names the model expects (X.columns from training).
    scaler : sklearn MinMaxScaler
        The scaler fitted during training.
    numeric_cols : list[str]
        Numeric columns to scale.

    Returns
    -------
    pd.DataFrame ready for model.predict()
    """
    batch_df = batch_df.copy()
    batch_df = batch_df.reindex(columns=feature_columns, fill_value=0)
    present_numeric = [c for c in numeric_cols if c in batch_df.columns]
    batch_df[present_numeric] = scaler.transform(batch_df[present_numeric])
    return batch_df


def monitor_traffic(model, get_next_batch, feature_columns, scaler,
                     numeric_cols, poll_interval=2, max_iterations=10):
    """
    Simple real-time monitoring loop.

    get_next_batch: a callable that returns the next pd.DataFrame batch of
    live flow features (in a real deployment this would come from a tool
    like CICFlowMeter reading a live capture / pcap stream).
    """
    print("Starting real-time DDoS monitoring... (Ctrl+C to stop)")
    for i in range(max_iterations):
        batch = get_next_batch()
        if batch is None or batch.empty:
            time.sleep(poll_interval)
            continue

        live_data = preprocess_live_traffic(
            batch, feature_columns, scaler, numeric_cols
        )
        predictions = model.predict(live_data)

        if (predictions == 1).any():
            n_alerts = int((predictions == 1).sum())
            print(f"[ALERT] DDoS activity detected in {n_alerts} flow(s) "
                  f"during iteration {i + 1}!")
        else:
            print(f"[OK] No DDoS activity detected in iteration {i + 1}.")

        time.sleep(poll_interval)


# --- Demonstration with a synthetic batch (stand-in for a live capture) ---
def _demo_get_next_batch():
    """
    Placeholder data source: randomly samples a few rows from the held-out
    test set to simulate flows arriving in real time. In a real deployment,
    replace this with a live capture pipeline (e.g., CICFlowMeter output).
    """
    sample = X_test.sample(n=5, random_state=None)
    return sample


if __name__ == "__main__":
    monitor_traffic(
        model=rf_model,
        get_next_batch=_demo_get_next_batch,
        feature_columns=list(X.columns),
        scaler=scaler,
        numeric_cols=numeric_cols,
        poll_interval=1,
        max_iterations=5,
    )
