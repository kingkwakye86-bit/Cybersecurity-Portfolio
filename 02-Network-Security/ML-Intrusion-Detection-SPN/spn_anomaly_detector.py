"""
Lab 8: SPN-based Intrusion Detection System
Dataset : CIC-IDS2017 - Wednesday-workingHours.pcap_ISCX.csv
Library : SPFlow (classic API: `import spn`)

Pipeline
--------
1. Load & clean the CSV (strip column names, remove Inf/NaN rows).
2. Encode Label -> binary (0 = BENIGN, 1 = ATTACK). Wednesday's file contains
   BENIGN, DoS Hulk, DoS GoldenEye, DoS slowloris, DoS Slowhttptest, Heartbleed.
3. Select a manageable subset of numeric flow features.
4. Train the SPN ONLY on BENIGN traffic -> it learns the distribution of
   "normal" behaviour.
5. Score every test instance with the SPN's log-likelihood. Traffic that is
   unlikely under the learned "normal" model (low log-likelihood) is flagged
   as an intrusion/anomaly.
6. Evaluate with accuracy/precision/recall/F1/ROC-AUC and plot diagnostics.

Environment note
-----------------
This script targets the classic SPFlow package (`pip install spflow==0.0.40`),
which is the library actually referenced by the lab handout. That package was
built for Python 3.7/3.8 + scipy==1.2/numpy<1.20. It will NOT import cleanly
on a bare Python 3.12 install (scipy/networkx removed the symbols it uses).
See requirements.txt / README section below for a working setup.
"""

import argparse
import os
import warnings

import numpy as np
import scipy

# --------------------------------------------------------------------------
# Compatibility shim: classic SPFlow (spflow==0.0.40) was written against
# older numpy/scipy that exposed np.float / np.int / np.object / scipy.NINF.
# These were removed in modern numpy/scipy. Restoring them lets SPFlow's
# unmodified source run on current environments without patching the library.
# --------------------------------------------------------------------------
if not hasattr(scipy, "NINF"):
    scipy.NINF = float("-inf")
if not hasattr(scipy, "PINF"):
    scipy.PINF = float("inf")
if not hasattr(np, "float"):
    np.float = float
if not hasattr(np, "int"):
    np.int = int
if not hasattr(np, "object"):
    np.object = object
if not hasattr(np, "bool"):
    np.bool = bool

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    roc_curve,
    confusion_matrix,
    classification_report,
)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from spn.structure.Base import Context
from spn.structure.StatisticalTypes import MetaType
from spn.algorithms.LearningWrappers import learn_mspn
from spn.algorithms.Inference import log_likelihood

warnings.filterwarnings("ignore")

# --------------------------------------------------------------------------
# Feature set: a compact, well-known subset of CIC-IDS2017 flow features that
# is informative for DoS / Heartbleed-style attacks while keeping the SPN's
# structure-learning time tractable. Edit FEATURES if your CSV's headers
# differ slightly (CIC-IDS2017 headers sometimes carry a leading space).
# --------------------------------------------------------------------------
FEATURES = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Total Length of Fwd Packets",
    "Total Length of Bwd Packets",
    "Flow Bytes/s",
    "Flow Packets/s",
    "Flow IAT Mean",
    "Flow IAT Std",
    "Fwd Packet Length Mean",
    "Bwd Packet Length Mean",
    "Packet Length Mean",
    "SYN Flag Count",
    "ACK Flag Count",
    "Average Packet Size",
]
LABEL_COL = "Label"


def load_and_clean(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, low_memory=False)
    df.columns = [c.strip() for c in df.columns]

    missing = [f for f in FEATURES if f not in df.columns]
    if missing:
        raise ValueError(
            f"These expected columns are not in the CSV: {missing}\n"
            f"Available columns: {list(df.columns)}"
        )

    df = df[FEATURES + [LABEL_COL]].copy()

    # CIC-IDS2017 has +/-Inf in Flow Bytes/s and Flow Packets/s when duration=0
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    df["binary_label"] = (df[LABEL_COL].str.strip() != "BENIGN").astype(int)
    return df


def build_spn_context(n_features: int) -> Context:
    ds_context = Context(meta_types=[MetaType.REAL] * n_features)
    return ds_context


def main():
    parser = argparse.ArgumentParser(description="SPN-based Intrusion Detection")
    parser.add_argument(
        "--csv",
        type=str,
        default="Wednesday-workingHours.pcap_ISCX.csv",
        help="Path to the Wednesday-workingHours.pcap_ISCX.csv file",
    )
    parser.add_argument("--train_benign_n", type=int, default=15000,
                         help="Number of BENIGN flows used to train the SPN")
    parser.add_argument("--test_n_per_class", type=int, default=5000,
                         help="Max flows per class (benign/attack) in the held-out test set")
    parser.add_argument("--min_instances_slice", type=int, default=200,
                         help="SPN structure-learning granularity (smaller = deeper/slower tree)")
    parser.add_argument("--threshold_percentile", type=float, default=1.0,
                         help="Percentile of TRAIN log-likelihoods used as anomaly threshold")
    parser.add_argument("--outdir", type=str, default="outputs")
    parser.add_argument("--seed", type=int, default=42)
    try:
        args = parser.parse_args()
    except SystemExit:
        # Running inside Jupyter/IPython: sys.argv has notebook-internal
        # flags argparse can't parse. Fall back to the defaults above.
        args = parser.parse_args([])

    os.makedirs(args.outdir, exist_ok=True)
    rng = np.random.RandomState(args.seed)

    # ---------------------------------------------------------------- load
    print(f"[1/6] Loading and cleaning {args.csv} ...")
    df = load_and_clean(args.csv)
    print(f"      {len(df)} clean flows | "
          f"{(df.binary_label == 0).sum()} benign / {(df.binary_label == 1).sum()} attack")

    benign_df = df[df.binary_label == 0]
    attack_df = df[df.binary_label == 1]

    # ---------------------------------------------------- train/test split
    print("[2/6] Building train (benign-only) and test (mixed) sets ...")
    benign_train, benign_rest = train_test_split(
        benign_df, train_size=min(args.train_benign_n, len(benign_df) - 1),
        random_state=args.seed,
    )
    benign_test = benign_rest.sample(
        n=min(args.test_n_per_class, len(benign_rest)), random_state=args.seed
    )
    attack_test = attack_df.sample(
        n=min(args.test_n_per_class, len(attack_df)), random_state=args.seed
    )
    test_df = pd.concat([benign_test, attack_test]).sample(frac=1, random_state=args.seed)

    X_train = benign_train[FEATURES].to_numpy(dtype=float)
    X_test = test_df[FEATURES].to_numpy(dtype=float)
    y_test = test_df["binary_label"].to_numpy()

    # ------------------------------------------------------------- scale
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)

    # -------------------------------------------------------- train SPN
    print(f"[3/6] Training SPN on {len(X_train_s)} benign flows "
          f"({len(FEATURES)} features, min_instances_slice={args.min_instances_slice}) ...")
    ds_context = build_spn_context(len(FEATURES))
    ds_context.add_domains(X_train_s)
    spn = learn_mspn(
        X_train_s,
        ds_context,
        min_instances_slice=args.min_instances_slice,
    )

    # ------------------------------------------------ likelihoods & thresh
    print("[4/6] Scoring log-likelihoods ...")
    train_ll = log_likelihood(spn, X_train_s).ravel()
    test_ll = log_likelihood(spn, X_test_s).ravel()

    threshold = np.percentile(train_ll, args.threshold_percentile)
    print(f"      Anomaly threshold (train LL, {args.threshold_percentile}th pct) = {threshold:.3f}")

    y_pred = (test_ll < threshold).astype(int)  # 1 = flagged as attack

    # ------------------------------------------------------------- metrics
    print("[5/6] Evaluating ...")
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, zero_division=0)
    rec = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    # anomaly score = -log-likelihood (higher => more anomalous)
    auc = roc_auc_score(y_test, -test_ll)
    cm = confusion_matrix(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=["BENIGN", "ATTACK"])

    print(f"      Accuracy : {acc:.4f}")
    print(f"      Precision: {prec:.4f}")
    print(f"      Recall   : {rec:.4f}")
    print(f"      F1       : {f1:.4f}")
    print(f"      ROC-AUC  : {auc:.4f}")
    print("      Confusion matrix [[TN FP][FN TP]]:\n", cm)
    print(report)

    with open(os.path.join(args.outdir, "metrics.txt"), "w") as f:
        f.write(
            f"Accuracy : {acc:.4f}\nPrecision: {prec:.4f}\nRecall   : {rec:.4f}\n"
            f"F1       : {f1:.4f}\nROC-AUC  : {auc:.4f}\n\n"
            f"Confusion matrix [[TN FP][FN TP]]:\n{cm}\n\n{report}"
        )

    # --------------------------------------------------------------- plots
    print(f"[6/6] Saving plots to {args.outdir}/ ...")
    plt.figure(figsize=(7, 5))
    plt.hist(test_ll[y_test == 0], bins=50, alpha=0.6, label="BENIGN")
    plt.hist(test_ll[y_test == 1], bins=50, alpha=0.6, label="ATTACK")
    plt.axvline(threshold, color="red", linestyle="--", label="threshold")
    plt.xlabel("SPN log-likelihood")
    plt.ylabel("count")
    plt.title("Log-likelihood distribution: benign vs attack")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(args.outdir, "ll_distribution.png"), dpi=150)
    plt.close()

    fpr, tpr, _ = roc_curve(y_test, -test_ll)
    plt.figure(figsize=(6, 6))
    plt.plot(fpr, tpr, label=f"ROC (AUC={auc:.3f})")
    plt.plot([0, 1], [0, 1], "--", color="gray")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC curve - SPN anomaly detector")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(args.outdir, "roc_curve.png"), dpi=150)
    plt.close()

    print("Done.")


if __name__ == "__main__":
    main()
